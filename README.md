# ScaffoldServices.ca

A local bilingual preview for the two services in the [project master prompt](ScaffoldServices-Codex-Master-Prompt.md). Both languages use the approved Crossbrace lockup, an ink, off-white and orange palette, Zalando Sans Expanded Black headlines and Inter body text. Start with the [Ontario project guide](http://127.0.0.1:43189/service-area/ontario/), [Canadian city directory](http://127.0.0.1:43189/service-area/), [access packages](http://127.0.0.1:43189/services/access-packages/) or [project examples](http://127.0.0.1:43189/project-examples/). The original design studies are at `/design/`. English starts at `/` and Canadian French at `/fr/`.

## Run the preview

From the project directory, with Python 3.9 or later, run these commands in order.

```sh
python3 build.py
python3 preview.py --port 43189
```

Open [the site](http://127.0.0.1:43189/) or [the five brand directions](http://127.0.0.1:43189/design/). The preview binds only to the local computer. Use sample project details and photos. Ctrl+C closes the server and clears its private test receiver.

The build uses the Python standard library and self-hosted fonts. Photo processing on the tested macOS system uses the included ImageIO tool `sips`. On other systems, install Pillow for JPEG and PNG and configure a supported HEIC decoder before promising that format. Run the supplied photo tests on the chosen host.

## Source

- [site_data.py](site_data.py) holds the brand name, locale routes, page metadata, scope, descriptions and estimating answers.
- [build.py](build.py) pre-renders the pages, sitemap, language alternates and structured data. [Public assets](public/assets/) provide styles, scripts, responsive illustrations and fonts.
- [geography.py](geography.py) maintains the Ontario and national enquiry guides. [city_content.py](city_content.py) assembles 44 bilingual guides covering all 45 Ontario directory entries. Kitchener and Waterloo share a guide that retains the selected municipality. Local project examples and municipal sources are grouped by [Durham](city_content_durham.py), [Halton](city_content_halton.py), [Peel and York](city_content_york_peel.py), [southwestern Ontario](city_content_southwest.py), [central and eastern Ontario](city_content_central_east.py), [Niagara](city_content_niagara.py) and [northern Ontario](city_content_north.py). [Coverage evidence](docs/COVERAGE.md) records the market definition and sources. [offerings.py](offerings.py) supplies the same package IDs to the catalogue, examples, quote form and receiver.
- [quote_flow.py](quote_flow.py) renders the localized form. [preview.py](preview.py) provides a server-validated local test receiver.
- [Identity board](design/index.html) and [brand record](design/BRAND_GUIDE.md) document the five concepts and the approved Crossbrace artwork. [Media record](docs/MEDIA.md) documents the generated illustrations.
- [Research and bilingual sitemap](docs/RESEARCH.md) records the five-competitor comparison, factual baseline, page purposes and prioritized opportunities.
- [Project status](PROJECT_STATUS.md) records release constraints, decisions and verification.

## Test

```sh
python3 build.py
python3 -m unittest discover -s tests -p 'test_*.py'
node --check public/assets/site.js
node --check public/assets/quote.js
node --check design/board.js
```

For the end-to-end journeys, use a local Playwright Chromium installation and run `node tests/quote-browser.cjs`. The script can use an existing Chrome binary via `CHROME_PATH`. Set `NODE_PATH` if Playwright is installed outside this repository. It starts a separate loopback server and tests with synthetic records. There is no project-specific lint configuration.

## Hosting and operator delivery

The build output in `dist/` is a private review bundle, including the owner’s design board. Do not upload the bundle as production. Hosting, domain control and production delivery are undecided. No environment variables can activate live delivery in this version.

Before release, choose the host and verify the domain, implement its server-side `POST /api/quote` adapter, configure a verified sender and private recipient, set provider credentials in the host’s secret store, and establish private attachment storage, access and retention. The preview validates these payloads with a local receiver. `python3 preview.py --mode production` serves local pages and returns HTTP 503 for quote submissions, including when the local test receiver would otherwise be available.

Run `python3 build.py --release-candidate` to review public crawl settings in a separate `dist-release/` directory. This command only builds files. It generates an allow-crawl robots.txt and a sitemap of 108 indexable marketing URLs, omits the owner board, and keeps both language versions of the quote form, privacy notice and error page out of the index. The default preview remains private and noindex. Before deploying an authorized release, set up HTTPS and clean directory routes, preserve real localized 404 statuses, confirm the canonical origin, and connect the live receiver. Update the test form, receipt and privacy copy to describe the verified production flow. Use the production host’s response headers. The loopback preview server sends a noindex header in all modes. Recheck real delivery and attachment retrieval against an authorized test recipient before enabling customer intake. Change indexing controls only in the authorized public release. DNS, mail routing, publication and search submissions require separate owner authorization.
