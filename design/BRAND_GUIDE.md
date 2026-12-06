# Scaffold Services · Crossbrace

The owner selected Crossbrace on 5 December 2026 for the English and Canadian French previews. Use the same outlined name, **Scaffold Services**, in both languages. The customer-facing header and footer link the logo to the home page in the visitor’s language.

## Artwork

| Use | File |
| --- | --- |
| Light backgrounds | [Primary editable SVG](../public/assets/brand/crossbrace.svg) |
| Dark backgrounds, including the shared header and footer | [Reverse SVG](../public/assets/brand/crossbrace-reverse.svg) |
| Single-ink reproduction | [Monochrome SVG](../public/assets/brand/crossbrace-mono.svg) |
| Small square placements where the name already appears nearby | [Compact emblem](../public/assets/brand/crossbrace-compact.svg) |
| Browser tab | [Favicon](../public/assets/brand/favicon.svg) |
| Raster applications on light backgrounds | [Transparent PNG, 894 × 267](../public/assets/brand/crossbrace.png) |
| Shared English and French link previews | [Social image, 1200 × 630](../public/assets/brand/social.png) |

The primary SVG contains both outlined words and the original diagonal brace silhouette. The uprights and diagonal share one continuous outline to avoid fine seams when reduced. The lettering is adapted from Barlow Condensed Semibold. The vector paths preserve the approved forms on devices without that font.

## Alignment and spacing

Use the entire lockup at its intrinsic 298 × 89 ratio. Its emblem and two-line word block both run from y = 2 to y = 86.66. The gap between the painted emblem and the first letter is 17.20 units, about one-fifth of the emblem height. Keep one such gap clear around the visible mark. At the 136 CSS px minimum, allow 8 px of clear space on each side. Use the compact emblem for smaller square applications.

At a rendered width of 136 px, the light and reverse versions both have 39 px of visible height for the brace and lettering, with 8 px between them. At 298 px, both parts have 85 px of visible height, with a 17 px gap. Measurements use half-opacity as the painted-edge threshold. Resize the complete SVG uniformly so these relationships hold in both languages.

## Colour and type

| Role | Value | Application |
| --- | --- | --- |
| Ink | `#0B0B0B` | Primary lettering, dark text and dark surfaces |
| Ground | `#EFEFEC` | Light page ground and reverse lettering |
| Construction orange | `#FF5A1F` | Crossbrace emblem and accent |

Set display headings in **Zalando Sans Expanded Black (900)** and body copy, navigation and forms in **Inter**. The self-hosted display webfont contains the publisher’s full French character repertoire. Its outlines, metrics, font names and licence metadata are preserved from the static Expanded Black release. [Publisher’s source](https://github.com/zalando/sans/blob/4e44d0864c4e37ab67fa549cd188aec8776dc948/fonts/ttf/ZalandoSans-ExpandedBlack.ttf) · [Webfont](../public/assets/fonts/zalando-sans-expanded-900.woff2) · [SIL Open Font License](../public/assets/fonts/Zalando-Sans-Expanded-OFL.txt)

Use the reverse lockup in the compact dark header on every public-facing English and French route. Its three primary links are Services, Projects and Service area, localized as Services, Projets and Territoire desservi. On a homepage, Services jumps to the service selector. Elsewhere it opens the Services overview in the current language. Keep the language switch visible and the mobile quote action pinned, including when the menu is open. The dark footer also uses the reverse lockup.

The Service selector gives exterior and interior access equal prominence on each homepage, with a distinct scene and a direct link to each service. Below the selector, use the original corner-building render in English and the architectural model in French. [Media record](../docs/MEDIA.md)

The 5 December public release used the Climvora-inspired three-line headline and a light masthead above its storefront image and service details.

## Updating artwork

Edit the primary SVG, then regenerate the variants by running `node design/export-crossbrace.cjs` from the project root with Node and the `sharp` package available. The static site build uses the checked-in exports. The [comparison board](index.html) and [five-concept sheet](concept-sheet.png) retain the historical studies.
