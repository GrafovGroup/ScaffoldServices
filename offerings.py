"""Bilingual project scopes and quote-only scaffold configurations."""
from html import escape
from urllib.parse import urlencode

from city_content import CITY_PAGES


# Stable keys are used in quote links, the form and the private receiver.
OFFERINGS = {
    "glazing-bay": {
        "service": "exterior",
        "name": ("Storefront glazing access", "Accès aux vitrines"),
        "scope": (
            "Request scaffold access to a single storefront bay so your glazier can reach the upper glass or transom.",
            "Demandez un échafaudage devant une section de vitrine pour que le vitrier puisse atteindre le vitrage supérieur ou l’imposte.",
        ),
        "details": (
            "Mark the pane on a photo and tell us when customers use the door below.",
            "Indiquez la vitre sur une photo et précisez à quelles heures la clientèle utilise la porte située en dessous.",
        ),
    },
    "masonry-repointing": {
        "service": "exterior",
        "name": ("Masonry repointing access", "Accès pour le rejointoiement"),
        "scope": (
            "Scope a run of scaffold along the brickwork your masonry contractor intends to repoint.",
            "Délimitez la longueur d’échafaudage nécessaire pour que le maçon puisse refaire les joints de la façade.",
        ),
        "details": (
            "Show where the repair starts and ends. Identify delivery doors or neighbouring entrances along that stretch.",
            "Montrez les deux extrémités de la zone à réparer ainsi que les portes de livraison et les entrées voisines le long du mur.",
        ),
    },
    "sign-band": {
        "service": "exterior",
        "name": ("Fascia and sign-band access", "Accès au fascia et au bandeau d’enseigne"),
        "scope": (
            "Request a platform for a sign contractor or painter working on the band above a shopfront.",
            "Demandez une plateforme pour l’enseigniste ou le peintre qui doit atteindre le bandeau au-dessus d’une devanture.",
        ),
        "details": (
            "Share the band length, any projecting awning and the agreed hours for work near the shop entrance.",
            "Précisez la longueur du bandeau, la présence d’un auvent en saillie et les heures de travail convenues près de l’entrée.",
        ),
    },
    "stairwell-painting": {
        "service": "interior",
        "name": ("Stairwell painting access", "Accès pour peindre une cage d’escalier"),
        "scope": (
            "Plan access for a painter reaching high stairwell walls and the ceiling above a landing.",
            "Planifiez l’accès aux murs en hauteur et au plafond au-dessus d’un palier pour votre équipe de peinture.",
        ),
        "details": (
            "Photograph the staircase and landings from both ends. Tell us when occupants need to use the stairs.",
            "Photographiez l’escalier et les paliers depuis les deux extrémités. Précisez quand les occupants ont besoin de cet escalier.",
        ),
    },
    "atrium-lighting": {
        "service": "interior",
        "name": ("Atrium lighting access", "Accès aux luminaires d’un atrium"),
        "scope": (
            "Request access for your electrician to reach a fixture or a group of lights above an atrium floor.",
            "Demandez un accès en hauteur pour que l’électricien puisse atteindre un luminaire ou un groupe de luminaires au-dessus d’un atrium.",
        ),
        "details": (
            "Identify the fixtures on a photo, their spacing and the route from the unloading point to the atrium.",
            "Indiquez les luminaires sur une photo, précisez leur espacement et décrivez le trajet entre le point de déchargement et l’atrium.",
        ),
    },
    "lobby-ceiling": {
        "service": "interior",
        "name": ("Lobby ceiling maintenance access", "Accès pour l’entretien du plafond d’un hall"),
        "scope": (
            "Scope a platform below an access panel, diffuser or ceiling finish for a building maintenance crew.",
            "Précisez les besoins de l’équipe d’entretien pour une plateforme sous une trappe d’accès, un diffuseur ou un fini de plafond.",
        ),
        "details": (
            "Show the item to reach, reception desk locations and the periods when the lobby floor can be set aside.",
            "Montrez l’élément à atteindre et l’emplacement du comptoir d’accueil. Indiquez quand une partie du hall peut être réservée aux travaux.",
        ),
    },
    "facade-platforms": {
        "service": "exterior",
        "equipment": True,
        "name": ("Linked façade platforms", "Plateformes d’échafaudage en façade"),
        "scope": (
            "Request a connected run of decked scaffold bays for a trade working along several windows or masonry sections.",
            "Demandez une série de travées d’échafaudage avec planchers pour travailler le long de plusieurs fenêtres ou sections de maçonnerie.",
        ),
        "details": (
            "Give the approximate frontage and point out corners, level changes and gaps between work areas. The quote identifies the proposed layout and rental period.",
            "Indiquez la longueur approximative, les angles, les différences de niveau et les interruptions entre les zones de travail. La soumission précise la configuration proposée et la durée de location.",
        ),
    },
    "interior-tower": {
        "service": "interior",
        "equipment": True,
        "name": ("Stationary interior scaffold tower", "Tour d’échafaudage intérieure fixe"),
        "scope": (
            "Request an installed tower and work platform for a concentrated overhead task, such as one ceiling fixture.",
            "Demandez une tour avec plateforme, montée sur place, pour un travail en hauteur à un endroit précis, par exemple sous un luminaire.",
        ),
        "details": (
            "Send the work height if known, available floor space and narrowest doorway on the delivery route. We review the setup and removal windows with you.",
            "Indiquez la hauteur si vous la connaissez, l’espace au sol disponible et la largeur de la porte la plus étroite sur le trajet de livraison. Nous vérifions avec vous les plages de montage et de démontage.",
        ),
    },
}


