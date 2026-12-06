"""Enquiry markets and Ontario planning content for the two localized area guides."""
from html import escape
from urllib.parse import urlencode

from city_content import CITY_PAGES, GUIDE_BY_MUNICIPALITY


ONTARIO_GROUPS = (
    (("Greater Toronto Area", "Région du Grand Toronto"),
     ("Toronto", "Mississauga", "Brampton", "Vaughan", "Markham", "Richmond Hill",
      "Oakville", "Burlington", "Milton", "Pickering", "Ajax", "Whitby", "Oshawa",
      "Clarington", "Newmarket")),
    (("Hamilton and Niagara", "Hamilton et Niagara"),
     ("Hamilton", "St. Catharines", "Niagara Falls", "Welland")),
    (("Waterloo Region and the Grand River", "Région de Waterloo et vallée de la rivière Grand"),
     ("Kitchener", "Cambridge", "Waterloo", "Guelph", "Brantford")),
    (("Ottawa and eastern Ontario", "Ottawa et l’Est ontarien"),
     ("Ottawa", "Kingston", "Belleville", "Quinte West", "Cornwall", "Brockville")),
    (("Barrie and the Kawarthas", "Barrie et les Kawarthas"),
     ("Barrie", "Orillia", "Peterborough", "Kawartha Lakes")),
    (("Southwestern Ontario", "Sud-Ouest de l’Ontario"),
     ("London", "Windsor", "Chatham-Kent", "Sarnia", "Woodstock", "Stratford")),
    (("Northern Ontario", "Nord de l’Ontario"),
     ("Greater Sudbury", "Thunder Bay", "Sault Ste. Marie", "North Bay", "Timmins")),
)

PROVINCES = (
    ("ON", ("Ontario", "Ontario"), tuple(city for _, cities in ONTARIO_GROUPS for city in cities)),
    ("QC", ("Quebec", "Québec"),
     ("Montréal", "Quebec City", "Laval", "Gatineau", "Longueuil", "Sherbrooke", "Lévis",
      "Saguenay", "Trois-Rivières", "Terrebonne", "Saint-Jean-sur-Richelieu", "Drummondville")),
    ("BC", ("British Columbia", "Colombie-Britannique"),
     ("Vancouver", "Surrey", "Burnaby", "Richmond", "Coquitlam", "Langley Township",
      "Delta", "Maple Ridge", "Abbotsford", "Mission", "Chilliwack", "Victoria", "Saanich",
      "Nanaimo", "Kelowna", "Kamloops", "Prince George")),
    ("AB", ("Alberta", "Alberta"),
     ("Calgary", "Edmonton", "Strathcona County", "Red Deer", "Lethbridge",
      "Medicine Hat", "Grande Prairie", "Fort McMurray")),
    ("SK", ("Saskatchewan", "Saskatchewan"), ("Saskatoon", "Regina")),
    ("MB", ("Manitoba", "Manitoba"), ("Winnipeg", "Brandon")),
    ("NB", ("New Brunswick", "Nouveau-Brunswick"), ("Moncton", "Fredericton", "Saint John")),
    ("NS", ("Nova Scotia", "Nouvelle-Écosse"), ("Halifax", "Cape Breton")),
    ("PE", ("Prince Edward Island", "Île-du-Prince-Édouard"), ("Charlottetown",)),
    ("NL", ("Newfoundland and Labrador", "Terre-Neuve-et-Labrador"), ("St. John’s",)),
    ("YT", ("Yukon", "Yukon"), ("Whitehorse",)),
    ("NT", ("Northwest Territories", "Territoires du Nord-Ouest"), ("Yellowknife",)),
    ("NU", ("Nunavut", "Nunavut"), ("Iqaluit",)),
)

FRENCH_CITIES = {
    "Quebec City": "Québec",
    "St. John’s": "Saint-Jean de Terre-Neuve", "Langley Township": "Canton de Langley",
    "Cape Breton": "Cap-Breton", "Strathcona County": "Comté de Strathcona",
    **{guide["city"]: guide["city_fr"] for guide in CITY_PAGES.values() if "city_fr" in guide},
}

