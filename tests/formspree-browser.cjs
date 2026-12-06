// Build dist-release first. All page requests use local files and every provider response is mocked.
const { chromium } = require("playwright");
const assert = require("node:assert/strict");
const path = require("node:path");

const origin = "https://quote-check.test";
const endpoint = "https://formspree.io/f/xoewqdng";
const release = path.resolve(process.env.RELEASE_TEST_ROOT || path.join(__dirname, "../dist-release"));

async function localSession(browser, options, respond) {
  const context = await browser.newContext({ ...options, serviceWorkers: "block" });
  await context.route("**/*", async route => {
    const request = route.request();
    const url = new URL(request.url());
    if (url.origin === origin && request.method() === "GET") {
      const filename = url.pathname.endsWith("/") ? url.pathname + "index.html" : url.pathname;
      return route.fulfill({ path: path.join(release, filename) });
    }
    if (url.href === endpoint && request.method() === "POST") return respond(route);
    return route.abort();
  });
  return context;
}

async function payload(request) {
  const response = new Response(request.postDataBuffer(), { headers: {
    "Content-Type": request.headers()["content-type"],
  }});
  return Object.fromEntries(await response.formData());
}

async function run() {
  const browser = await chromium.launch({ executablePath: process.env.CHROME_PATH || undefined, headless: true });
  try {
    const submissions = [];
    let status = 422;
    let json = { errors: [{ field: "email", message: "Check the email address." }] };
    const context = await localSession(browser, {}, async route => {
      const request = route.request();
      submissions.push({fields: await payload(request), headers: request.headers()});
      if (request.isNavigationRequest()) return route.fulfill({contentType: "text/html", body: "<p>Mock verification</p>"});
      return route.fulfill({status, json, headers: {"Access-Control-Allow-Origin": origin}});
    });
    const page = await context.newPage();
    page.setDefaultTimeout(6000);
    await page.goto(origin + "/service-area/ontario/toronto/");
    const example = page.locator('article a[href*="package="]').first();
    const link = new URL(await example.getAttribute("href"), page.url());
    await example.click();
    await page.waitForURL(link.href, {waitUntil: "load"});
    assert.equal(await page.locator("#q-location").inputValue(), "Toronto, ON");
    assert.equal(await page.locator('[name="reply_contact"]').isDisabled(), true);
    await page.locator("#q-name").fill("Example Request");
    await page.locator("#q-email").fill("demo@example.invalid");
    await page.locator("#q-scope").fill("Synthetic access to glazing.");
    await page.locator("#q-location").fill("SyntheticProjectLocation");
    await page.locator('a[data-locale-switch][hreflang="fr-CA"]').click();
    await page.waitForURL("**/fr/soumission/**", {waitUntil: "load"});
    const submit = page.locator("#q-submit");
    assert.equal(await page.locator("#q-scope").inputValue(), "Synthetic access to glazing.");
    assert.equal(await page.locator("#q-location").inputValue(), "SyntheticProjectLocation");
    await submit.click();
    await page.locator("#q-error-email:visible").waitFor();
    assert.equal(await page.locator("#q-email").getAttribute("aria-invalid"), "true");
    await page.locator("#q-email").fill("demo2@example.invalid");

    status = 429;
    await submit.click();
    await page.getByText("Trop de demandes.", {exact: false}).waitFor();
    status = 200;
    json = {next: "https://formspree.io/captcha"};
    await submit.click();
    await page.getByText("Le service de formulaire demande une vérification supplémentaire.", {exact: false}).waitFor();
    assert.equal(await page.locator("#q-receipt").isVisible(), false);

    json = {next: "/thanks"};
    await submit.click();
    await page.locator("#q-receipt:visible").waitFor();
    assert.equal(await page.locator("#q-reference").isVisible(), false);
    await page.locator('a[data-locale-switch][hreflang="en-CA"]').click();
    await page.locator("#q-receipt:visible").waitFor();
    assert.equal(await page.locator("#q-reference").textContent(), "");
    assert.equal(submissions.length, 4);
    const {fields, headers} = submissions.at(-1);
    assert.equal(headers.accept, "application/json");
    assert.equal(headers.referer, origin + "/");
    assert.equal(headers["x-quote-locale"], undefined);
    assert.equal(fields.locale, "fr");
    assert.equal(fields._language, "fr");
    assert.equal(fields.location, "SyntheticProjectLocation");
    assert.equal(fields.scope, "Synthetic access to glazing.");
    assert.equal(fields.email, "demo2@example.invalid");
    assert.equal(fields.package, link.searchParams.get("package"));
    assert.equal(fields.service, link.searchParams.get("service"));
    assert.equal(fields._gotcha, "");
    assert.equal(fields.reply_contact, undefined);
    assert.equal(fields.photos, undefined);
    assert.equal(fields.request_id, undefined);
    await page.goto(origin + "/quote/#city=timmins");
    await page.locator("#q-name").fill("Example Verification");
    await page.locator("#q-phone").fill("705 555-0100");
    await page.locator("#q-scope").fill("Synthetic maintenance");
    json = {error: "reCAPTCHA required"};
    status = 403;
    await submit.click();
    await page.getByRole("button", {name: "Continue on Formspree"}).click();
    await page.getByText("Mock verification").waitFor();
    assert.equal(submissions.at(-1).fields.phone, "705 555-0100");
    assert.equal(submissions.at(-1).fields.location, "Timmins, ON");
    await context.close();

    let nativeFields;
    const native = await localSession(browser, {javaScriptEnabled: false}, async route => {
      nativeFields = await payload(route.request());
      return route.fulfill({contentType:"text/html", body:"<p>Mock confirmation</p>"});
    });
    const plain = await native.newPage();
    await plain.goto(origin + "/quote/");
    await plain.locator("#q-name").fill("Example Native");
    await plain.locator("#q-location").fill("Ottawa, ON");
    await plain.locator("#q-scope").fill("Synthetic indoor scope");
    await plain.locator('[name="reply_contact"]').fill("613 555-0100");
    await plain.locator("#q-submit").click();
    await plain.getByText("Mock confirmation").waitFor();
    assert.equal(nativeFields.reply_contact, "613 555-0100");
    assert.equal(nativeFields.location, "Ottawa, ON");
    await native.close();
    console.log("Mocked Formspree checks passed for EN/FR drafts, city and package context, errors, receipt, and native submission.");
  } finally {
    await browser.close();
  }
}
run().catch(error => { console.error(error); process.exitCode = 1; });