EXAMPLES = {
    "glazing-bay": {
        "city": "toronto",
        "asset": "glazing-bay",
        "name": ("Two days of glazing above a Toronto shop", "Deux jours de vitrerie au-dessus d’un commerce à Toronto"),
        "brief": (
            "A glazier needs to replace two upper panes. The tenant wants to keep the adjacent customer entrance open, and the glass delivery has its own time slot.",
            "Un vitrier doit remplacer deux vitres en hauteur. Le locataire souhaite garder l’entrée voisine ouverte et la livraison du verre est prévue à une heure précise.",
        ),
        "request": (
            "Send a front-on photo with the two panes marked, the proposed two-day rental and the time the glass arrives. Identify which doorway the tenant needs.",
            "Joignez une photo de face en indiquant les deux vitres, les deux jours de location souhaités et l’heure de livraison du verre. Précisez quelle porte doit rester accessible.",
        ),
        "review": (
            "The quote can set out the bay position, the proposed erection and pickup windows, and any change to the rental if glazing takes a third day.",
            "La soumission peut préciser l’emplacement de la travée, les plages de montage et de reprise ainsi que les modalités de prolongation si les travaux prennent une troisième journée.",
        ),
    },
    "masonry-repointing": {
        "city": "hamilton",
        "asset": "masonry-access",
        "name": ("Brick repairs beside a Hamilton loading bay", "Réparation de briques près d’un quai de livraison à Hamilton"),
        "brief": (
            "A mason plans to repoint two stretches of wall on a low-rise commercial building. The longer stretch borders a lane the tenant uses for deliveries.",
            "Un maçon prévoit refaire les joints de deux sections du mur d’un petit immeuble commercial. La plus longue section longe une voie utilisée par le locataire pour ses livraisons.",
        ),
        "request": (
            "Mark both stretches on a wide photo, estimate their lengths and list the regular delivery times. Show where scaffold components could be unloaded.",
            "Indiquez les deux sections sur une photo d’ensemble, estimez leur longueur et précisez l’horaire habituel des livraisons. Montrez où le matériel pourrait être déchargé.",
        ),
        "review": (
            "Ask for the scaffold layout and dates for each stretch so the mason and tenant can review the delivery lane and any extra visits before agreeing on the work.",
            "Demandez la configuration et les dates prévues pour chaque section. Le maçon et le locataire pourront ainsi examiner l’accès au quai et les visites supplémentaires avant de convenir des travaux.",
        ),
    },
    "atrium-lighting": {
        "city": "ottawa",
        "asset": "atrium-lighting",
        "name": ("An evening lighting change in an Ottawa atrium", "Remplacement de luminaires en soirée dans un atrium à Ottawa"),
        "brief": (
            "An electrician needs access to a group of lights over the lobby floor. The building manager can reserve part of the atrium after reception closes.",
            "Un électricien doit atteindre plusieurs luminaires au-dessus du hall. La gestionnaire de l’immeuble peut réserver une partie de l’atrium après la fermeture de l’accueil.",
        ),
        "request": (
            "Photograph the fixtures and the material route from the service door. Note the narrowest doorway, the floor finish and the time reception reopens.",
            "Photographiez les luminaires et le trajet du matériel depuis la porte de service. Précisez la largeur de la porte la plus étroite, le revêtement de sol et l’heure de réouverture de l’accueil.",
        ),
        "review": (
            "Review the proposed work positions and whether setup, the electrician’s work and dismantling fit the evening window. Confirm arrangements for daytime access if a second visit is needed.",
            "Vérifiez les emplacements proposés et le temps prévu pour le montage, le travail de l’électricien et le démontage. Convenez des accès à maintenir le jour si une deuxième visite est nécessaire.",
        ),
    },
}


