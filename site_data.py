"""Scaffold Services' bilingual catalogue and approved preview settings."""
BRAND = "Scaffold Services"
DOMAIN = "https://scaffoldservices.ca"
# The brief supplies a default phone and proposes an email. Neither is verified for
# this service. Only populate public channels after testing them with the operator.
VERIFIED_CONTACTS = {}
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
    "about": ("/about/", "/fr/a-propos/"),
    "quote": ("/quote/", "/fr/soumission/"),
    "privacy": ("/privacy/", "/fr/confidentialite/"),
    "404": ("/404/", "/fr/404/")
}
PAGES = {
    "home": (("Commercial scaffold rental with installation", "Location d’échafaudages commerciaux avec montage"),
             ("Scaffold rental, delivery, installation and removal for storefront repairs and interior maintenance. Send site details and photos for a written quote.", "Location, livraison, montage et démontage d’échafaudages pour devantures et travaux intérieurs. Transmettez les détails et les photos de votre chantier.")),
    "services": (("Scaffolding services", "Services d’échafaudage"),
                 ("Compare exterior and interior scaffold access by work area, delivery route and what needs to stay open.", "Comparez les services pour l’extérieur et l’intérieur selon le lieu des travaux, le trajet de livraison et les accès à maintenir.")),
    "exterior": (("Storefront & façade scaffolding", "Échafaudages pour devantures et façades"),
                 ("Plan scaffold access for storefront glazing, low-rise masonry repairs and exterior finishes around entrances and opening hours.", "Planifiez l’accès aux vitrines, à la maçonnerie et aux finis extérieurs d’un bâtiment de faible hauteur selon les entrées et les heures d’ouverture.")),
    "interior": (("Interior access scaffolding", "Échafaudages intérieurs"),
                 ("Plan interior scaffold access for maintenance above lobbies, atriums and stairwells, from the unloading route to the work area.", "Planifiez l’accès en hauteur dans un hall, un atrium ou une cage d’escalier, du point de déchargement à la zone de travail.")),
    "buyers": (("Contractors & property managers", "Entrepreneurs et gestionnaires immobiliers"),
               ("Estimating and coordination checklists for commercial trades and property managers planning scaffold access.", "Préparez les renseignements nécessaires à l’estimation et à la coordination de travaux en hauteur dans un immeuble commercial.")),
    "area": (("Check service availability", "Vérifier la disponibilité du service"),
             ("Send your Canadian city or postal code to check whether delivery and a scaffold crew are available for your site.", "Indiquez votre ville ou votre code postal au Canada pour vérifier les possibilités de livraison et de montage à votre chantier.")),
    "about": (("About Scaffold Services", "À propos de Scaffold Services"),
              ("See how Scaffold Services reviews the scope, coordinates the rental and agrees a delivery and removal schedule with you.", "Découvrez comment nous étudions les besoins, coordonnons la location et convenons avec vous des dates de livraison et de démontage.")),
    "quote": (("Request a scaffold quote", "Demander une soumission"),
              ("Describe your site, access needs and preferred timing. Add photos if available to request a scaffold estimate.", "Décrivez le chantier, les accès nécessaires et les dates souhaitées. Vous pouvez joindre des photos à votre demande de soumission.")),
    "privacy": (("Privacy and project photos", "Confidentialité et photos de chantier"),
                ("How the local preview handles sample contact details, scaffold enquiries and attachments.", "Comment l’aperçu local traite les coordonnées fictives, les demandes de soumission et les photos jointes.")),
    "404": (("Page not found", "Page introuvable"), ("Find scaffold services or start a quote.", "Consultez nos services d’échafaudage ou demandez une soumission."))
}
MEDIA = {
    "storefront": (("Steel scaffold along a two-storey brick storefront, with the ground-floor entrance in view.", "Échafaudage en acier devant un commerce en brique de deux étages, avec vue sur l’entrée."), ("Storefront access", "Accès à une devanture")),
    "facade": (("Scaffold platforms run along the stone façade of a low-rise commercial building.", "Plateformes d’échafaudage le long de la façade en pierre d’un petit immeuble commercial."), ("Low-rise façade access", "Accès à une façade de faible hauteur")),
    "interior": (("An access scaffold stands on the lobby floor beside an interior staircase.", "Échafaudage dans un hall, à côté d’un escalier intérieur."), ("Interior access", "Accès intérieur"))
}
FAQ = [
    (("Does the quote include setup and removal?", "La soumission comprend-elle le montage et le démontage?"), ("The written quote sets out delivery, erection, rental, dismantling and pickup. Review the scope and timing with us before scheduling.", "La soumission précise la livraison, le montage, la location, le démontage et la reprise du matériel. Nous convenons avec vous de la portée des travaux et du calendrier.")),
    (("Can you work around opening hours?", "Peut-on tenir compte des heures d’ouverture?"), ("Tell us which doors, paths or loading areas need to stay open and when. We check workable time windows against site access and crew availability.", "Précisez les entrées, passages ou quais qui doivent rester accessibles, et à quelles heures. Nous vérifions les plages possibles selon le chantier et la disponibilité de l’équipe.")),
    (("Which photos are useful?", "Quelles photos sont utiles?"), ("A wide view of the work area, the route from unloading and an entrance that needs to stay open help us assess access. Skip the photos if you do not have them yet.", "Une vue d’ensemble, le trajet depuis le point de déchargement et une photo des entrées à garder ouvertes nous aident à évaluer l’accès. Vous pouvez faire votre demande sans photo.")),
    (("What if the rental runs longer?", "Que faire si la location doit être prolongée?"), ("Contact us before the agreed dismantling date. We review the extra rental time, any change in cost and the revised pickup window with you.", "Communiquez avec nous avant la date de démontage convenue. Nous examinons avec vous la durée supplémentaire, les frais éventuels et la nouvelle date de reprise.")),
    (("Do I need the exact work height?", "Dois-je connaître la hauteur exacte?"), ("An estimate in feet or metres is enough to start. If the height is unknown, describe what the trade needs to reach.", "Une estimation en pieds ou en mètres suffit pour commencer. Si vous ignorez la hauteur, décrivez ce que l’entrepreneur doit atteindre."))
]
PROCESS = [
    (("Send the site details", "Décrivez le chantier"), ("Tell us where the work is, what your trade needs to reach and when the space is in use. Add photos if you have them.", "Indiquez le lieu, les éléments à atteindre et les périodes d’occupation. Joignez des photos si vous en avez.")),
    (("Review the written quote", "Examinez la soumission"), ("We review access and availability, then set out the rental period, transport, setup and removal for your approval.", "Nous vérifions l’accès et les disponibilités, puis nous détaillons la durée de location, le transport, le montage et le démontage.")),
    (("Coordinate the work", "Convenez du calendrier"), ("Once the scope is agreed, we schedule delivery and erection. When your trade is finished, we arrange dismantling and pickup.", "Une fois les modalités acceptées, nous planifions la livraison et le montage. Après vos travaux, nous organisons le démontage et la reprise."))
]
