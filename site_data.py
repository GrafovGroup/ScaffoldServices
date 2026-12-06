"""Scaffold Services' bilingual catalogue and quote intake settings."""
from city_content import CITY_PAGES
from offerings import OFFERINGS

BRAND = "Scaffold Services"
DOMAIN = "https://scaffoldservices.ca"
PARENT_COMPANY = "High Intent Inc."
DIVISION_DISCLOSURE = f"ScaffoldingServices.ca - division of {PARENT_COMPANY}"
PHONE_DISPLAY = "(833) 696 - 9996"
PHONE_E164 = "+18336969996"
MAILING_ADDRESS = {
    "streetAddress": "200 Green Lane East, Unit 5, PMB # 222",
    "addressLocality": "East Gwillimbury",
    "addressRegion": "ON",
    "postalCode": "L9N 0V2",
    "addressCountry": "CA",
}
QUOTE_EMAIL = "info@scaffoldservices.ca"
FORMSPREE_ENDPOINT = "https://formspree.io/f/xoewqdng"
CONFIRMED_AREAS = ()
SERVICES = ("exterior", "interior")
LANGUAGES = {"en": "en-CA", "fr": "fr-CA"}
ROUTES = {
    "home": ("/", "/fr/"),
    "services": ("/services/", "/fr/services/"),
    "exterior": ("/services/storefront-facade-scaffolding/", "/fr/services/echafaudage-devantures-facades/"),
    "interior": ("/services/interior-access-scaffolding/", "/fr/services/echafaudage-interieur/"),
    "buyers": ("/contractors-property-managers/", "/fr/entrepreneurs-gestionnaires/"),
    "area": ("/service-area/", "/fr/territoire-desservi/"),
    "ontario": ("/service-area/ontario/", "/fr/territoire-desservi/ontario/"),
    "catalogue": ("/services/access-packages/", "/fr/services/forfaits-acces/"),
    "checklist": ("/site-visit-checklist/", "/fr/liste-de-visite-de-chantier/"),
    "worksheet": ("/quote-comparison-worksheet/", "/fr/grille-comparative-des-soumissions/"),
    "safety": ("/scaffold-safety-ontario-canada/", "/fr/securite-echafaudages-ontario-canada/"),
    "examples": ("/project-examples/", "/fr/exemples-de-projets/"),
    "about": ("/about/", "/fr/a-propos/"),
    "quote": ("/quote/", "/fr/soumission/"),
    "privacy": ("/privacy/", "/fr/confidentialite/"),
    "404": ("/404/", "/fr/404/")
}
PAGES = {
    "home": (("Commercial scaffold rental enquiries in Ontario and Canada", "Location d’échafaudages en Ontario et au Canada"),
             ("Planning scaffold access for a storefront or commercial interior? Explore Ontario project planning, compare installed rental packages and check availability by city across Canada.", "Préparez un projet d’échafaudage pour une devanture ou un intérieur commercial. Consultez le guide ontarien, comparez les options de location avec montage et vérifiez la disponibilité par ville au Canada.")),
    "services": (("Scaffolding services", "Services d’échafaudage"),
                 ("Compare exterior and interior scaffold access by work area, delivery route and what needs to stay open.", "Comparez les services pour l’extérieur et l’intérieur selon le lieu des travaux, le trajet de livraison et les accès à maintenir.")),
    "exterior": (("Storefront & façade scaffolding", "Échafaudages pour devantures et façades"),
                 ("Plan scaffold access for storefront glazing, low-rise masonry repairs and exterior finishes around entrances and opening hours.", "Planifiez l’accès aux vitrines, à la maçonnerie et aux finis extérieurs d’un bâtiment de faible hauteur selon les entrées et les heures d’ouverture.")),
    "interior": (("Interior access scaffolding", "Échafaudages intérieurs"),
                 ("Plan interior scaffold access for maintenance above lobbies, atriums and stairwells, from the unloading route to the work area.", "Planifiez l’accès en hauteur dans un hall, un atrium ou une cage d’escalier, du point de déchargement à la zone de travail.")),
    "buyers": (("Contractors & property managers", "Entrepreneurs et gestionnaires immobiliers"),
               ("Estimating and coordination checklists for commercial trades and property managers planning scaffold access.", "Préparez les renseignements nécessaires à l’estimation et à la coordination de travaux en hauteur dans un immeuble commercial.")),
    "area": (("Scaffolding enquiries by Canadian city", "Demandes d’échafaudage par ville au Canada"),
             ("Start with Ontario or find your city by province or territory. Check scaffold rental, delivery and crew availability for a commercial project.", "Commencez par l’Ontario ou cherchez votre ville par province ou territoire. Vérifiez la disponibilité du matériel, de la livraison et de l’équipe pour un chantier commercial.")),
    "ontario": (("Scaffold rental planning in Ontario", "Planifier une location d’échafaudage en Ontario"),
                ("Prepare a commercial scaffold enquiry in Ontario, from Toronto and Ottawa to Windsor, Sudbury and Thunder Bay. Select your city and plan access around the site.", "Préparez une demande pour un échafaudage commercial en Ontario, de Toronto et Ottawa à Windsor, Sudbury et Thunder Bay. Choisissez votre ville et précisez les accès au chantier.")),
    "catalogue": (("Scaffold access packages and rental equipment", "Forfaits d’accès et matériel d’échafaudage"),
                  ("Compare installed scaffold options for glazing bays, masonry, signage, stairwells and atriums. Carry your requested work platform or access package into a quote.", "Comparez les options avec montage pour vitrines, maçonnerie, enseignes, cages d’escalier et atriums. Ajoutez la plateforme ou le forfait voulu à votre demande de soumission.")),
    "examples": (("Commercial scaffolding project examples", "Exemples de projets d’échafaudage commercial"),
                 ("Use these three fictional projects to plan scaffold access for storefront glazing, brick repointing or atrium lighting and prepare your quote request.", "Ces trois scénarios fictifs vous aident à préparer une demande de soumission pour des travaux de vitrerie, de rejointoiement ou d’éclairage en atrium.")),
    "checklist": (("Printable site visit checklist", "Liste de visite de chantier à imprimer"),
                  ("Print a scaffold site visit checklist for exterior or interior work. Record the work area, site access, timing and photos for your quote.",
                   "Imprimez la liste de visite de chantier pour noter les travaux en hauteur, les accès, les horaires et les photos utiles à votre demande de soumission.")),
    "worksheet": (("Scaffolding quote comparison worksheet", "Grille comparative des soumissions d’échafaudage"),
                  ("Print a side-by-side worksheet to compare two scaffold quotes, from delivery and rental dates to dismantling, exclusions and total cost.",
                   "Imprimez cette grille pour comparer deux soumissions d’échafaudage, de la livraison au démontage, y compris la durée de location, les exclusions et le prix total.")),
    "safety": (("Scaffold safety in Ontario and Canada", "Sécurité des échafaudages en Ontario et au Canada"),
               ("Plan a scaffold rental with Ontario construction requirements, references for other Canadian jurisdictions and a downloadable safety guide.",
                "Préparez une location d’échafaudage grâce aux exigences des chantiers ontariens, aux références pour les autres provinces et territoires et au guide à télécharger.")),
    "about": (("About Scaffold Services", "À propos de Scaffold Services"),
              ("See how Scaffold Services reviews the scope, coordinates the rental and agrees a delivery and removal schedule with you.", "Découvrez comment nous étudions les besoins, coordonnons la location et convenons avec vous des dates de livraison et de démontage.")),
    "quote": (("Request a scaffold quote", "Demander une soumission"),
              ("Describe your site, access needs and preferred timing. Add photos if available to request a scaffold estimate.", "Décrivez le chantier, les accès nécessaires et les dates souhaitées. Vous pouvez joindre des photos à votre demande de soumission.")),
    "privacy": (("Privacy and project photos", "Confidentialité et photos de chantier"),
                ("How the local preview handles sample contact details, scaffold enquiries and attachments.", "Comment l’aperçu local traite les coordonnées fictives, les demandes de soumission et les photos jointes.")),
    "404": (("Page not found", "Page introuvable"), ("Find scaffold services or start a quote.", "Consultez nos services d’échafaudage ou demandez une soumission."))
}
for package_slug, offering in OFFERINGS.items():
    en_catalogue, fr_catalogue = ROUTES["catalogue"]
    ROUTES[package_slug] = (f"{en_catalogue}{package_slug}/", f"{fr_catalogue}{offering['slug_fr']}/")
    PAGES[package_slug] = (offering["name"], offering["scope"])

