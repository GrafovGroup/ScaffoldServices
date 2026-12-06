# Scaffold Services project status

**6 December 2026 · Photo uploads and site visit checklists published on WHC.** Both quote forms accept optional project photos. The checklists link from the services, access packages and quote forms. The public English and French checklists each printed on one Letter or A4 page. All 485 public files matched the release, and both localized 404 checks passed. [English checklist](https://scaffoldservices.ca/site-visit-checklist/) · [French checklist](https://scaffoldservices.ca/fr/liste-de-visite-de-chantier/) · [Published revision](https://github.com/GrafovGroup/ScaffoldServices/commit/2f686411006a2c50c4390616225f07cca91412df)

**6 December 2026 · Sitewide dark header published on WHC.** All 136 English and French pages now share the homepage’s dark header, reverse wordmark and orange quote button. City, service and package pages carry the visitor’s selection into the localized quote form. Each stylesheet and script has a content-hashed filename so returning visitors receive the updated header despite WHC’s seven-day asset cache. WHC verified a private copy of the previous release files before publication. [English services](https://scaffoldservices.ca/services/) · [Services en français](https://scaffoldservices.ca/fr/services/) · [Published revision](https://github.com/GrafovGroup/ScaffoldServices/commit/602dc74a672f1c408b54cf0b21ee9d2b8c000171)

**6 December 2026 · Service selector published on WHC.** Both homepages open with exterior and interior access choices. The compact dark header keeps the quote action visible on mobile. WHC installed the six changed files from revision `613d5a40f44b2505f0935c920f7ae0fd3d9740d9` after verifying a private backup. All 472 public resources matched the release build over HTTPS. [English homepage](https://scaffoldservices.ca/) · [French homepage](https://scaffoldservices.ca/fr/) · [Published revision](https://github.com/GrafovGroup/ScaffoldServices/commit/613d5a40f44b2505f0935c920f7ae0fd3d9740d9)

**5 December 2026 · Published on WHC.** Release `594c2ff06f6a313add0cd596a45eb899ca935aa6` adds 22 localized package pages and distinct English and French editorial scenes. All 470 public resources matched the tested build over HTTPS. [Public site](https://scaffoldservices.ca/) · [Git revision](https://github.com/GrafovGroup/ScaffoldServices/commit/594c2ff06f6a313add0cd596a45eb899ca935aa6)

The owner selected **Crossbrace** for Scaffold Services. Both languages use the original outlined wordmark and braced emblem, black ink, an off-white ground and construction orange. The December 5 release paired a light masthead with a three-line headline and a storefront scene inspired by the Climvora layout. Headings use self-hosted Zalando Sans Expanded Black and body copy uses Inter. The [brand guide](design/BRAND_GUIDE.md) identifies the artwork, font sources and sizing rules.

## Scope and evidence

| Item | Current state | Source or next dependency |
| --- | --- | --- |
| Offering | Commercial scaffolding for storefronts and low-rise façades, and interior access for maintenance. The customer’s trade does the repairs. | Owner-supplied project brief in the master prompt |
| Buyers | Commercial trades, contractors, facility and property managers | Project brief |
| Location | Ontario has first priority. The two guides cover 96 Canadian enquiry locations, including 45 in Ontario. Delivery, dates and crews are checked for each site. | Operator to confirm any geographic claims |
| Contact | The release uses Formspree for English and French quote requests. The private preview has its own test receiver. | Confirm notification delivery at the intended recipient |
| Project imagery | The redesign assigns one editorial scene to each of 148 placements, 74 per language, including two original homepage building renders. The 44 city guides contain 88 fictional local briefs, available in both languages. | [Media provenance](docs/MEDIA.md) and [brand guide](design/BRAND_GUIDE.md) |
| Existing domain | The public apex served a Spaceship sale page at the research baseline. The owner’s existing WHC plan now serves the release from a dedicated document root. The apex A record in the WHC registrar zone points to the new origin, with www following its existing CNAME. | [Original baseline](docs/RESEARCH.md) and [release checks](docs/WHC_DEPLOY.md) |
| Exclusions | Equipment-only hire, covered walkways, engineering, shoring, swing stages and emergency dispatch | Outside the two approved launch offers |
| Source | GitHub repository GrafovGroup/ScaffoldServices, branch codex/bilingual-preview, based on `36cea3b372b93e8b4b619bffacf5d1d14405bad1`. Run `git rev-parse HEAD` for the exact current checkout revision. | Original prompt blob `7d5c49ddb70477314ba5caca0b048609d18551a4` |
| Hosting | WHC serves the redesign over HTTPS. Public checks verified the English and French homes, quote pages, localized errors and redirects from HTTP and www. | [Public site](https://scaffoldservices.ca/) and [deployment record](docs/WHC_DEPLOY.md) |

The owner authorized pushing the Crossbrace preview to `codex/bilingual-preview` in the supplied GitHub repository.

## Implemented

The current build has 68 regular page pairs and a pair of localized 404s, for 138 paths. It includes the two core service pages, the access catalogue and its 11 package pages, project examples, audience checklists, quote forms and 44 city guides covering all 45 listed Ontario municipalities. The [coverage record](docs/COVERAGE.md) lists the city routes and municipal references. The owner-only comparison board includes five editable identity studies and their desktop/mobile applications.

Customers can request nine types of trade access and two installed equipment configurations. The new scopes serve window perimeter sealant, low-rise cladding repairs and high-wall acoustic panels. Each package has its own page in each language, with planning guidance, two practical questions and a quote link that carries the package and service. The forms preserve the city from a local project enquiry and support same-tab language switching. User-entered addresses and postal codes stay out of URLs. The preview receiver and Formspree release form accept up to three project photos, up to 5 MiB each. The release form submits directly to Formspree and displays a receipt after the provider confirms acceptance. Dates and an exact height may be left open.

## Current build checks

One authorized test quote from each live form reached Formspree. The English Toronto and French Ottawa submissions each showed their distinct sample JPEG in the form’s submission archive. Both forms displayed a receipt in the submitting language.

Public HTTPS checks matched all 479 files to the sitewide header release and confirmed both localized 404 responses. Chromium passed 48 mobile journeys across the two languages at 320 and 390 CSS pixels, covering new and returning visitors. The quote button stayed visible and tappable after scrolling and with the menu open. City and package selections reached the matching form, and activating the header on an open form preserved the edited draft.

On December 6, live Chromium checks covered both homepages at 320, 360, 390, 768 and 1440 CSS pixels. The quote button remained visible and unobstructed at the top, midpoint and bottom of the page, including with the mobile menu open. Sixteen emulated touchscreen taps and two desktop clicks reached the correct localized quote forms over HTTPS.

The release build’s sitemap includes 132 indexable URLs with language alternates and references to the editorial images that appear on each page. The preview sitemap includes all 136 regular paths. Each of the 148 editorial placements has a localized description and requires dedicated 1440 × 960 and 720 × 480 WebPs, for 296 scene files. The build checks missing derivatives, missing alt text and reused placement IDs. The regression suite checks actual WebP dimensions, duplicate image data across both languages, catalogue links, quote context and social preview metadata. [Scene briefs](source-media/scene-briefs.json) · [Alt text manifest](media-manifest.json) · [Site tests](tests/test_site.py)

## Search engine verification

Google verified the domain property `scaffoldservices.ca` on December 6, 2026, using a TXT record in the authoritative WHC DNS zone. After resubmission, Search Console reported **Success**, a December 6 read date and 132 discovered pages, including the two new checklists. Google also confirmed individual indexing requests for both checklist URLs and added them to its crawl queue. Keep the verification TXT record in place. [Google sitemap report](https://search.google.com/search-console/sitemaps?resource_id=sc-domain%3Ascaffoldservices.ca) · [Public sitemap](https://scaffoldservices.ca/sitemap.xml)

Bing verified the HTTPS site on December 6 using its CNAME in the same WHC zone. Webmaster Tools processed the resubmitted sitemap and reported **Success** with 132 discovered URLs on December 6. IndexNow also returned HTTP 200 for the 132 updated URLs. Keep the verification CNAME and the repository’s Bing verification file in place. [Bing sitemap report](https://www.bing.com/webmasters/sitemaps?siteUrl=https%3A%2F%2Fscaffoldservices.ca%2F) · [Bing verification file](public/BingSiteAuth.xml)

## Earlier verification checkpoints

- At the December 5 redesign launch, all 17 automated regression tests passed. Chromium verified 88 localized city pages, 10 private quote submissions, and English and French Formspree success and error handling with intercepted responses. All 148 editorial scenes received a visual review and a localized description. A perceptual comparison of full, mirrored and cropped images flagged no duplicate scenes.
- Bing accepted an IndexNow submission containing all 130 URLs in the public sitemap on December 5 at 11:18 p.m. Toronto time. HTTP 202 acknowledges receipt with key validation pending. Search indexing and positions are unverified. [Public sitemap](https://scaffoldservices.ca/sitemap.xml) · [IndexNow response codes](https://www.indexnow.org/documentation#response)

- The preceding WHC release had 114 localized paths, including two 404s, and 108 marketing URLs in its sitemap. City and catalogue content was present in the initial HTML. Search indexing and rankings remain unverified.
- WHC served a trusted Let’s Encrypt certificate for the apex and `www` after cPanel installed the leaf certificate and intermediate chain on the site’s virtual host. Both localized quote pages passed public HTTPS verification. The renewal hook and private daily log are documented in the [certificate maintenance guide](docs/WHC_DEPLOY.md#maintain-the-whc-certificate).
- All 15 regression tests passed. Chromium checked all 88 localized city pages and completed 10 test quote submissions against the private receiver, including a Timmins project submitted in French. The eight new pages passed layout and language-switch checks at 320, 390, 768, 1024 and 1440 CSS pixels. Each of the 16 localized project-example links filled in the city, service and package and retained them after a language switch.
- Thirteen regression tests and three end-to-end Chromium quote journeys passed at the earlier national-directory checkpoint. Checks covered bilingual market coverage, city selection, catalogue preselection, server validation and the separate release-candidate build. Forty phone, tablet and desktop checks covered the homepages, city guides, catalogues and examples.
- At the original identity checkpoint, Crossbrace passed 160 Chromium route and viewport checks across all 20 English and French page paths at eight widths from 320 to 1440 CSS pixels. At a 136 px logo width, the emblem and stacked words both measure 39 px tall with an 8 px gap. The header and footer use the same geometry. Keyboard menu access and the language switch passed at phone widths.
- The branded build passed ten regression tests and three end-to-end quote journeys with the temporary local receiver.
- At that stage the preview sitemap contained 112 regular route URLs. The loopback preview served a noindex header.
- On the WHC origin, the English and French homes and quote pages, eight city pages, the sitemap, robots file and six front-end assets matched the release files. All three canonical redirect variants passed. English and French missing pages returned HTTP 404 with the correct localized page after installing the LiteSpeed-compatible error documents.
- The Formspree endpoint accepted a cross-origin preflight from the production origin. Intercepted browser tests covered accepted submissions, field errors, rate limiting, CAPTCHA, the native HTML fallback and bilingual draft transfer. Delivery of a real Formspree notification to the intended recipient remains unverified.
- Fifteen local HTTP/HTTPS checks passed on Apache 2.4.67 using the WHC release configuration. Checks covered host and HTTPS redirects with the city query intact, English and French 404 bodies and status codes, a missing asset, certificate validation files and a host-managed API fixture.
- Checked English and French at 320, 390, 768, 1024 and 1440 CSS pixels in Chromium. Corrected a stylesheet parsing problem and a narrow French header wrap during review. Keyboard dismissal was exercised on the mobile menu. The five concepts were checked at phone, tablet and desktop widths, including navigation and vector downloads.
- The English two-day storefront enquiry arrived with two photos and the shop-entrance request. The French phone-only atrium enquiry arrived without photos, height, date or email. After a file-size error and a simulated failed delivery, the form preserved its text and selected photo, and a retry succeeded. Three browser journeys produced three private test records with 2, 0 and 1 attachments.
- HTTP integration tests covered server-side validation, JPEG/PNG/HEIC decoding, private normalized files, localized errors, repeated submissions and fail-closed delivery. No operator inbox or public form delivery was tested.
- Device checks used Chrome emulation. Real-device Safari and Android, production performance, recipient delivery and field search performance remain unverified.

## Resume

Confirm an authorized test notification with the intended Formspree recipient. Use the [WHC deployment guide](docs/WHC_DEPLOY.md) for release and certificate maintenance. The [README](README.md) covers the public build and local testing.
