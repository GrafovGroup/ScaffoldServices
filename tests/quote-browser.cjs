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
const singleCities = [
  "Toronto", "Mississauga", "Hamilton", "Ottawa", "Brampton", "Vaughan", "Markham", "London",
  "Windsor", "Oakville", "Burlington", "Richmond Hill", "Oshawa", "Barrie", "Kingston",
  "Guelph", "Cambridge", "St. Catharines", "Niagara Falls", "Greater Sudbury", "Thunder Bay",
  "Milton", "Pickering", "Ajax", "Whitby", "Brantford", "Peterborough",
  "Newmarket", "Clarington", "Belleville", "Chatham-Kent", "Sarnia", "Sault Ste. Marie",
  "Welland", "North Bay", "Cornwall", "Woodstock", "Quinte West", "Kawartha Lakes",
  "Orillia", "Stratford", "Brockville", "Timmins",
];

function citySlug(name) {
  return name.toLowerCase().replaceAll(".", "").replaceAll(" ", "-");
}

function cityLabel(name, french) {
  return french && name === "Greater Sudbury" ? "Grand Sudbury" : name;
}

// Open the actual link in an independent browser context, as when a visitor shares it.
async function checkFreshQuote(browser, url, city) {
  const fresh = await browser.newPage();
  await fresh.goto(url.href);
  await fresh.locator("#q-submit:enabled").waitFor();
  assert.equal(await fresh.locator("#q-location").inputValue(), city + ", ON");
  assert.equal(await fresh.locator("#q-package").inputValue(), url.searchParams.get("package") || "");
  assert.equal(await fresh.locator("#q-service").inputValue(), url.searchParams.get("service") || "");
  await fresh.close();
}

async function guideQuoteUrls(page) {
  const links = await page.locator("a[href]").evaluateAll(nodes => nodes.map(link => link.href));
  return links.map(link => new URL(link)).filter(link => ["/quote/", "/fr/soumission/"].includes(link.pathname));
}

async function checkMobileHeaderQuotes(browser, origin) {
  const page = await browser.newPage({viewport: {width: 320, height: 640}, hasTouch: true});
  const journeys = [
    ["/", "/quote/"],
    ["/fr/", "/fr/soumission/"],
    ["/services/interior-access-scaffolding/", "/quote/?service=interior"],
    ["/fr/territoire-desservi/ontario/toronto/", "/fr/soumission/#city=toronto"],
  ];
  for (const [path, quotePath] of journeys) {
    await page.goto(origin + path);
    const quote = page.locator("header .nav-quote");
    await page.locator("footer").scrollIntoViewIfNeeded();
    for (const open of [false, true]) {
      if (open) await page.getByRole("button", {name: "Menu", exact: true}).tap();
      // Test the visible hit target before tapping: Playwright can otherwise scroll it into view.
      assert(await quote.evaluate(link => {
        const rect = link.getBoundingClientRect();
        return rect.width > 0 && rect.top >= 0 && rect.bottom <= innerHeight &&
          rect.left >= 0 && rect.right <= innerWidth &&
          link.contains(document.elementFromPoint(rect.x + rect.width / 2, rect.y + rect.height / 2));
      }), `Mobile quote must stay on screen and tappable on ${path} (menu open: ${open})`);
    }
    await Promise.all([page.waitForURL(origin + quotePath), quote.tap()]);
  }
  await page.locator("#q-scope").fill("Repair a storefront");
  await page.locator("header .nav-quote").tap();
  assert.equal(await page.locator("#q-scope").inputValue(), "Repair a storefront");
  assert.equal(await page.locator("#q-location").inputValue(), "Toronto, ON");
  assert.equal(new URL(page.url()).hash, "#city=toronto");
  await page.close();
}