# Local resources are offered for planning the customer's own enquiry. The
# commercial service area is confirmed separately by the operator per site.
MUNICIPAL_RESOURCES = (
    ("Toronto",
     ("Street occupation permits", "Permis d’occupation de la voie publique"),
     ("Show the property line and anything that might extend onto a sidewalk or public lane. Toronto’s guidance describes temporary use of the public right of way.",
      "Indiquez la limite de propriété et ce qui pourrait empiéter sur un trottoir ou une ruelle publique. Le guide de Toronto explique l’occupation temporaire de l’emprise publique."),
     CITY_PAGES["toronto"]["resource"]["url"]),
    ("Ottawa",
     ("Temporary construction encroachments", "Empiètements temporaires liés à la construction"),
     ("If the unloading space is on city property, include its location and the proposed delivery window. Ottawa lists construction deliveries and unloading among the uses it reviews.",
      "Si le déchargement se fait sur un terrain municipal, indiquez l’endroit et la plage de livraison souhaitée. Ottawa traite notamment les demandes concernant les livraisons et le déchargement de chantier."),
     CITY_PAGES["ottawa"]["resource"]["url"]),
    ("Hamilton",
     ("Temporary road use permits", "Permis d’utilisation temporaire de la voie publique"),
     ("A loading space beside a shop entrance can affect a traffic lane as well as the footpath. Mark both on a sketch. Hamilton distinguishes short-term lane or sidewalk occupancy from a full road closure.",
      "Une aire de déchargement près d’un commerce peut empiéter sur la chaussée et sur le passage piéton. Indiquez les deux sur un croquis. Hamilton distingue l’occupation temporaire d’une voie ou d’un trottoir de la fermeture complète d’une rue."),
     CITY_PAGES["hamilton"]["resource"]["url"]),
    ("London",
     ("Work approval permits", "Autorisations de travaux"),
     ("Show where equipment could be set down between delivery and installation. London’s work approval guidance covers equipment storage and occupancy in the city right of way.",
      "Indiquez où le matériel pourrait être déposé entre la livraison et le montage. Le guide de London traite de l’entreposage de matériel et de l’occupation de l’emprise municipale."),
     CITY_PAGES["london"]["resource"]["url"]),
)


def _city_links(page, code, cities):
    links = []
    for name in cities:
        label = FRENCH_CITIES.get(name, name) if page.lang == "fr" else name
        location = f"{label}, {code}"
        if code == "ON" and name in GUIDE_BY_MUNICIPALITY:
            slug = GUIDE_BY_MUNICIPALITY[name]
            url = page.url(slug)
            if "municipalities" in CITY_PAGES[slug]:
                url += "#" + urlencode({"city": name.lower()})
            target = f'href="{url}"'
            action = page.t(f"{label} scaffolding project guide", f"{label} – Guide des projets d’échafaudage")
        else:
            target = f'href="{page.url("quote")}" data-quote-city="{escape(location, quote=True)}"'
            action = page.t(f"Start a scaffold quote for {location}",
                            f"Commencer une demande de soumission pour {location}")
        links.append(f'<li><a {target} '
                     f'aria-label="{escape(action, quote=True)}">{escape(label)}</a></li>')
    return '<ul class="geo-cities">' + "".join(links) + '</ul>'


def _location_form(page):
    title = page.t("Where is the work?", "Où auront lieu les travaux?")
    intro = page.t("Enter any Canadian city or postal code. You can share the street address when we review delivery.",
                   "Indiquez une ville ou un code postal au Canada. Vous pourrez préciser l’adresse lors de l’examen de la livraison.")
    label = page.t("City or postal code", "Ville ou code postal")
    button = page.t("Continue to quote", "Poursuivre la demande")
    path = page.url("quote")
    return f'''<div class="geo-location"><h2>{title}</h2><p>{intro}</p>
<form class="area-form" action="{path}" data-quote-path="{path}">
<label for="project-location">{label}</label><input id="project-location" type="text" maxlength="140" required>
<button class="button primary" type="submit">{button}</button></form></div>'''


def render_area(page):
    t = page.t
    region_cards = []
    for code, names, cities in PROVINCES[1:]:
        region_cards.append(f'<section class="geo-region"><h3>{names[page.i]}</h3>'
                            f'{_city_links(page, code, cities)}</section>')
    ontario = page.link("ontario", t("Plan an Ontario scaffold project", "Planifier un chantier en Ontario"), "textlink")
    featured = [city for _, cities in ONTARIO_GROUPS for city in cities
                if city in GUIDE_BY_MUNICIPALITY]
    return f'''{page.planning_intro(_location_form(page))}
<section class="frame geo-section"><h2>{t("Ontario scaffold enquiries", "Demandes d’échafaudage en Ontario")}</h2>
<p>{t("Choose a city for local project examples and a scaffold quote.", "Choisissez une ville pour consulter des exemples de projets locaux et demander une soumission.")}</p>
{ontario}{_city_links(page, "ON", featured)}</section>
<section class="frame geo-section"><h2>{t("Find a project city across Canada", "Trouver une ville ailleurs au Canada")}</h2>
<p>{t("Choose a city to start a scaffold enquiry there. We review transport, crew availability and dates for each site before offering a rental.", "Choisissez une ville pour amorcer votre demande d’échafaudage. Avant de proposer une location, nous vérifions le transport, la disponibilité de l’équipe et les dates pour chaque chantier.")}</p>
<div class="geo-region-grid">{"".join(region_cards)}</div></section>'''


