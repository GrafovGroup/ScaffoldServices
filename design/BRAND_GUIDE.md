# Scaffold Services · Crossbrace

The owner selected the Crossbrace emblem on 5 December 2026 and Russo One lettering on 6 December. Both the English and Canadian French previews use the same two-line name, **Scaffold Services**. The header and footer logos link to the home page in the visitor’s language.

## Artwork

| Use | File |
| --- | --- |
| Light backgrounds, including the white footer badge | [Primary editable SVG](../public/assets/brand/crossbrace.svg) |
| Dark backgrounds, including the shared header | [Reverse SVG](../public/assets/brand/crossbrace-reverse.svg) |
| Full-width footer lettering | [Single-line white wordmark](../public/assets/brand/crossbrace-footer-type.svg) |
| Single-ink reproduction | [Monochrome SVG](../public/assets/brand/crossbrace-mono.svg) |
| Small square placements where the name already appears nearby | [Compact emblem](../public/assets/brand/crossbrace-compact.svg) |
| Browser tab | [Favicon](../public/assets/brand/favicon.svg) |
| Raster applications on light backgrounds | [Transparent PNG, 894 × 205](../public/assets/brand/crossbrace.png) |
| Shared English and French link previews | [Social image, 1200 × 630](../public/assets/brand/social.png) |

The original uprights and diagonal form one continuous outline. Both words use outlines from Russo One by Jovanny Lemonad, so the logo renders independently of the browser’s installed fonts. [Selected lettering study](logos/type-options/russo-one.svg) · [Russo One licence](https://github.com/google/fonts/blob/main/ofl/russoone/OFL.txt)

## Alignment and spacing

Scale the complete logo uniformly from its 389 × 89 viewBox. The emblem and stacked words share the same top and bottom edges, from y = 2 to y = 86.66. Both words start at x = 102.731, leaving a 17.20-unit gap from the emblem.

At the 136 CSS px mobile header width, the emblem and stacked words are each about 30 px tall, with about 6 px between them. Keep at least one emblem-to-word gap clear around the mark, with a minimum of 8 px on each side at mobile size. Use the compact emblem for smaller square placements.

## Colour and type

| Role | Value | Application |
| --- | --- | --- |
| Ink | `#0B0B0B` | Primary lettering, dark text and dark surfaces |
| Ground | `#EFEFEC` | Light page ground and reverse lettering |
| Construction orange | `#FF5A1F` | Crossbrace emblem and accent |

Set the main headings in **Zalando Sans Expanded 900**. Use **Inter** for menus, running text and form fields. Self-host the Latin webfonts for both languages and keep the Crossbrace wordmark as outlined artwork. [Font files and licences](../public/assets/fonts/)

Earlier lettering studies paired the emblem with three other typefaces. [Barlow Semi Condensed](logos/type-options/barlow-semi-condensed.svg) · [Archivo Black](logos/type-options/archivo-black.svg) · [Space Mono](logos/type-options/space-mono.svg)

Use the reverse lockup in the compact dark header on every public-facing English and French route. Its three primary links are Services, Projects and Service area, localized as Services, Projets and Territoire desservi. On a homepage, Services jumps to the service selector. Elsewhere it opens the Services overview in the current language. Keep the language switch visible and the mobile quote action pinned, including when the menu is open.

In the footer, place the primary logo on a white badge beside the navigation and contact details. Set the two Russo One words on one line below the Canadian origin statement. Scale the lettering to the width of the content while preserving its 589 × 41 proportions.

The Service selector gives exterior and interior access equal prominence on each homepage, with a distinct scene and a direct link to each service. Below the selector, use the original corner-building render in English and the architectural model in French. [Media record](../docs/MEDIA.md)

The 5 December public release used the Climvora-inspired three-line headline and a light masthead above its storefront image and service details.

## Updating artwork

Edit the primary SVG, then regenerate the variants by running `node design/export-crossbrace.cjs` from the project root with Node and the `sharp` package available. The static site build uses the checked-in exports. The [comparison board](index.html) and [five-concept sheet](concept-sheet.png) retain the historical studies.
