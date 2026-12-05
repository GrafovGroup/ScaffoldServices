# ScaffoldServices.ca

A local bilingual preview for the two services in the [project master prompt](ScaffoldServices-Codex-Master-Prompt.md). Both languages use the approved Crossbrace identity. The original design studies are at `/design/`. English starts at `/` and Canadian French at `/fr/`.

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

Prepare a separate build for an authorized production release. Exclude the owner board and raw media, set up HTTPS and clean directory routes, preserve real 404 statuses and language-specific responses, confirm the final canonical origin, and update the preview-only form, receipt and privacy copy to describe the verified production flow. Recheck real delivery and attachment retrieval against an authorized test recipient before enabling customer intake. Change indexing controls only in the authorized public release. DNS, mail routing, publication and search submissions require separate owner authorization.