async function checkPackageCityJourneys(browser, origin) {
  const page = await browser.newPage();
  const journeys = [
    ["/service-area/ontario/greater-sudbury/", 0, "fr-CA", "greater-sudbury", "Grand Sudbury"],
    ["/fr/territoire-desservi/ontario/kitchener-waterloo/#city=kitchener", 1, "en-CA", "kitchener", "Kitchener"],
    ["/service-area/ontario/kitchener-waterloo/#city=waterloo", 0, "fr-CA", "waterloo", "Waterloo"],
  ];
  for (const [guide, index, locale, slug, label] of journeys) {
    await page.goto(origin + guide);
    const example = page.locator(".city-example-links").nth(index);
    const direct = new URL(await example.locator("a[href*='?package=']").getAttribute("href"), page.url());
    const hash = "#city=" + slug;
    assert.equal(direct.hash, hash);
    await example.locator("a:not([href*='?'])").click();
    assert.equal(new URL(page.url()).hash, hash);
    const translated = page.locator(`[data-locale-switch][hreflang="${locale}"]`);
    assert.equal(new URL(await translated.getAttribute("href"), page.url()).hash, hash);
    await translated.click();
    assert.equal(await page.locator("html").getAttribute("lang"), locale);
    for (const link of await guideQuoteUrls(page)) {
      assert.equal(link.search, direct.search);
      assert.equal(link.hash, hash);
    }
    const heads = await page.locator('head link[rel="canonical"], head link[rel="alternate"]').evaluateAll(links => links.map(link => link.href));
    assert(heads.every(href => !new URL(href).hash));
    const packageURL = new URL(page.url());
    await page.locator(".package-intro .button").click();
    assert.equal(await page.locator("#q-location").inputValue(), label + ", ON");
    assert.equal(await page.locator("#q-package").inputValue(), direct.searchParams.get("package"));
    assert.equal(await page.locator("#q-service").inputValue(), direct.searchParams.get("service"));
    packageURL.hash = "city=unlisted-private-address";
    await page.goto(packageURL.href);
    assert((await guideQuoteUrls(page)).every(link => !link.hash));
    assert((await page.locator("[data-locale-switch]").evaluateAll(links => links.map(link => link.hash))).every(hash => !hash));
  }
  await page.close();
  const native = await browser.newPage({javaScriptEnabled: false});
  await native.goto(origin + "/fr/territoire-desservi/ontario/grand-sudbury/");
  const direct = native.locator(".city-example-links a[href*='?package=']").first();
  const href = await direct.getAttribute("href");
  await direct.click();
  assert.equal(native.url(), origin + href);
  assert.equal(new URL(native.url()).hash, "#city=greater-sudbury");
  assert.equal(await native.locator("#q-location").count(), 1);
  await native.close();
}

async function checkCombinedGuide(browser, directory, origin, hubPath, quotePath, otherLocale) {
  const guidePath = hubPath + "kitchener-waterloo/";
  await directory.goto(origin + guidePath);
  const direct = await guideQuoteUrls(directory);
  const general = direct.find(link => !link.search);
  assert.equal(general.hash, "#city=kitchener-waterloo");
  await checkFreshQuote(browser, general, "Kitchener–Waterloo");
  const examples = direct.filter(link => link.searchParams.has("package"));
  const names = ["Kitchener", "Waterloo"];
  assert.deepEqual(new Set(examples.map(link => link.hash)), new Set(names.map(name => "#city=" + name.toLowerCase())));
  for (const link of examples) {
    const city = names.find(name => link.hash === "#city=" + name.toLowerCase());
    await checkFreshQuote(browser, link, city);
  }
  for (const city of names) {
    const hash = "#city=" + city.toLowerCase();
    await directory.goto(origin + hubPath);
    await directory.locator(`main a[href="${guidePath}${hash}"]`).first().click();
    assert.equal(directory.url(), origin + guidePath + hash);
    const chosen = await guideQuoteUrls(directory);
    // Changing municipality must preserve all the original service and package choices.
    assert.deepEqual(chosen.map(link => link.search).sort(), direct.map(link => link.search).sort());
    for (const link of chosen) {
      assert.equal(link.pathname, quotePath);
      assert.equal(link.hash, hash);
    }
    const alternate = directory.locator(`a[data-locale-switch][hreflang="${otherLocale}"]`);
    await alternate.click();
    assert.equal(await directory.locator("html").getAttribute("lang"), otherLocale);
    assert.equal(new URL(directory.url()).hash, hash);
    const translated = await guideQuoteUrls(directory);
    assert.ok(translated.every(link => link.hash === hash));
    const translatedExample = translated.find(link => link.searchParams.has("package"));
    assert.ok(translatedExample.searchParams.has("service"));
    await checkFreshQuote(browser, translatedExample, city);
  }
}