def render_ontario(page):
    t = page.t
    regions = []
    for labels, cities in ONTARIO_GROUPS:
        regions.append(f'<section class="geo-region"><h3>{labels[page.i]}</h3>'
                       f'{_city_links(page, "ON", cities)}</section>')
    sources = []
    for city, labels, copy, urls in MUNICIPAL_RESOURCES:
        english_only = page.lang == "fr" and urls[0] == urls[1]
        link_text = labels[page.i] + (" (en anglais)" if english_only else "")
        sources.append(f'<article class="geo-reference"><h3>{city}</h3><p>{copy[page.i]}</p>'
                       f'<a class="textlink" href="{urls[page.i]}">{link_text}</a></article>')
    exterior = page.link("exterior", t("Storefront and façade access", "Accès aux devantures et aux façades"), "textlink")
    interior = page.link("interior", t("Interior scaffold access", "Accès intérieur par échafaudage"), "textlink")
    return f'''<div class="frame geo-intro">{page.intro()}{_location_form(page)}</div>
<section class="frame geo-section"><h2>{t("Plan the path from truck to work area", "Préparer le trajet du camion à la zone des travaux")}</h2>
<div class="geo-region-grid">
<article class="geo-region geo-illustrated">{page.photo("glazing-bay")}<h3>{t("A shop on a busy sidewalk", "Un commerce en bordure d’un trottoir achalandé")}</h3><p>{t("Send a wide view showing the upper windows, the edge of the property and each shop entrance. Note when deliveries arrive and which doorway customers will use during the work.", "Envoyez une vue d’ensemble des fenêtres en hauteur, de la limite du terrain et des entrées du commerce. Précisez les heures de livraison et la porte que la clientèle utilisera pendant les travaux.")}</p>{exterior}</article>
<article class="geo-region geo-illustrated">{page.photo("atrium-lighting")}<h3>{t("A shared loading dock and lobby", "Un quai de chargement et un hall partagés")}</h3><p>{t("For ceiling or lighting work, trace the route from the loading dock to the lobby. Note any freight elevator reservation, door clearance or floor finish the building manager wants protected.", "Pour travailler au plafond ou sur des luminaires, décrivez le trajet du quai jusqu’au hall. Précisez les réservations de monte-charge, la largeur libre des portes et les revêtements à protéger selon le gestionnaire.")}</p>{interior}</article>
</div>{page.link("examples",t("Explore the Toronto, Hamilton and Ottawa project examples","Consulter les exemples de projets à Toronto, Hamilton et Ottawa"),"textlink")}</section>
<section class="frame geo-section"><h2>{t("Choose your Ontario city", "Choisissez votre ville en Ontario")}</h2>
<p>{t("Open your city guide for local project examples. When you request a quote from the guide, the form includes your city. We check crew and delivery availability for your site and dates.", "Consultez le guide de votre ville pour découvrir des exemples de projets locaux. Si vous demandez une soumission à partir du guide, le formulaire indique déjà votre ville. Nous vérifions les disponibilités de l’équipe et du transport pour votre chantier aux dates souhaitées.")}</p>
<div class="geo-region-grid">{"".join(regions)}</div></section>
<section class="frame geo-section"><h2>{t("If the work reaches the street", "Si les travaux empiètent sur la voie publique")}</h2>
<p>{t("Share the municipality, the space involved and any existing permit reference. These city resources can help the building owner or contractor check the local process.", "Indiquez la municipalité, l’espace concerné et le numéro du permis si vous en avez un. Ces ressources municipales aident le propriétaire ou l’entrepreneur à vérifier la démarche locale.")}</p>
<div class="geo-region-grid">{"".join(sources)}</div>
<p>{page.link("safety", t("Review Ontario scaffold safety requirements", "Consulter les exigences de sécurité des échafaudages en Ontario"), "textlink")}</p>
{page.link("area", t("Find a project city elsewhere in Canada", "Trouver une ville ailleurs au Canada"), "textlink")}</section>'''
