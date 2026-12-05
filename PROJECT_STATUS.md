# Scaffold Services project status

**5 December 2026 · Working preview.** The owner selected **Crossbrace** for Scaffold Services. The English and Canadian French previews use its stacked wordmark, braced emblem, charcoal header, paper ground and orange quote action. The [brand guide](design/BRAND_GUIDE.md) identifies the approved artwork and its sizing rules.

## Scope and evidence

| Item | Current state | Source or next dependency |
| --- | --- | --- |
| Offering | Commercial scaffolding for storefronts and low-rise façades, and interior access for maintenance. The customer’s trade does the repairs. | Owner-supplied project brief in the master prompt |
| Buyers | Commercial trades, contractors, facility and property managers | Project brief |
| Location | Enquiries for Canadian sites. Delivery, dates and crews are assessed individually. No confirmed operating-area pages or office claims. | Operator to confirm any geographic claims |
| Contact | Quote flow is local and test-only. The default phone in the brief has not been tested for this brand. The proposed email is unverified. | Confirm the operator, routing and production recipient before enabling public channels |
| Project imagery | Three generated illustrations labelled on the site. Editable concept artwork and font licences are included. | [Media provenance](docs/MEDIA.md) and [brand guide](design/BRAND_GUIDE.md) |
| Existing domain | A Spaceship sale landing page was observed at the apex during research. Control is unverified. | [Baseline and source](docs/RESEARCH.md) |
| Exclusions | Equipment-only hire, covered walkways, engineering, shoring, swing stages and emergency dispatch | Outside the two approved launch offers |
| Source | GitHub repository GrafovGroup/ScaffoldServices, branch codex/bilingual-preview, based on `36cea3b372b93e8b4b619bffacf5d1d14405bad1`. Run `git rev-parse HEAD` for the exact current checkout revision. | Original prompt blob `7d5c49ddb70477314ba5caca0b048609d18551a4` |
| Release | Local preview only. No production deployment, DNS/mail changes, search submissions or analytics integrations. | Separate authorization and verified host/domain/delivery settings |

The owner authorized pushing the Crossbrace preview to `codex/bilingual-preview` in the supplied GitHub repository. The preview receiver is local. The production domain and email delivery still need their own setup.

## Implemented

The two homepages, comparison pages, both service detail pages, audience checklists, availability pages, about pages, quote pages and privacy pages are rendered from source. Each language also has a localized 404. The [route map](docs/RESEARCH.md) records nine regular page pairs. The owner-only comparison board includes five editable identity studies and their desktop/mobile applications.

Working journeys include contextual service selection, private city or postal code transfer, a language switch with same-tab draft transfer, optional project photos, written scope and timing fields, localized errors, and an acknowledged receipt after private receiver acceptance. Dates and an exact height may be left open. No customer email is sent.

## Verification

- Crossbrace passed 160 Chromium route and viewport checks across all 20 English and French page paths at eight widths from 320 to 1440 CSS pixels. At a 136 px logo width, the emblem and stacked words both measure 39 px tall with an 8 px gap. The header and footer use the same geometry. Keyboard menu access and the language switch passed at phone widths.
- The branded build passed ten regression tests and three end-to-end quote journeys with the temporary local receiver.
- The static build generated 18 regular route documents and two localized 404 documents. The sitemap has 18 production-canonical example URLs. Every preview response carries a noindex header. The private preview binds only to loopback.
- Checked English and French at 320, 390, 768, 1024 and 1440 CSS pixels in Chromium. Corrected a stylesheet parsing problem and a narrow French header wrap during review. Keyboard dismissal was exercised on the mobile menu. The five concepts were checked at phone, tablet and desktop widths, including navigation and vector downloads.
- The English two-day storefront enquiry arrived with two photos and the shop-entrance request. The French phone-only atrium enquiry arrived without photos, height, date or email. After a file-size error and a simulated failed delivery, the form preserved its text and selected photo, and a retry succeeded. Three browser journeys produced three private test records with 2, 0 and 1 attachments.
- HTTP integration tests covered server-side validation, JPEG/PNG/HEIC decoding, private normalized files, localized errors, repeated submissions and fail-closed delivery. No operator inbox or public form delivery was tested.
- Device checks used Chrome emulation. Real-device Safari and Android, production performance, public-host routing, recipient delivery and field search performance remain unverified.

## Resume

Confirm the production host, operator contact, private delivery destination and domain control as part of a separately authorized release. The [README](README.md) describes build, local testing and the remaining host-specific work.
