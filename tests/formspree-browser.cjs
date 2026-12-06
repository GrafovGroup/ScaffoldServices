// Build dist-release first. The browser reads local pages and posts only to the loopback receiver.
const { chromium } = require("playwright");
const assert = require("node:assert/strict");
const { once } = require("node:events");
const fs = require("node:fs");
const http = require("node:http");
const path = require("node:path");

const endpoint = "https://formspree.io/f/xoewqdng";
const release = path.resolve(process.env.RELEASE_TEST_ROOT || path.join(__dirname, "../dist-release"));

const workFace = {name: "work-face.jpg", mimeType: "image/jpeg", buffer: fs.readFileSync(path.join(__dirname, "fixtures/sample.jpg"))};
const entrance = {name: "entrance.heic", mimeType: "image/heic", buffer: fs.readFileSync(path.join(__dirname, "fixtures/sample.heic"))};
const unloading = {...workFace, name: "unloading.jpg"};

// A real HTTP receiver sees every multipart file byte, including native browser submissions.
async function startProvider() {
  const provider = {submissions: [], status: 200, json: {next: "/thanks"}};
  provider.server = http.createServer(async (request, response) => {
    // Use an actual loopback page origin so Chrome classifies both sides as local network requests.
    const pathname = new URL(request.url, provider.origin).pathname;
    if (request.method === "GET" && /^\/(?:[a-z0-9-]+\/)*$/.test(pathname)) {
      const filename = path.join(release, pathname, "index.html");
      if (!fs.existsSync(filename)) return response.writeHead(404).end();
      let html = fs.readFileSync(filename, "utf8");
      if (["/quote/", "/fr/soumission/"].includes(pathname)) {
        assert.ok(html.includes(`action="${endpoint}"`), "public quote form must use the configured Formspree endpoint");
        html = html.replace(`action="${endpoint}"`, `action="${provider.url}"`);
      }
      response.writeHead(200, {"Content-Type": "text/html; charset=utf-8"}).end(html);
      return;
    }
    if (request.url !== "/f/xoewqdng" || request.method !== "POST") {
      response.writeHead(404).end();
      return;
    }
    try {
      const chunks = [];
      for await (const chunk of request) chunks.push(chunk);
      const multipart = new Response(Buffer.concat(chunks), {headers: {"Content-Type": request.headers["content-type"]}});
      const form = await multipart.formData();
      const fields = Object.fromEntries([...form].filter(([, value]) => typeof value === "string"));
      const files = [];
      for (const [key, value] of form) {
        if (typeof value !== "string") {
          files.push({key, name: value.name, mimeType: value.type, buffer: Buffer.from(await value.arrayBuffer())});
        }
      }
      provider.submissions.push({fields, files, headers: request.headers});
      response.setHeader("Access-Control-Allow-Origin", provider.origin);
      if (request.headers["sec-fetch-mode"] === "navigate") {
        response.writeHead(200, {"Content-Type": "text/html"}).end("<p>Mock verification</p>");
      } else {
        response.writeHead(provider.status, {"Content-Type": "application/json"}).end(JSON.stringify(provider.json));
      }
    } catch (error) {
      response.writeHead(500).end(String(error));
    }
  });
  provider.server.listen(0, "127.0.0.1");
  await once(provider.server, "listening");
  provider.origin = "http://localhost:" + provider.server.address().port;
  provider.url = "http://127.0.0.1:" + provider.server.address().port + "/f/xoewqdng";
  return provider;
}

async function localSession(browser, options, provider) {
  const context = await browser.newContext({ ...options, serviceWorkers: "block" });
  await context.route("**/*", async route => {
    const request = route.request();
    const url = new URL(request.url());
    if (url.origin === provider.origin && request.method() === "GET") {
      if (url.pathname.endsWith("/")) return route.continue();
      return route.fulfill({ path: path.join(release, url.pathname) });
    }
    if (url.href === provider.url && request.method() === "POST") return route.continue();
    return route.abort();
  });
  return context;
}

