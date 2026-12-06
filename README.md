# ScaffoldServices.ca

A bilingual static site for the two services in the [project master prompt](ScaffoldServices-Codex-Master-Prompt.md). Both languages use the Crossbrace emblem with outlined Russo One lettering, an ink, off-white and orange palette, Barlow Semi Condensed headings and navigation, and Barlow body text. In the local preview, start with the [Ontario project guide](http://127.0.0.1:43189/service-area/ontario/), [Canadian city directory](http://127.0.0.1:43189/service-area/), [access packages](http://127.0.0.1:43189/services/access-packages/) or [project examples](http://127.0.0.1:43189/project-examples/). The original design studies are at `/design/` in the preview. English starts at `/` and Canadian French at `/fr/`.

## Run the preview

From the project directory, with Python 3.9 or later, run these commands in order.

```sh
python3 build.py
python3 preview.py --port 43189
```

Open [the site](http://127.0.0.1:43189/) or [the five brand directions](http://127.0.0.1:43189/design/). The preview binds only to the local computer. Use sample project details and photos. Ctrl+C closes the server and clears its private test receiver.

The build uses the Python standard library and self-hosted fonts. The private test receiver processes sample photos with the macOS ImageIO tool `sips`. On other development systems its photo tests require Pillow for JPEG and PNG and a supported HEIC decoder.

## Source

- [site_data.py](site_data.py) holds the brand name, locale routes, page metadata, scope, descriptions and estimating answers.
- [build.py](build.py) pre-renders 142 localized paths, including site visit checklists, quote comparison worksheets and scaffold safety guides in English and French. The release sitemap includes 136 indexable URLs.
- The [bilingual safety text and citations](scaffold_safety.py) supply both the web guides and the downloadable PDFs. After reviewing the sources and updating the review date, run `python3 scripts/build_safety_pdfs.py` with ReportLab installed. Commit the two regenerated PDFs under `public/resources/` with the text change. The hosting build serves these files directly.
- [geography.py](geography.py) maintains the Ontario and national enquiry guides. [city_content.py](city_content.py) assembles 44 bilingual guides covering all 45 Ontario directory entries. Kitchener and Waterloo share a guide that retains the selected municipality. Local project examples and municipal sources are grouped by [Durham](city_content_durham.py), [Halton](city_content_halton.py), [Peel and York](city_content_york_peel.py), [southwestern Ontario](city_content_southwest.py), [central and eastern Ontario](city_content_central_east.py), [Niagara](city_content_niagara.py) and [northern Ontario](city_content_north.py). [Coverage evidence](docs/COVERAGE.md) records the market definition and sources. [offerings.py](offerings.py) supplies the same package IDs to the catalogue, examples, quote form and receiver.
- [quote_flow.py](quote_flow.py) renders the localized form. [preview.py](preview.py) provides a server-validated local test receiver.
- The catalogue has 11 dedicated package pages in each language. Window perimeter sealant, low-rise cladding repair and high-wall acoustic panels are the latest trade-access scopes. Each package explains what to prepare and links to a quote with the service and package filled in.
- The 5 December 2026 redesign assigns a distinct scene to each of 148 editorial placements across English and French. Two original homepage renders and the planning examples are documented in the [media record](docs/MEDIA.md). The [scene briefs](source-media/scene-briefs.json) and [localized alt text](media-manifest.json) use the same placement IDs. Each scene requires two responsive WebPs, for 296 files in [the scenes directory](public/assets/scenes/).
- The [identity board](design/index.html) and [brand record](design/BRAND_GUIDE.md) document the five concepts and the approved Crossbrace artwork.
- [Research and bilingual sitemap](docs/RESEARCH.md) records the original five-provider comparison, a six-provider Ontario catalogue comparison, page purposes and the evidence behind the offerings.
- [Project status](PROJECT_STATUS.md) records release constraints, decisions and verification.

## Test

```sh
python3 build.py
python3 -m unittest discover -s tests -p 'test_*.py'
node --check public/assets/site.js
node --check public/assets/quote.js
node --check design/board.js
```

The site tests check every editorial placement against its localized alt text, both WebP dimensions, duplicate image payloads and page-specific social previews. For the end-to-end journeys, use a local Playwright Chromium installation and run `node tests/quote-browser.cjs`. The script can use an existing Chrome binary via `CHROME_PATH`. Set `NODE_PATH` if Playwright is installed outside this repository. It starts a separate loopback server and tests with synthetic records. There is no project-specific lint configuration.

Run `node tests/catalogue-browser.cjs` with the same Chrome settings to check English and French work descriptions, category filters, empty search results and browsing with JavaScript disabled.

## WHC release and quote delivery

Run `python3 build.py --release-candidate` to generate the public site in `dist-release/`. Deploy only the contents of that directory, including both its root and French `.htaccess` files, to the dedicated WHC document root for `scaffoldservices.ca`. The release allows crawling. The quote forms, privacy notices and error pages carry a noindex directive and stay out of its sitemap. The local preview in `dist/` also contains the owner’s private design board.

With the public build generated, run `node tests/formspree-browser.cjs` to exercise the Formspree integration in Chromium with intercepted provider responses.

The public forms submit directly to the Formspree endpoint configured in [site_data.py](site_data.py). Visitors may attach up to three JPEG, PNG or HEIC/HEIF photos, up to 5 MiB each. Formspree manages attachments and notification delivery. Confirm file uploads are enabled on the receiving plan before production use. The local preview uses its private `POST /api/quote` test receiver. WHC serves static files.

The [WHC deployment guide](docs/WHC_DEPLOY.md) covers document-root setup, origin checks, DNS cutover, localized 404s, Formspree delivery verification and rollback.
