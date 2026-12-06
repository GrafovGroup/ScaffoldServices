"""Bilingual scaffold planning guides for Halton municipalities."""

OAKVILLE_PERMITS = "https://www.oakville.ca/transportation-roads/road-corridor-permits/"
MILTON_PERMITS = "https://www.milton.ca/parking-transportation/road-and-driveway-permits/"
BURLINGTON_PERMITS = (
    "https://www.burlington.ca/applications-licences-and-permits/"
    "road-and-transportation-permits/"
)

HALTON_GUIDES = {
    "oakville": {
        "city": "Oakville",
        "title": ("Commercial Scaffold Rental & Installation in Oakville",
                  "Location d’échafaudages commerciaux avec montage à Oakville"),
        "compact_french_heading": True,
        "description": (
            "Plan scaffold access for upper windows in Kerr Village or ceiling repairs in Bronte Village. See two Oakville examples and request a quote.",
            "Planifiez l’accès aux fenêtres en hauteur à Kerr Village ou à un plafond à Bronte Village. Consultez deux exemples à Oakville et demandez une soumission.",
        ),
        "intro": (
            "A shop corner or restaurant vestibule can leave little floor space directly below the work. For an Oakville quote, show the full work area and the space your tenant can set aside for the scaffold.",
            "À l’angle d’un commerce ou dans le vestibule d’un restaurant, l’espace peut être restreint au pied de l’échafaudage. Pour une soumission à Oakville, montrez toute la zone de travail et l’espace que le locataire peut libérer.",
        ),
        "asset": "facade",
        "examples": (
            {
                "title": ("Upper window frames on a Kerr Village corner", "Cadres de fenêtres à l’étage d’un commerce de Kerr Village"),
                "body": (
                    "A painter needs to refinish three window frames facing the street and a fourth around the corner. The side wall faces a narrow passage. Photos of both walls and the width of the passage help establish whether to price the fourth window as a separate phase.",
                    "Un peintre doit repeindre trois cadres de fenêtres côté rue et un quatrième sur la façade latérale, qui donne sur un passage étroit. Des photos des deux murs et la largeur du passage aideront à déterminer s’il faut chiffrer la quatrième fenêtre séparément.",
                ),
                "package": "facade-platforms",
            },
            {
                "title": ("Plaster repairs in a Bronte Village restaurant", "Réparation de plâtre dans un restaurant de Bronte Village"),
                "body": (
                    "A plasterer is repairing a ceiling cornice in the entrance vestibule. A fixed host stand occupies one corner, and both sets of doors swing into the room. The restaurant manager can show the door swings on a sketch and give the time between the last service and the next opening.",
                    "Un plâtrier doit réparer une corniche au plafond du vestibule. Un comptoir d’accueil fixe occupe un coin et les portes s’ouvrent vers l’intérieur du vestibule. Le gestionnaire peut indiquer leur débattement sur un croquis et préciser le temps disponible entre la fin du service et la réouverture.",
                ),
                "package": "lobby-ceiling",
            },
        ),
        "checklist": (
            ("Mark the first and last points the trade needs to reach, including work around a corner.", "Indiquez le début et la fin de la zone à atteindre, y compris les travaux qui se poursuivent sur un autre mur."),
            ("Measure the clear space beside fixed counters, door swings or a side passage.", "Mesurez l’espace libre près des comptoirs fixes, dans l’arc d’ouverture des portes ou dans le passage latéral."),
            ("Give the earliest setup time and the time the entrance must reopen.", "Précisez à partir de quelle heure le montage peut commencer et à quelle heure l’entrée doit rouvrir."),
        ),
        "resource": {
            "title": ("Oakville road corridor permits", "Permis relatifs aux emprises routières à Oakville (en anglais)"),
            "body": (
                "If your proposed setup reaches beyond the property line, Oakville’s guide covers temporary street occupation and links to the Town’s development engineering permit application.",
                "Si l’installation prévue dépasse la limite de propriété, le guide d’Oakville explique l’occupation temporaire de la rue et donne accès au formulaire de demande de permis de la municipalité.",
            ),
            "url": (OAKVILLE_PERMITS, OAKVILLE_PERMITS),
        },
    },
    "burlington": {
        "city": "Burlington",
        "title": ("Commercial Scaffold Rental & Installation in Burlington",
                  "Location d’échafaudages commerciaux avec montage à Burlington"),
        "compact_french_heading": True,
        "description": (
            "Request scaffolding for masonry repairs in Aldershot or overhead work in a downtown Burlington gallery. See what measurements and schedules to include.",
            "Demandez un échafaudage pour des travaux de maçonnerie à Aldershot ou en hauteur dans une galerie du centre-ville de Burlington. Voyez quels détails fournir.",
        ),
        "intro": (
            "When an Aldershot business or downtown Burlington venue can release only part of a room or yard, the work schedule matters as much as its dimensions. Include the dates the trade needs access and the times the space must return to use.",
            "Lorsqu’un commerce d’Aldershot ou un établissement du centre-ville de Burlington ne peut libérer qu’une partie de sa cour ou d’une salle, l’horaire compte autant que les dimensions. Indiquez les dates des travaux et les moments où l’espace doit redevenir accessible.",
        ),
        "asset": "masonry-access",
        "examples": (
            {
                "title": ("Repointing beside an Aldershot loading bay", "Rejointoiement près d’un quai de chargement à Aldershot"),
                "body": (
                    "A mason needs access to brickwork above the ramp beside a loading bay. Trucks reverse through part of the proposed work area on delivery mornings. A marked yard plan can show both the brickwork and the turning space the tenant needs for deliveries.",
                    "Un maçon doit refaire les joints du mur au-dessus d’une rampe qui longe un quai de chargement. Les matins de livraison, les camions reculent dans une partie de la zone prévue pour les travaux. Sur un plan de la cour, le locataire peut situer le mur et l’espace de manœuvre à garder libre.",
                ),
                "package": "masonry-repointing",
            },
            {
                "title": ("An overhead hanging rail in a downtown gallery", "Une cimaise en hauteur dans une galerie du centre-ville"),
                "body": (
                    "A gallery is changing exhibitions. An installer needs to reach a short section of hanging rail above a display wall after the artwork comes down. The curator can provide the rail height and the date the next exhibition starts moving in.",
                    "Une galerie prépare sa prochaine exposition. Une fois les œuvres décrochées, un installateur doit atteindre une courte section de cimaise en haut d’un mur d’exposition. La personne responsable peut fournir la hauteur de la cimaise et la date d’arrivée des prochaines œuvres.",
                ),
                "package": "interior-tower",
            },
        ),
        "checklist": (
            ("Show the work height and any slope or ramp directly below.", "Indiquez la hauteur des travaux et toute pente ou rampe située directement en dessous."),
            ("Mark the space needed to manoeuvre trucks or move crated items.", "Indiquez l’espace nécessaire pour manœuvrer les camions ou déplacer les caisses."),
            ("Give the next delivery or move-in date that limits the rental period.", "Précisez la date de la prochaine livraison ou installation qui fixe la fin de la période de location."),
        ),
        "resource": {
            "title": ("Burlington road and transportation permits", "Permis de voirie et de transport à Burlington (en anglais)"),
            "body": (
                "If equipment or materials would be stored on a City road, Burlington’s transportation permit guide links to the road occupancy application for that use.",
                "Si vous prévoyez entreposer du matériel ou des matériaux sur une rue municipale, le guide de Burlington donne accès à la demande de permis d’occupation de la voie publique pour cet usage.",
            ),
            "url": (BURLINGTON_PERMITS, BURLINGTON_PERMITS),
        },
    },
    "milton": {
        "city": "Milton",
        "title": ("Commercial scaffolding in Milton", "Échafaudages commerciaux à Milton"),
        "description": (
            "Scope scaffold access at warehouse loading bays in Derry Green or inside a Main Street shop. See Milton examples and request a quote for your site.",
            "Prévoyez l’accès aux quais d’un entrepôt de Derry Green ou aux cabines d’essayage d’un commerce de la rue Main. Demandez une soumission à Milton.",
        ),
        "intro": (
            "If your Milton location has several similar bays or rooms, tell us how many the crew can use at once. That distinction affects whether the quote covers one continuous setup or a sequence of shorter visits.",
            "Si votre établissement à Milton compte plusieurs quais ou locaux semblables, précisez combien peuvent être libérés en même temps. On pourra ainsi chiffrer une installation continue ou une série d’interventions plus courtes.",
        ),
        "asset": "facade",
        "examples": (
            {
                "title": ("Canopy joints at Derry Green loading bays", "Joints d’auvents au-dessus de quais à Derry Green"),
                "body": (
                    "At a warehouse in Derry Green Business Park, a contractor is renewing the sealant where three dock canopies meet the wall. Dispatch can release two adjacent bays together and the third on another day. A numbered photo and the projection of each canopy give the estimator the scope for both visits.",
                    "Dans un entrepôt du parc d’affaires Derry Green, un entrepreneur doit refaire le joint entre le mur et l’auvent de chacun des trois quais. Le service d’expédition peut libérer deux quais voisins le même jour et le troisième plus tard. Une photo des quais numérotés et la saillie de chaque auvent permettent de chiffrer les deux visites.",
                ),
                "package": "facade-platforms",
            },
            {
                "title": ("A fitting-room curtain rail on Main Street", "Un rail de rideau pour une cabine d’essayage rue Main"),
                "body": (
                    "A clothing shop is replacing a curved rail above its largest fitting room. The low partition is fixed, but the central mirror can be taken out. The shopfitter can mark both on a plan and show the distance from the open floor to the farthest part of the rail.",
                    "Une boutique de vêtements remplace le rail courbe au-dessus de sa plus grande cabine d’essayage. La cloison basse est fixe, mais le miroir central peut être retiré. L’installateur peut les situer sur un plan et indiquer la distance entre l’espace dégagé au sol et le point du rail le plus éloigné.",
                ),
                "package": "interior-tower",
            },
        ),
        "checklist": (
            ("Number the bays or rooms and identify the ones that can be released together.", "Numérotez les quais ou les locaux et indiquez ceux qui peuvent être libérés ensemble."),
            ("Include the work height and the distance from clear floor space to the far edge.", "Indiquez la hauteur des travaux et la distance entre l’espace libre au sol et le point le plus éloigné à atteindre."),
            ("Give the order of visits and when deliveries or customer appointments resume.", "Précisez l’ordre des visites et l’heure de reprise des livraisons ou des rendez-vous."),
        ),
        "resource": {
            "title": ("Milton road and driveway permits", "Permis de voirie et d’entrée de cour à Milton (en anglais)"),
            "body": (
                "Milton’s permit guide asks applicants to verify who manages the road before applying. Use the guide to distinguish a Town road from a Halton Regional road when a work area extends onto the public right-of-way.",
                "Milton demande de vérifier de quelle administration relève la route avant de déposer une demande. Si les travaux empiètent sur la voie publique, le guide vous aide à distinguer les rues municipales des routes de la région de Halton.",
            ),
            "url": (MILTON_PERMITS, MILTON_PERMITS),
        },
    },
}