async function checkCityLinks(browser, origin) {
  const directory = await browser.newPage();
  for (const locale of ["en", "fr"]) {
    const hubPath = locale === "fr" ? "/fr/territoire-desservi/ontario/" : "/service-area/ontario/";
    const quotePath = locale === "fr" ? "/fr/soumission/" : "/quote/";
    const otherLocale = locale === "fr" ? "en-CA" : "fr-CA";
    for (const name of singleCities) {
      const slug = citySlug(name);
      const currentName = cityLabel(name, locale === "fr");
      const translatedName = cityLabel(name, locale === "en");
      const guidePath = hubPath + citySlug(currentName) + "/";
      await directory.goto(origin + hubPath);
      await directory.locator(`main a[href="${guidePath}"]`).first().click();
      assert.equal(new URL(directory.url()).pathname, guidePath);
      const href = await directory.locator(`header a[href^="${quotePath}"]`).getAttribute("href");
      assert.equal(href, quotePath + "#city=" + slug);
      await checkFreshQuote(browser, new URL(href, directory.url()), currentName);
      const example = directory.locator("article a[href*='package=']").first();
      const exampleUrl = new URL(await example.getAttribute("href"), directory.url());
      assert.equal(exampleUrl.hash, "#city=" + slug);
      await example.click();
      await directory.locator(`a[data-locale-switch][hreflang="${otherLocale}"]`).click();
      await directory.locator("#q-submit:enabled").waitFor();
      assert.equal(await directory.locator("html").getAttribute("lang"), otherLocale);
      assert.equal(new URL(directory.url()).hash, "#city=" + slug);
      assert.equal(await directory.locator("#q-location").inputValue(), translatedName + ", ON");
      assert.equal(await directory.locator("#q-package").inputValue(), exampleUrl.searchParams.get("package"));
      assert.equal(await directory.locator("#q-service").inputValue(), exampleUrl.searchParams.get("service"));
      if (currentName !== translatedName) {
        // A visitor can explicitly re-enter the city spelling they want in the request.
        const location = directory.locator("#q-location");
        await location.fill("");
        await location.fill(translatedName + ", ON");
        await directory.locator(`a[data-locale-switch][hreflang="${locale}-CA"]`).click();
        await directory.locator("#q-submit:enabled").waitFor();
        assert.equal(await location.inputValue(), translatedName + ", ON");
      }
    }
    await checkCombinedGuide(browser, directory, origin, hubPath, quotePath, otherLocale);
  }
  await directory.goto(origin + "/quote/#city=arbitrary-location");
  await directory.locator("#q-submit:enabled").waitFor();
  assert.equal(await directory.locator("#q-location").inputValue(), "");
  await directory.close();
}