function assertFiles(submission, expected) {
  assert.match(submission.headers["content-type"], /^multipart\/form-data;\s*boundary=/);
  assert.deepEqual(submission.files, expected.map(file => ({key: "photos", ...file})));
}

async function checkChecklist(page, pathname, expectedFiles) {
  const link = page.locator(`a[href="${pathname}"][target="_blank"]`).first();
  const [checklist] = await Promise.all([page.waitForEvent("popup"), link.click()]);
  await checklist.waitForURL(new URL(pathname, page.url()).href, {waitUntil: "load"});
  assert.equal(await checklist.locator("html").getAttribute("lang"), pathname.startsWith("/fr/") ? "fr-CA" : "en-CA");
  await checklist.close();
  assert.equal(await page.locator("#q-scope").inputValue(), "Synthetic access to glazing.");
  assert.equal(await page.locator("#q-files li").count(), expectedFiles);
}

async function run() {
  const browser = await chromium.launch({ executablePath: process.env.CHROME_PATH || undefined, headless: true });
  const provider = await startProvider();
  try {
    const origin = provider.origin;
    const {submissions} = provider;
    const context = await localSession(browser, {}, provider);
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
    await page.locator(".q-details summary").click();
    await page.locator("#q-start_window").selectOption("next-month");
    const picker = page.locator("#q-photos");
    await picker.setInputFiles(workFace);
    await checkChecklist(page, "/site-visit-checklist/", 1);
    await page.locator('a[data-locale-switch][hreflang="fr-CA"]').click();
    await page.waitForURL("**/fr/soumission/**", {waitUntil: "load"});
    const submit = page.locator("#q-submit");
    assert.equal(await page.locator("#q-scope").inputValue(), "Synthetic access to glazing.");
    assert.equal(await page.locator("#q-location").inputValue(), "SyntheticProjectLocation");
    assert.equal(await page.locator("#q-start_window").inputValue(), "next-month");
    assert.match(await page.locator("#q-photo-status").textContent(), /sélectionnez de nouveau/i);
    assert.equal(await page.locator("#q-files li").count(), 0);
    provider.status = 422;
    provider.json = {errors: [{field: "email", message: "Check the email address."}]};
    await submit.click();
    await page.locator("#q-error-email:visible").waitFor();
    assert.equal(await page.locator("#q-email").getAttribute("aria-invalid"), "true");
    assertFiles(submissions.at(-1), []);
    await page.locator("#q-email").fill("demo2@example.invalid");

    const photoError = page.locator("#q-error-photos");
    await picker.setInputFiles({...workFace, buffer: Buffer.alloc(5 * 1024 * 1024 + 1)});
    assert.match(await photoError.textContent(), /5 Mio/);
    await picker.setInputFiles([workFace, entrance, unloading, {...workFace, name: "fourth.jpg"}]);
    assert.match(await photoError.textContent(), /3 photos/);
    assert.equal(await page.locator("#q-files li").count(), 0);
    const chosen = [workFace, entrance, unloading];
    await picker.setInputFiles(chosen);
    await checkChecklist(page, "/fr/liste-de-visite-de-chantier/", 3);
    provider.status = 429;
    await submit.click();
    await page.getByText("Trop de demandes.", {exact: false}).waitFor();
    assertFiles(submissions.at(-1), chosen);
    provider.status = 200;
    provider.json = {next: "https://formspree.io/captcha"};
    await submit.click();
    await page.getByText("Le service de formulaire demande une vérification supplémentaire.", {exact: false}).waitFor();
    assert.equal(await page.locator("#q-receipt").isVisible(), false);

    provider.json = {next: "/thanks"};
    await submit.click();
    await page.locator("#q-receipt:visible").waitFor();
    assert.equal(await page.locator("#q-reference").isVisible(), false);
    await page.locator('a[data-locale-switch][hreflang="en-CA"]').click();
    await page.locator("#q-receipt:visible").waitFor();
    assert.equal(await page.locator("#q-reference").textContent(), "");
    assert.equal(submissions.length, 4);
    assertFiles(submissions.at(-1), chosen);
    const {fields, headers} = submissions.at(-1);
    assert.equal(headers.accept, "application/json");
    assert.equal(headers.referer, origin + "/");
    assert.equal(headers["x-quote-locale"], undefined);
    assert.equal(fields.locale, "fr");
    assert.equal(fields._language, "fr");
    assert.equal(fields.location, "SyntheticProjectLocation");
    assert.equal(fields.scope, "Synthetic access to glazing.");
    assert.equal(fields.start_window, "next-month");
    assert.equal(fields.email, "demo2@example.invalid");
    assert.equal(fields.package, link.searchParams.get("package"));
    assert.equal(fields.service, link.searchParams.get("service"));
    assert.equal(fields._gotcha, "");
    assert.equal(fields.reply_contact, undefined);
    assert.equal(fields.request_id, undefined);
    await page.goto(origin + "/quote/#city=timmins");
    await page.locator("#q-name").fill("Example Verification");
    await page.locator("#q-phone").fill("705 555-0100");
    await page.locator("#q-scope").fill("Synthetic maintenance");
    await picker.setInputFiles([workFace, entrance]);
    provider.json = {error: "reCAPTCHA required"};
    provider.status = 403;
    await submit.click();
    await page.getByRole("button", {name: "Continue on Formspree"}).click();
    await page.getByText("Mock verification").waitFor();
    assert.equal(submissions.at(-1).fields.phone, "705 555-0100");
    assert.equal(submissions.at(-1).fields.location, "Timmins, ON");
    assertFiles(submissions.at(-1), [workFace, entrance]);

    await page.goto(origin + "/fr/soumission/#city=toronto");
    await page.locator("#q-name").fill("Exemple");
    await page.locator("#q-email").fill("demo@example.invalid");
    await page.locator("#q-scope").fill("Travaux de vitrage");
    await picker.setInputFiles(workFace);
    provider.status = 422;
    provider.json = {errors: [{code: "NO_FILE_UPLOADS"}]};
    await submit.click();
    await photoError.waitFor({state: "visible"});
    assert.match(await photoError.innerText(), /courriel/i);
    assertFiles(submissions.at(-1), [workFace]);
    await page.getByRole("button", {name: "Retirer work-face.jpg"}).click();
    provider.status = 200;
    provider.json = {next: "/thanks"};
    await submit.click();
    await page.locator("#q-receipt:visible").waitFor();
    assert.equal(submissions.at(-1).fields.scope, "Travaux de vitrage");
    assertFiles(submissions.at(-1), []);
    await context.close();

    const native = await localSession(browser, {javaScriptEnabled: false}, provider);
    const plain = await native.newPage();
    await plain.goto(origin + "/quote/");
    await plain.locator("#q-name").fill("Example Native");
    await plain.locator("#q-location").fill("Ottawa, ON");
    await plain.locator("#q-scope").fill("Synthetic indoor scope");
    await plain.locator(".q-details summary").click();
    await plain.locator("#q-start_window").selectOption("flexible");
    await plain.locator('[name="reply_contact"]').fill("613 555-0100");
    await plain.locator("#q-photos").setInputFiles([entrance, workFace]);
    await plain.locator("#q-submit").click();
    await plain.getByText("Mock verification").waitFor();
    const nativeFields = submissions.at(-1).fields;
    assertFiles(submissions.at(-1), [entrance, workFace]);
    assert.equal(nativeFields.reply_contact, "613 555-0100");
    assert.equal(nativeFields.location, "Ottawa, ON");
    assert.equal(nativeFields.start_window, "flexible");
    await native.close();
    console.log("Formspree loopback checks passed for bilingual checklists, draft recovery, photo validation, multipart bytes, retries and native submission.");
  } finally {
    provider.server.close();
    await browser.close();
  }
}
run().catch(error => { console.error(error); process.exitCode = 1; });