for city_slug, guide in CITY_PAGES.items():
    en_parent, fr_parent = ROUTES["ontario"]
    ROUTES[city_slug] = (f"{en_parent}{city_slug}/", f"{fr_parent}{guide.get('slug_fr', city_slug)}/")
    PAGES[city_slug] = (guide["title"], guide["description"])

RELEASE_PAGES = {
    **PAGES,
    "quote": (("Request a commercial scaffold quote", "Demander une soumission pour un échafaudage commercial"),
              ("Send Scaffold Services your city, project details and contact information for a commercial scaffold rental quote.",
               "Indiquez à Scaffold Services où se trouve votre chantier, décrivez les travaux et laissez vos coordonnées pour obtenir une soumission de location d’échafaudage commercial.")),
    "privacy": (("Privacy for quote requests", "Confidentialité des demandes de soumission"),
                ("Learn how Scaffold Services and Formspree handle the contact and project details you submit when requesting a quote.",
                 "Découvrez comment Scaffold Services et Formspree traitent les coordonnées et les renseignements sur votre projet lorsque vous demandez une soumission.")),
}

MEDIA = {
    "glazing-bay": ("A single scaffold bay in front of a high storefront window, beside a separate glass entrance.", "Une travée d’échafaudage devant une vitrine en hauteur, à côté d’une entrée vitrée distincte."),
    "masonry-access": ("A scaffold platform follows a brick wall with arched windows and a section of fresh mortar.", "Une plateforme d’échafaudage longe un mur en brique percé de fenêtres cintrées, avec une section de joints refaits."),
    "atrium-lighting": ("A scaffold tower beneath globe pendant lights beside an open corridor in a commercial atrium.", "Une tour d’échafaudage sous des luminaires suspendus en forme de globe, près d’un corridor ouvert dans un atrium commercial."),
    "storefront": ("Steel scaffold along a two-storey brick storefront, with the ground-floor entrance in view.", "Échafaudage en acier devant un commerce en brique de deux étages, avec vue sur l’entrée."),
    "facade": ("Scaffold platforms run along the stone façade of a low-rise commercial building.", "Plateformes d’échafaudage le long de la façade en pierre d’un petit immeuble commercial."),
    "interior": ("An access scaffold stands on the lobby floor beside an interior staircase.", "Échafaudage dans un hall, à côté d’un escalier intérieur."),
}
FAQ = [
    (("Does the quote include setup and removal?", "La soumission comprend-elle le montage et le démontage?"), ("The written quote sets out delivery, erection, rental, dismantling and pickup. Review the scope and timing with us before scheduling.", "La soumission précise la livraison, le montage, la location, le démontage et la reprise du matériel. Nous convenons avec vous de la portée des travaux et du calendrier.")),
    (("Can you work around opening hours?", "Peut-on tenir compte des heures d’ouverture?"), ("Tell us which doors, paths or loading areas need to stay open and when. We check workable time windows against site access and crew availability.", "Précisez les entrées, passages ou quais qui doivent rester accessibles, et à quelles heures. Nous vérifions les plages possibles selon le chantier et la disponibilité de l’équipe.")),
    (("Which photos are useful?", "Quelles photos sont utiles?"), ("A wide view of the work area, the route from unloading and an entrance that needs to stay open help us assess access. Skip the photos if you do not have them yet.", "Une vue d’ensemble, le trajet depuis le point de déchargement et une photo des entrées à garder ouvertes nous aident à évaluer l’accès. Vous pouvez faire votre demande sans photo.")),
    (("What if the rental runs longer?", "Que faire si la location doit être prolongée?"), ("Contact us before the agreed dismantling date. We review the extra rental time, any change in cost and the revised pickup window with you.", "Communiquez avec nous avant la date de démontage convenue. Nous examinons avec vous la durée supplémentaire, les frais éventuels et la nouvelle date de reprise.")),
    (("Do I need the exact work height?", "Dois-je connaître la hauteur exacte?"), ("An estimate in feet or metres is enough to start. If the height is unknown, describe what the trade needs to reach.", "Une estimation en pieds ou en mètres suffit pour commencer. Si vous ignorez la hauteur, décrivez ce que l’entrepreneur doit atteindre."))
]
PROCESS = [
    (("Send the site details", "Décrivez le chantier"), ("Tell us where the work is, what your trade needs to reach and when the space is in use.", "Indiquez le lieu, les éléments à atteindre et les périodes d’occupation.")),
    (("Review the written quote", "Examinez la soumission"), ("We review access and availability, then set out the rental period, transport, setup and removal for your approval.", "Nous vérifions l’accès et les disponibilités, puis nous détaillons la durée de location, le transport, le montage et le démontage.")),
    (("Coordinate the work", "Convenez du calendrier"), ("Once the scope is agreed, we schedule delivery and erection. When your trade is finished, we arrange dismantling and pickup.", "Une fois les modalités acceptées, nous planifions la livraison et le montage. Après vos travaux, nous organisons le démontage et la reprise."))
]
