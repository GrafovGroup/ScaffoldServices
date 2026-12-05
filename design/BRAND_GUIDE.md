# Scaffold Services · Crossbrace

The owner selected Crossbrace on 5 December 2026 for the English and Canadian French previews. Use the same outlined name, **Scaffold Services**, in both languages. The customer-facing header and footer link the logo to the home page in the visitor’s language.

## Artwork

| Use | File |
| --- | --- |
| Light backgrounds | [Primary editable SVG](../public/assets/brand/crossbrace.svg) |
| Charcoal header and dark backgrounds | [Reverse SVG](../public/assets/brand/crossbrace-reverse.svg) |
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
| Ink | `#202729` | Charcoal navigation, dark text, monochrome artwork |
| Ground | `#F6F4EE` | Warm page background and reverse lettering |
| Construction orange | `#F56D39` | Primary action with ink text |
| Deep orange | `#C14418` | Emblem on light backgrounds |
| Light orange | `#FF8454` | Reverse emblem on charcoal |

Use Barlow Condensed Semibold for display headings and DM Sans for body copy, navigation, forms and buttons. Their SIL Open Font Licenses are included with the [font files](../public/assets/fonts/). Keep controls distinct from the wordmark. A high-contrast quote action and minimal menu lines support the site navigation.

The homepage pairs a charcoal header with a split hero and a storefront illustration. At phone widths, retain a visible quote action and preserve the entrance in the image crop. The exterior and interior service pages use their own labelled illustrations. [Media record](../docs/MEDIA.md)

## Updating artwork

Edit the primary SVG, then regenerate the variants by running `node design/export-crossbrace.cjs` from the project root with Node and the `sharp` package available. The static site build uses the checked-in exports. The [comparison board](index.html) and [five-concept sheet](concept-sheet.png) retain the historical studies.
