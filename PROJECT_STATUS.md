# Scaffold Services project status

**5 December 2026 · Working preview.** The owner selected **Crossbrace** for Scaffold Services. The bilingual design pairs the original outlined wordmark and braced emblem with a light masthead, black ink, an off-white ground and construction orange. The Climvora reference informs the three-line headline and photo-and-details composition. Headings use self-hosted Zalando Sans Expanded Black and body copy uses Inter. The [brand guide](design/BRAND_GUIDE.md) identifies the artwork, font sources and sizing rules.

## Scope and evidence

| Item | Current state | Source or next dependency |
| --- | --- | --- |
| Offering | Commercial scaffolding for storefronts and low-rise façades, and interior access for maintenance. The customer’s trade does the repairs. | Owner-supplied project brief in the master prompt |
| Buyers | Commercial trades, contractors, facility and property managers | Project brief |
| Location | Ontario has first priority. The two guides cover 96 Canadian enquiry locations, including 45 in Ontario. Delivery, dates and crews are checked for each site. | Operator to confirm any geographic claims |
| Contact | Quote flow is local and test-only. The default phone in the brief has not been tested for this brand. The proposed email is unverified. | Confirm the operator, routing and production recipient before enabling public channels |
| Project imagery | Six generated illustrations accompany the site, including the project gallery and thirty-four city guides. The city guides contain sixty-eight fictional local briefs. Editable concept artwork and font licences are included. | [Media provenance](docs/MEDIA.md) and [brand guide](design/BRAND_GUIDE.md) |
| Existing domain | A Spaceship sale landing page was observed at the apex during research. Control is unverified. | [Baseline and source](docs/RESEARCH.md) |
| Exclusions | Equipment-only hire, covered walkways, engineering, shoring, swing stages and emergency dispatch | Outside the two approved launch offers |
| Source | GitHub repository GrafovGroup/ScaffoldServices, branch codex/bilingual-preview, based on `36cea3b372b93e8b4b619bffacf5d1d14405bad1`. Run `git rev-parse HEAD` for the exact current checkout revision. | Original prompt blob `7d5c49ddb70477314ba5caca0b048609d18551a4` |
| Release | Local preview only. No production deployment, DNS/mail changes, search submissions or analytics integrations. | Separate authorization and verified host/domain/delivery settings |

The owner authorized pushing the Crossbrace preview to `codex/bilingual-preview` in the supplied GitHub repository. The preview receiver is local. The production domain and email delivery still need their own setup.

## Implemented

The two homepages, comparison pages, both service detail pages, audience checklists, availability pages, about pages, quote pages and privacy pages are rendered from source. Each language also has a localized 404. The site has forty-six regular page pairs, including the Ontario guide, thirty-four dedicated city guides, the access catalogue and the project gallery. The [coverage record](docs/COVERAGE.md) lists the city routes and municipal references. The owner-only comparison board includes five editable identity studies and their desktop/mobile applications.

Customers can request six task-specific types of access and two installed equipment configurations. Working journeys include contextual package and service selection, a public city slug on links from the local guides, private transfer of user-entered addresses or postal codes, a language switch with same-tab draft transfer, optional project photos, written scope and timing fields, localized errors, and an acknowledged receipt after private receiver acceptance. Dates and an exact height may be left open. No customer email is sent.

## Verification

- The expanded build emits 94 localized paths, including two 404s. The release-candidate sitemap lists 88 marketing URLs. All city and package content is present in the initial HTML. Production deployment and live search visibility remain pending.
- Fourteen regression tests passed. Chromium checked all sixty-eight localized city guides and completed eight quote submissions against the private receiver. The Sault Ste. Marie example retained its punctuated city name, service, package and project description through the French quote form. The twelve new pages passed layout checks at 320, 390, 768 and 1440 CSS pixels. All twenty-four new English and French project-example links opened quotes with the expected city, service and package.
- Thirteen regression tests and three end-to-end Chromium quote journeys passed at the earlier national-directory checkpoint. Checks covered bilingual market coverage, city selection, catalogue preselection, server validation and the separate release-candidate build. Forty phone, tablet and desktop checks covered the homepages, city guides, catalogues and examples.
- At the original identity checkpoint, Crossbrace passed 160 Chromium route and viewport checks across all 20 English and French page paths at eight widths from 320 to 1440 CSS pixels. At a 136 px logo width, the emblem and stacked words both measure 39 px tall with an 8 px gap. The header and footer use the same geometry. Keyboard menu access and the language switch passed at phone widths.
- The branded build passed ten regression tests and three end-to-end quote journeys with the temporary local receiver.
- The default preview sitemap contains 92 regular route URLs. Every preview response carries a noindex header. The preview binds to loopback.
- Checked English and French at 320, 390, 768, 1024 and 1440 CSS pixels in Chromium. Corrected a stylesheet parsing problem and a narrow French header wrap during review. Keyboard dismissal was exercised on the mobile menu. The five concepts were checked at phone, tablet and desktop widths, including navigation and vector downloads.
- The English two-day storefront enquiry arrived with two photos and the shop-entrance request. The French phone-only atrium enquiry arrived without photos, height, date or email. After a file-size error and a simulated failed delivery, the form preserved its text and selected photo, and a retry succeeded. Three browser journeys produced three private test records with 2, 0 and 1 attachments.
- HTTP integration tests covered server-side validation, JPEG/PNG/HEIC decoding, private normalized files, localized errors, repeated submissions and fail-closed delivery. No operator inbox or public form delivery was tested.
- Device checks used Chrome emulation. Real-device Safari and Android, production performance, public-host routing, recipient delivery and field search performance remain unverified.

## Resume

Confirm the production host, operator contact, private delivery destination and domain control as part of a separately authorized release. The [README](README.md) describes build, local testing and the remaining host-specific work.