def package_quote_link(page, slug, text, city=None):
    offering = OFFERINGS[slug]
    query = urlencode({"package": slug, "service": offering["service"]})
    fragment = "#" + urlencode({"city": city}) if city else ""
    label = escape(f'{text} — {offering["name"][page.i]}', quote=True)
    return (f'<a href="{page.url("quote")}?{escape(query, quote=True)}{fragment}" '
            f'class="textlink" aria-label="{label}">{escape(text)}</a>')


def _entry(page, slug, offering):
    title = offering["name"][page.i]
    quote = package_quote_link(page, slug, page.t("Request this scope", "Demander une soumission"))
    return f"""<article class="scope-option" id="{slug}">
<h3>{title}</h3><p>{offering["scope"][page.i]}</p><p class="scope-check">{offering["details"][page.i]}</p>
{quote}</article>"""


def render_catalogue(page):
    t = page.t
    groups = (
        ("exterior", t("Exterior trade access", "Accès pour travaux extérieurs"),
         t("Choose the part of the façade your contractor needs to reach.", "Choisissez la partie de la façade que votre entrepreneur doit atteindre.")),
        ("interior", t("Interior trade access", "Accès pour travaux intérieurs"),
         t("Match the scope to the task overhead and the space available below.", "Précisez les travaux à faire en hauteur et l’espace disponible au sol.")),
        ("equipment", t("Scaffold equipment configurations", "Configurations d’échafaudage"),
         t("Request these equipment options with delivery, erection and removal. We confirm the layout, site suitability and availability in the written quote.",
           "Demandez ces configurations avec livraison, montage et démontage. Nous vérifions la configuration, sa compatibilité avec le chantier et sa disponibilité avant de les confirmer dans la soumission.")),
    )
    jump = " ".join(f'<a href="#{key}">{title}</a>' for key, title, _ in groups)
    sections = []
    for key, title, description in groups:
        cards = []
        for slug, offering in OFFERINGS.items():
            group = "equipment" if offering.get("equipment") else offering["service"]
            if key == group:
                cards.append(_entry(page, slug, offering))
        sections.append(f"""<section class="scope-group" id="{key}"><h2>{title}</h2><p>{description}</p>
<div class="scope-options">{"".join(cards)}</div></section>""")
    return f"""<div class="frame scope-catalogue">{page.intro()}
<nav class="scope-jump" aria-label="{t("Catalogue sections", "Sections du catalogue")}">{jump}</nav>
{"".join(sections)}
{page.link("examples", t("See illustrated project examples", "Voir les exemples de projets illustrés"), "textlink")}
</div>"""


def render_related(page, service):
    group = ((slug, offering) for slug, offering in OFFERINGS.items() if offering["service"] == service)
    links = "".join(
        f'<li>{page.link("catalogue", offering["name"][page.i], "textlink", "#" + slug)}</li>'
        for slug, offering in group
    )
    title = page.t("Exterior scaffold options", "Options d’échafaudage extérieur") if service == "exterior" else page.t("Interior scaffold options", "Options d’échafaudage intérieur")
    return f"""<section class="frame scope-related"><h2>{title}</h2><ul>{links}</ul></section>"""


def render_examples(page):
    t = page.t
    cards = []
    for slug, example in EXAMPLES.items():
        city_slug = example["city"]
        city = CITY_PAGES[city_slug]["city"]
        guide = page.link(city_slug, t(f"Scaffolding guide for {city}", f"Guide des échafaudages à {city}"), "textlink")
        quote = package_quote_link(page, slug, t("Request a similar setup", "Demander une configuration semblable"), city_slug)
        label = OFFERINGS[slug]["name"][page.i]
        cards.append(f"""<article class="example-story" id="{slug}">
{page.photo(example["asset"], hero=not cards)}<div class="example-text">
<h2>{example["name"][page.i]}</h2><p>{example["brief"][page.i]}</p>
<dl><dt>{t("What to send", "Renseignements à fournir")}</dt><dd>{example["request"][page.i]}</dd>
<dt>{t("What to review in the quote", "À vérifier dans la soumission")}</dt><dd>{example["review"][page.i]}</dd></dl>
<div class="example-actions">{quote}{guide}{page.link("catalogue", label, "textlink", "#" + slug)}</div></div></article>""")
    return f"""<section class="frame project-examples">{page.intro()}
<p class="example-origin">{t("These fictional project briefs use AI-generated images to illustrate the access needs.", "Ces exemples de projets fictifs sont accompagnés d’images générées par IA pour illustrer les besoins d’accès.")}</p>
{"".join(cards)}</section>"""