async function submitCityExample(browser, origin, city, editedLocation) {
  const page = await browser.newPage();
  const visited = [];
  page.on("framenavigated", frame => visited.push(frame.url()));
  page.on("request", request => visited.push(request.url()));
  const slug = citySlug(city);
  const guideLocation = city + ", ON";
  const frenchLocation = cityLabel(city, true) + ", ON";
  const scope = "Accès temporaire pour un chantier fictif à " + city + ".";
  await page.goto(origin + "/service-area/ontario/" + slug + "/");
  const example = page.locator('main a[href^="/quote/?"][href*="package="]').first();
  const href = new URL(await example.getAttribute("href"), page.url());
  const service = href.searchParams.get("service");
  const selectedPackage = href.searchParams.get("package");
  assert.ok(service && selectedPackage);
  await example.click();
  await page.locator("#q-submit:enabled").waitFor();
  assert.equal(await page.locator("#q-location").inputValue(), guideLocation);
  assert.equal(await page.locator("#q-package").inputValue(), selectedPackage);
  assert.equal(await page.locator("#q-service").inputValue(), service);
  await page.locator("#q-scope").fill(scope);
  const frenchQuote = new URL(await page.locator('a[data-locale-switch][hreflang="fr-CA"]').getAttribute("href"), page.url());
  assert.equal(frenchQuote.hash, "#city=" + slug);
  assert.equal(frenchQuote.searchParams.get("package"), selectedPackage);
  assert.equal(frenchQuote.searchParams.get("service"), service);
  await page.locator('a[data-locale-switch][hreflang="fr-CA"]').click();
  await page.locator("#q-submit:enabled").waitFor();
  assert.equal(new URL(page.url()).pathname, "/fr/soumission/");
  assert.equal(await page.locator("#q-location").inputValue(), frenchLocation);
  assert.equal(await page.locator("#q-package").inputValue(), selectedPackage);
  assert.equal(await page.locator("#q-service").inputValue(), service);
  assert.equal(await page.locator("#q-scope").inputValue(), scope);
  if (editedLocation) {
    await page.locator("#q-location").fill(editedLocation);
    for (const language of ["en-CA", "fr-CA"]) {
      await page.locator(`a[data-locale-switch][hreflang="${language}"]`).click();
      await page.locator("#q-submit:enabled").waitFor();
      assert.equal(await page.locator("#q-location").inputValue(), editedLocation);
    }
  }
  await page.locator("#q-name").fill("Exemple " + city);
  await page.locator("#q-email").fill(slug + "@example.invalid");
  await page.locator("#q-submit").click();
  await page.locator("#q-receipt:visible").waitFor();
  assert.ok(visited.every(url => !url.includes("SyntheticProjectLocation")));
  await page.close();
  return { service, selectedPackage, scope, location: editedLocation || frenchLocation };
}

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
    await checkMobileHeaderQuotes(browser, url);
    await checkPackageCityJourneys(browser, url);
    await checkCityLinks(browser, url);
    const en = await browser.newPage({ viewport: { width: 1440, height: 1000 }, locale: "en-CA" });
    en.setDefaultTimeout(10000);
    await en.goto(url + "/service-area/");
    await en.locator("#project-location").fill("Example City");
    await en.locator("form.area-form button").click();
    await en.locator("#q-submit:enabled").waitFor();
    assert.equal(await en.locator("#q-location").inputValue(), "Example City");
    assert.equal(en.url(), url + "/quote/");
    await en.goto(url + "/services/storefront-facade-scaffolding/");
    await en.locator('a[href="/quote/?service=exterior"]').first().click();
    assert.equal(await en.locator("#q-service").inputValue(), "exterior");
    assert.equal(await en.locator("#q-package").inputValue(), "");
    await en.goto(url + "/services/access-packages/");
    await en.locator('#glazing-bay a[href*="package=glazing-bay"]').click();
    assert.equal(await en.locator("#q-package").inputValue(), "glazing-bay");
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
    await fr.goto(url + "/project-examples/");
    await fr.locator('#atrium-lighting a[href*="package=atrium-lighting"]').tap();
    assert.equal(await fr.locator("#q-package").inputValue(), "atrium-lighting");
    assert.equal(await fr.locator("#q-service").inputValue(), "interior");
    await fr.locator("#q-name").fill("Gestionnaire exemple");
    await fr.locator("#q-location").fill("Ville exemple");
    await fr.locator("#q-phone").fill("514 555-0100");
    await fr.locator("#q-scope").fill("Atteindre le plafond de l’atrium.");
    await fr.locator("#q-photos").setInputFiles(photo("remove-me.png"));
    const switcher = fr.locator('a[data-locale-switch][hreflang="fr-CA"]');
    await switcher.click();
    await fr.locator("#q-submit:enabled").waitFor();
    assert.equal(await fr.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth), true);
    assert.equal(await fr.locator("#q-name").inputValue(), "Gestionnaire exemple");
    assert.equal(await fr.locator("#q-service").inputValue(), "interior");
    assert.equal(await fr.locator("#q-package").inputValue(), "atrium-lighting");
    assert.equal(await fr.locator("#q-package option:checked").textContent(), "Accès aux luminaires d’un atrium");
    assert.match(await fr.locator("#q-photo-status").textContent(), /de nouveau/);
    assert.equal(await fr.locator("#q-files li").count(), 0);
    await fr.locator("#q-submit").tap();
    await fr.locator("#q-receipt:visible").waitFor({ timeout: 10000 });
    assert.equal(await fr.locator("#q-receipt-heading").textContent(), "Demande d’essai reçue");

    // Reject an oversized photo, then simulate a transport failure and retry the same draft.
    await fr.goto(url + "/fr/territoire-desservi/");
    await fr.locator('a[data-quote-city="Gatineau, QC"]').tap();
    await fr.locator("#q-submit:enabled").waitFor();
    assert.equal(fr.url(), url + "/fr/soumission/");
    assert.equal(await fr.locator("#q-location").inputValue(), "Gatineau, QC");
    await fr.locator("#q-package").selectOption("interior-tower");
    assert.equal(await fr.locator("#q-service").inputValue(), "interior");
    await fr.locator("#q-service").selectOption("exterior");
    assert.equal(await fr.locator("#q-package").inputValue(), "");
    assert.ok(await fr.locator('#q-package option[value="interior-tower"]').isDisabled());
    await fr.locator("#q-service").selectOption("interior");
    await fr.locator("#q-package").selectOption("stairwell-painting");
    await fr.locator("#q-name").fill("Essai de reprise");
    await fr.locator("#q-phone").fill("514 555-0130");
    await fr.locator("#q-scope").fill("Accès à la cage d’escalier.");
    await fr.locator("#q-photos").setInputFiles({ name: "large.png", mimeType: "image/png", buffer: Buffer.alloc(5 * 1024 * 1024 + 1) });
    await fr.locator("#q-error-photos:visible").waitFor();
    assert.match(await fr.locator("#q-error-photos").textContent(), /5 Mio/);
    await fr.locator("#q-photos").setInputFiles(photo("retry.png"));
    await fr.route("**/api/quote", route => route.abort("failed"), { times: 1 });
    await fr.locator("#q-submit").tap();
    await fr.locator("#q-alert:visible").waitFor();
    assert.equal(await fr.locator("#q-name").inputValue(), "Essai de reprise");
    assert.equal(await fr.locator("#q-package").inputValue(), "stairwell-painting");
    assert.equal(await fr.locator("#q-files li").count(), 1);
    await fr.locator("#q-submit").tap();
    await fr.locator("#q-receipt:visible").waitFor({ timeout: 10000 });

    const cityExamples = [
      await submitCityExample(browser, url, "Ottawa", "SyntheticProjectLocation, Ottawa"),
      await submitCityExample(browser, url, "Richmond Hill"),
      await submitCityExample(browser, url, "Greater Sudbury", "SyntheticProjectLocation, Grand Sudbury"),
      await submitCityExample(browser, url, "Whitby", "SyntheticProjectLocation, Whitby"),
      await submitCityExample(browser, url, "Sault Ste. Marie"),
      await submitCityExample(browser, url, "Quinte West"),
      await submitCityExample(browser, url, "Timmins"),
    ];
    const query = "import sys, json, sqlite3; db=sqlite3.connect(sys.argv[1]); print(json.dumps([(json.loads(d), n) for d,n in db.execute('SELECT e.details, count(a.filename) FROM enquiries e LEFT JOIN attachments a ON a.reference=e.reference GROUP BY e.request_id ORDER BY e.accepted_utc')]))";
    const result = spawnSync(python, ["-B", "-c", query, receiver], { encoding: "utf8" });
    assert.equal(result.status, 0);
    const rows = JSON.parse(result.stdout);
    assert.deepEqual(rows.map(row => row[1]), [2, 0, 1, ...cityExamples.map(() => 0)]);
    assert.equal(rows[0][0].access, "Keep the shop entrance open.");
    assert.equal(rows[0][0].duration, "2 days");
    assert.equal(rows[0][0].package, "glazing-bay");
    assert.equal(rows[1][0].locale, "fr");
    assert.equal(rows[1][0].email, "");
    assert.equal(rows[1][0].target_date, "");
    assert.equal(rows[1][0].height, "");
    assert.equal(rows[1][0].package, "atrium-lighting");
    assert.equal(rows[1][0].service, "interior");
    assert.equal(rows[2][0].location, "Gatineau, QC");
    assert.equal(rows[2][0].package, "stairwell-painting");
    for (const [index, example] of cityExamples.entries()) {
      const [saved] = rows[index + 3];
      assert.equal(saved.locale, "fr");
      assert.equal(saved.location, example.location);
      assert.equal(saved.scope, example.scope);
      assert.equal(saved.package, example.selectedPackage);
      assert.equal(saved.service, example.service);
    }
    const testedGuides = (singleCities.length + 1) * 2;
    console.log(`${testedGuides} city landing pages and ${rows.length} quote submissions passed, including Kitchener and Waterloo selection, shared links, bilingual packages, edited locations and photo retry.`);
  } finally {
    if (browser) await browser.close();
    host.kill("SIGINT");
    await done;
  }
}
run().catch(error => { console.error(error); process.exitCode = 1; });
