# Editorial media

## Catalogue and city-guide redesign, 5 December 2026

The redesign uses 148 generated editorial scenes, one for each of 74 English and 74 French placements. Each language has its own scenes for the homepages, service and audience pages, market guides, project examples and access catalogue. The 44 city guides account for 88 placements and the 11 package detail pages for 22. Each homepage has an original hero render of its own.

| Homepage | Scene | Source |
| --- | --- | --- |
| English | Galvanized scaffolding wraps a three-storey brick commercial building. | [Original render](../source-media/commercial-scaffold-hero.png) |
| French | A studio model shows scaffold bays along the front and side of a brick and limestone commercial building. | [Original render](../source-media/commercial-scaffold-maquette.png) |

The [scene briefs](../source-media/scene-briefs.json) record the trade, setting and composition for each placement. The [alt text manifest](../media-manifest.json) maps each placement ID to a description of the visible subject in the page’s language. Check both records when a scene changes. The English Toronto brief, for example, follows the glazier who needs the upper part of a shop window. Its French counterpart follows the sign installer working above two entrances. Both scenarios appear in each version of the city guide.

Each URL under `/assets/scenes/` uses the placement ID and locale, as in `toronto-guide-fr.webp`. Each placement requires a 1440 × 960 WebP and a 720 × 480 derivative with the suffix `-720.webp`, for 296 editorial WebPs. A page with editorial imagery also uses its first scene in its social preview. The sitemap references the larger image. Shared identity assets use their own directory.

The [build](../build.py) checks for missing alt text, missing responsive files and reused scene IDs. The [site tests](../tests/test_site.py) compare rendered placements with the manifest, inspect WebP frame dimensions, detect duplicate image payloads and check each page’s social preview. Review scenes together to catch visually repeated compositions that file checks can miss. Inspect the scaffold geometry, work face and crop at desktop and phone sizes and check that the localized alt text describes the visible subject.

The source renders and briefs depict hypothetical access requirements. Project text identifies them as planning examples. Claims about completed jobs require separate verified project records and permission. Keep provenance and production details in this internal record. Follow the [project master prompt’s media standard](../ScaffoldServices-Codex-Master-Prompt.md) for visible captions, accessible descriptions and required credits or disclosures.

## Original six-scene preview

ImageGen generated the following six source images for the earlier preview on 5 December 2026. The first three introduced the two core services. The other three accompanied hypothetical access requests. The private identity board also uses the original storefront image.

| Scene | Original | Earlier placement |
| --- | --- | --- |
| Storefront | [PNG](../source-media/storefront.png) | Homepage and identity studies |
| Low-rise façade | [PNG](../source-media/facade.png) | Exterior service |
| Interior | [PNG](../source-media/interior.png) | Interior service |
| Single glazing bay | [PNG](../source-media/glazing-bay.png) | Storefront glazing example |
| Masonry access along a work face | [PNG](../source-media/masonry-access.png) | Repointing example |
| Atrium pendant lighting | [PNG](../source-media/atrium-lighting.png) | Interior lighting example |

## Original preview prompts

### Storefront

A wide landscape editorial architectural photograph for a Canadian commercial scaffold rental website preview. At sidewalk height, straight-on with a little perspective down the street, a handsome two-storey 1920s Canadian buff and reddish brick commercial shopfront, broad dark framed plate-glass windows, simple black cornice, with galvanized steel modular scaffolding for facade maintenance along two bays. Consistent straight vertical standards, horizontal ledgers, diagonal X braces, one continuous planked work deck with guardrails and toe boards. Bases on level pavement. Scaffold wraps the facade and is the prominent visual subject in center and right with the glass door visible. Cool soft overcast daylight, exceptionally crisp material textures and steel against old masonry, natural restrained colours, documentary architectural photography, premium trade-journal editorial composition, 3:2 landscape. No workers, no logos, no readable signage, no graphics or lettering or borders.

### Façade

Editorial architectural photo, landscape frame. A different commercial scaffold job from a storefront: compact two-storey limestone and red-brick low-rise commercial facade viewed from just below, glancing up at the side elevation in late afternoon. Three bays of simple galvanized frame and brace scaffolding and a single continuous deck with toe boards and double guardrails. Framed around the front edge, natural shadow, straight and level connected steel, tidy site, window and masonry details visible, no people or signs or branded property, no text. Broad architectural context, neutral realistic palette, photographic, horizontal 3:2.

### Interior

An editorial architectural photograph of a simple freestanding access scaffold on a level tile floor beside a central staircase in a large Canadian commercial interior, for planning ceiling maintenance. Broad balanced horizontal 3:2 composition with complete simple galvanized silver frame scaffold clearly visible, matching uprights, straight diagonal bracing, coherent rectangular frame, high fully planked platform with toe boards and perimeter guard rails. Timber and glass-sided stair, white ceiling beams, large industrial-style daylight windows, warm stone walls. Empty scene, professional site documentation, natural colours and crisp materials, realistic available light, no workers, no signage, no text, no logos.

### Single glazing bay

An original architectural editorial photograph, 3:2 landscape. Ontario, a contemporary single-storey retail unit with a double-height transom and a broad glazed storefront, pale ribbed silver cladding, black mullions, a glass entrance to one side. One single bay of a compact, complete galvanized access scaffold sits directly in front of a high window for glazing work. From the sidewalk a little off-axis, full scaffold is legible in the central two thirds. Show straight aligned uprights, level work deck plus toe boards, continuous top and mid guardrails around the platform, visible bracing, broad level paved base, entrance apart from the work zone. Clean unoccupied work area. Late spring, muted afternoon daylight and subtle maple tree reflections. Restrained modern commercial architecture photography, neutral colours, true perspectives and believable materials. No brick facade, no people, no branding, no signs, no lettering, no graphics. A fictional project planning illustration.

### Masonry access

Original photo-real architectural trade-journal photo, wide horizontal 3:2 composition. A long side wall of a two-storey early 20th-century red and brown Ontario brick commercial building, simple recessed window arches, silvery galvanized scaffold standing along the side elevation in three repeated horizontal bays. One unbroken, level, fully decked mid-height work platform with full guardrails/steel midrails and toe boards and physically coherent bracing, resting on level ground. Mortar and brick texture in focus. One small rectangular patch of freshly repointed pale mortar lends the photo a subtle narrative. Look along the work face from a low oblique angle rather than a frontal storefront. Quiet overcast sky, muted cool steel, richly varied brick. Unoccupied isolated job site. Frame an identifiable length of deck, two windows and the wall, compact perspective and thoughtful editorial composition. No commercial signs, people, logos, typography, tools dangling or unfinished platform. A fictional work example.

### Atrium lighting

An original photorealistic commercial interiors editorial image in a wide 3:2 landscape frame. A contemporary Canadian office atrium, double-height but intimate, pale travertine floor, warm oak slat ceiling, a cluster of matte opal globe pendant lights and a clerestory. At the center, seen whole with breathing room, a single squared modular indoor scaffold tower on the level floor stands beside the hanging light fixtures at a sensible height for lighting maintenance. Show one complete level top platform with toe boards and perimeter guard rails plus midrails on four corners and an internal access ladder, visible side cross braces, four supported feet and stable realistic geometry. An open corridor to the side, soft daylight from tall side glazing, broad dark wall and precise material textures, quiet architecture magazine photography that makes the high light fixtures and the access platform equally legible. No stairs, no people, no signage, no branding, no text, no overlays. A fictional project planning example.
