// Build the site first, then run with Playwright on NODE_PATH.
const assert = require("node:assert/strict");
const { spawn } = require("node:child_process");
const { once } = require("node:events");
const path = require("node:path");
const readline = require("node:readline");
const { chromium } = require("playwright");

const root = path.resolve(__dirname, "..");
const locales = [
  {
    path: "/services/access-packages/", quote: "/quote/", general: "scaffolding rental",
    queries: [
      ["tuckpointing", "masonry-repointing"], ["brick repair", "masonry-repointing"],
      ["BRICK-REPAIR", "masonry-repointing"], ["scaffolding rental for brick repair", "masonry-repointing"],
      ["exterior signage", "sign-band"], ["recaulk", "window-sealant"],
      ["change light bulbs", "atrium-lighting"], ["I need scaffolding to change a light bulb", "atrium-lighting"],
    ],
  },
  {
    path: "/fr/services/forfaits-acces/", quote: "/fr/soumission/", general: "location d’échafaudage",
    queries: [
      ["calfeutrer", "window-sealant"], ["calfeutreurs", "window-sealant"], ["changer des luminaires", "atrium-lighting"],
      ["joints de brique", "masonry-repointing"], ["ÉCLAIRAGE!", "atrium-lighting"],
      ["eclairage", "atrium-lighting"], ["réparer un mur de briques", "masonry-repointing"],
      ["J’ai besoin d’un échafaudage pour changer des luminaires", "atrium-lighting"],
      ["location d’échafaudage pour changer les luminaires", "atrium-lighting"],
    ],
  },
];

async function checkSearch(page, origin, locale) {
  await page.goto(origin + locale.path);
  const search = page.locator("#scope-search");
  const category = page.locator("#scope-category");
  const reset = page.locator("#scope-reset");
  const count = page.getByRole("status");
  const emptyQuote = page.locator("#scope-empty a");
  const cards = page.locator(".scope-option:visible");
  await search.waitFor();
  const total = await cards.count();
  assert.ok(total > 0);
  for (const [query, expected] of locale.queries) {
    await search.fill(query);
    assert.ok(await page.locator("#" + expected).isVisible(), query);
    const matches = await cards.count();
    assert.ok(matches < total, query);
    assert.match(await count.innerText(), new RegExp("^" + matches + "\\b"));
    assert.equal(await emptyQuote.isVisible(), false);
  }
  // Combine a matching text query with a conflicting category.
  const masonryQuery = locale.queries.find(([, id]) => id === "masonry-repointing")[0];
  await search.fill(masonryQuery);
  await category.selectOption("interior");
  assert.equal(await cards.count(), 0);
  assert.ok(await emptyQuote.isVisible());
  assert.equal(await emptyQuote.getAttribute("href"), locale.quote);
  await reset.focus();
  await reset.press("Enter");
  assert.equal(await search.inputValue(), "");
  assert.equal(await category.inputValue(), "");
  assert.ok(await search.evaluate(input => input === document.activeElement));
  assert.equal(await cards.count(), total);
  assert.equal(await emptyQuote.isVisible(), false);
  for (const id of ["exterior", "interior", "equipment"]) {
    await category.selectOption(id);
    const groups = await page.locator(".scope-group:visible").evaluateAll(nodes => nodes.map(node => node.id));
    assert.deepEqual(groups, [id]);
    assert.ok(await cards.count() > 0);
  }
  const equipment = await cards.count();
  await search.fill(locale.general);
  assert.equal(await cards.count(), equipment);
  assert.equal(await page.locator("#equipment .scope-option:visible").count(), equipment);
  await search.fill("xyzzy999");
  assert.equal(await cards.count(), 0);
  assert.match(await count.innerText(), locale.path.startsWith("/fr/") ? /aucun/i : /no packages/i);
  await emptyQuote.click();
  assert.equal(new URL(page.url()).pathname, locale.quote);
}

async function checkWithoutScripts(page, origin, locale) {
  await page.goto(origin + locale.path);
  assert.equal(await page.locator("#scope-search").isVisible(), false);
  assert.ok(await page.locator(".scope-jump").isVisible());
  await page.locator('.scope-jump a[href="#equipment"]').click();
  assert.equal(new URL(page.url()).hash, "#equipment");
  assert.ok(await page.locator("#equipment .scope-option").first().isVisible());
  const compare = page.locator("#compare-configurations");
  await compare.locator("summary").press("Enter");
  assert.ok(await compare.locator("a").first().isVisible());
}

async function run() {
  const site = process.env.SITE_TEST_ROOT || path.join(root, "dist");
  const host = spawn(process.env.PYTHON || "python3", ["-B", "-u", "preview.py", "--port", "0", "--root", site],
    {cwd: root, stdio: ["ignore", "pipe", "inherit"]});
  const stopped = once(host, "close");
  let browser;
  try {
    const output = readline.createInterface({input: host.stdout})[Symbol.asyncIterator]();
    const origin = (await output.next()).value?.match(/http:\/\/127\.0\.0\.1:\d+/)?.[0];
    assert.ok(origin, "Build the site before running the catalogue journeys.");
    browser = await chromium.launch({executablePath: process.env.CHROME_PATH});
    const page = await browser.newPage();
    const native = await browser.newPage({javaScriptEnabled: false});
    for (const locale of locales) {
      await checkSearch(page, origin, locale);
      await checkWithoutScripts(native, origin, locale);
    }
    console.log("English and French catalogue search, categories, reset, empty quote links and native browsing passed.");
  } finally {
    host.kill();
    if (browser) await browser.close();
    await stopped;
  }
}

run().catch(error => { console.error(error); process.exitCode = 1; });
