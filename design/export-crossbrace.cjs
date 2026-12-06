// Authoring only. Run with Node and the sharp package available.
const fs = require("node:fs/promises");
const path = require("node:path");
const sharp = require("sharp");

const directory = path.resolve(__dirname, "../public/assets/brand");
const inks = { ink: "#0B0B0B", ground: "#EFEFEC", orange: "#FF5A1F" };

function paint(svg, group, colour) {
  const pattern = new RegExp('(<g id="' + group + '" fill=")#[a-fA-F0-9]{6}(")');
  if (!pattern.test(svg)) throw new Error("Missing colour group: " + group);
  return svg.replace(pattern, "$1" + colour + "$2");
}

function emblemDocument(group, background = "") {
  // The emblem's painted centre in the primary's coordinate system is (43.77, 44.33).
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="-4.23 -3.67 96 96" role="img" aria-labelledby="title">
  <title id="title">Scaffold Services</title>
${background}${group}
</svg>
`;
}

function footerWordmark(primary) {
  const words = ["SCAFFOLD", "SERVICES"].map(word => {
    const path = primary.match(new RegExp('<path aria-label="' + word + '" d="[^"]+"\\s*/>'));
    if (!path) throw new Error("Missing word outline: " + word);
    return path[0];
  });
  // Lift the second line to the first baseline and leave half a cap height between words.
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="102 1 589 41" role="img" aria-labelledby="title" fill="${inks.ground}">
  <title id="title">Scaffold Services</title>
  ${primary.match(/<metadata>[\s\S]*?<\/metadata>/)?.[0] || ""}
  ${words[0]}
  <g transform="translate(303 -45.66)">${words[1]}</g>
</svg>
`;
}

async function save(name, svg) {
  await fs.writeFile(path.join(directory, name), svg);
}

async function exportAssets() {
  const primary = await fs.readFile(path.join(directory, "crossbrace.svg"), "utf8");
  const reverse = paint(paint(primary, "emblem", inks.orange), "lettering", inks.ground);
  const mono = paint(primary, "emblem", inks.ink);
  const emblem = primary.match(/  <g id="emblem"[^>]*>[\s\S]*?<\/g>/)?.[0];
  if (!emblem) throw new Error("Missing emblem outline in the primary SVG");

  await save("crossbrace-reverse.svg", reverse);
  await save("crossbrace-mono.svg", mono);
  await save("crossbrace-footer-type.svg", footerWordmark(primary));
  await save("crossbrace-compact.svg", emblemDocument(emblem));
  const tile = '  <rect x="-4.23" y="-3.67" width="96" height="96" rx="8" fill="' + inks.ink + '"/>\n';
  await save("favicon.svg", emblemDocument(paint(emblem, "emblem", inks.orange), tile));

  async function raster(svg, width) {
    return sharp(Buffer.from(svg), { density: 288 }).resize({ width }).png().toBuffer();
  }
  await fs.writeFile(path.join(directory, "crossbrace.png"), await raster(primary, 894));

  // A language-neutral social card uses the reverse lockup and its own clear space.
  const logo = await raster(reverse, 820);
  await sharp({ create: { width: 1200, height: 630, channels: 3, background: inks.ink } })
    .composite([{ input: logo, gravity: "centre" }])
    .png().toFile(path.join(directory, "social.png"));
}

exportAssets().catch(error => { console.error(error.message); process.exitCode = 1; });
