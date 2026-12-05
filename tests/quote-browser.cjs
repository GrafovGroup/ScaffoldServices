// Build the site first. Run with Node and Playwright available on NODE_PATH.
// Set CHROME_PATH to use an installed Chromium/Chrome executable.
const { chromium } = require("playwright");
const assert = require("node:assert/strict");
const { spawn, spawnSync } = require("node:child_process");
const { once } = require("node:events");
const readline = require("node:readline");
const path = require("node:path");
const root = path.resolve(__dirname, "..");
const python = process.env.PYTHON || "python3";
const chrome = process.env.CHROME_PATH || undefined;
const picture = Buffer.from("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAIAAACQd1PeAAAADElEQVR4nGMQdJkJAAFYAO+yBJVdAAAAAElFTkSuQmCC", "base64");

async function run() {
  const host = spawn(python, ["-B", "-u", "preview.py", "--port", "0", "--root", process.env.SITE_TEST_ROOT || path.join(root, "dist")], { cwd: root, stdio: ["ignore", "pipe", "inherit"] });
  const done = once(host, "close");
  let browser;
  try {
    const lines = readline.createInterface({ input: host.stdout })[Symbol.asyncIterator]();
    const url = (await lines.next()).value?.match(/http:\/\/127\.0\.0\.1:\d+/)?.[0];
    const receiver = (await lines.next()).value?.match(/receiver: (.+?) \(cleared/)?.[1];
    assert.ok(url && receiver, "Build the site before running the browser journeys.");
    browser = await chromium.launch({ executablePath: chrome, headless: true });
    const en = await browser.newPage({ viewport: { width: 1440, height: 1000 }, locale: "en-CA" });
    en.setDefaultTimeout(10000);
    await en.goto(url + "/service-area/");
    await en.locator("#project-location").fill("Example City");
    await en.locator("form.area-form button").click();
    await en.locator("#q-submit:enabled").waitFor();
    assert.equal(await en.locator("#q-location").inputValue(), "Example City");
    assert.equal(new URL(en.url()).search, "");
    await en.goto(url + "/services/storefront-facade-scaffolding/");
    await en.locator('a[href="/quote/?service=exterior"]').first().click();
    assert.equal(await en.locator("#q-service").inputValue(), "exterior");
    const photo = name => ({ name, mimeType: "image/png", buffer: picture });
    await en.locator("#q-name").fill("Test Glazing Contractor");
    await en.locator("#q-location").fill("Example City");
    await en.locator("#q-email").fill("glazier@example.invalid");
    await en.locator("#q-scope").fill("Access to upper storefront glazing.");
    await en.locator("#q-access").fill("Keep the shop entrance open.");
    await en.locator(".q-details summary").click();
    await en.locator("#q-duration").fill("2 days");
    await en.locator("#q-photos").setInputFiles([photo("sample-front.png"), photo("sample-access.png")]);
    assert.equal(await en.locator("#q-files li").count(), 2);
    await en.locator("#quote-form").evaluate(form => { form.requestSubmit(); form.requestSubmit(); });
    await en.locator("#q-receipt:visible").waitFor({ timeout: 10000 });
    assert.equal(await en.locator("#q-receipt-heading").textContent(), "Test enquiry received");
    await en.locator('a[href="/fr/soumission/"][hreflang]').click();
    await en.locator("#q-receipt:visible").waitFor();
    assert.equal(await en.locator("#q-receipt-heading").textContent(), "Demande d’essai reçue");

    const fr = await browser.newPage({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, locale: "fr-CA" });
    fr.setDefaultTimeout(10000);
    await fr.goto(url + "/quote/?service=interior");
    await fr.locator("#q-name").fill("Gestionnaire exemple");
    await fr.locator("#q-location").fill("Ville exemple");
    await fr.locator("#q-phone").fill("514 555-0100");
    await fr.locator("#q-scope").fill("Atteindre le plafond de l’atrium.");
    await fr.locator("#q-photos").setInputFiles(photo("remove-me.png"));
    const switcher = fr.locator('a[href^="/fr/soumission/"]:visible').first();
    await switcher.click();
    await fr.locator("#q-submit:enabled").waitFor();
    assert.equal(await fr.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth), true);
    assert.equal(await fr.locator("#q-name").inputValue(), "Gestionnaire exemple");
    assert.equal(await fr.locator("#q-service").inputValue(), "interior");
    assert.match(await fr.locator("#q-photo-status").textContent(), /de nouveau/);
    assert.equal(await fr.locator("#q-files li").count(), 0);
    await fr.locator("#q-submit").tap();
    await fr.locator("#q-receipt:visible").waitFor({ timeout: 10000 });
    assert.equal(await fr.locator("#q-receipt-heading").textContent(), "Demande d’essai reçue");

    // Reject an oversized photo, then simulate a transport failure and retry the same draft.
    await fr.goto(url + "/fr/soumission/?service=interior");
    await fr.locator("#q-name").fill("Essai de reprise");
    await fr.locator("#q-phone").fill("514 555-0130");
    await fr.locator("#q-location").fill("Ville exemple");
    await fr.locator("#q-scope").fill("Accès à la cage d’escalier.");
    await fr.locator("#q-photos").setInputFiles({ name: "large.png", mimeType: "image/png", buffer: Buffer.alloc(5 * 1024 * 1024 + 1) });
    await fr.locator("#q-error-photos:visible").waitFor();
    assert.match(await fr.locator("#q-error-photos").textContent(), /5 Mio/);
    await fr.locator("#q-photos").setInputFiles(photo("retry.png"));
    await fr.route("**/api/quote", route => route.abort("failed"), { times: 1 });
    await fr.locator("#q-submit").tap();
    await fr.locator("#q-alert:visible").waitFor();
    assert.equal(await fr.locator("#q-name").inputValue(), "Essai de reprise");
    assert.equal(await fr.locator("#q-files li").count(), 1);
    await fr.locator("#q-submit").tap();
    await fr.locator("#q-receipt:visible").waitFor({ timeout: 10000 });

    const query = "import sys, json, sqlite3; db=sqlite3.connect(sys.argv[1]); print(json.dumps([(json.loads(d), n) for d,n in db.execute('SELECT e.details, count(a.filename) FROM enquiries e LEFT JOIN attachments a ON a.reference=e.reference GROUP BY e.request_id ORDER BY e.accepted_utc')]))";
    const result = spawnSync(python, ["-B", "-c", query, receiver], { encoding: "utf8" });
    assert.equal(result.status, 0);
    const rows = JSON.parse(result.stdout);
    assert.equal(rows.length, 3);
    assert.deepEqual(rows.map(row => row[1]), [2, 0, 1]);
    assert.equal(rows[0][0].access, "Keep the shop entrance open.");
    assert.equal(rows[0][0].duration, "2 days");
    assert.equal(rows[1][0].locale, "fr");
    assert.equal(rows[1][0].email, "");
    assert.equal(rows[1][0].target_date, "");
    assert.equal(rows[1][0].height, "");
    console.log("3 browser journeys passed; private receiver verified once per request (2, 0, 1 attachments).");
  } finally {
    if (browser) await browser.close();
    host.kill("SIGINT");
    await done;
  }
}
run().catch(error => { console.error(error); process.exitCode = 1; });
