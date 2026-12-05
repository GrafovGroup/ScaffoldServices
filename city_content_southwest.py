"""Bilingual scaffold planning guides for southwestern Ontario."""

LONDON_PERMIT = "https://london.ca/living-london/building-renovating/work-approval-permits"
KITCHENER_PERMIT = (
    "https://www.kitchener.ca/development-and-construction/"
    "resources-for-builders-and-developers/road-occupancy-or-work-permits/"
)
WATERLOO_PERMIT = (
    "https://www.waterloo.ca/roads-and-cycling/get-a-road-or-parking-permit/"
    "get-a-road-occupancy-permit/"
)
WINDSOR_PERMIT = "https://www.citywindsor.ca/residents/building/building-permits/Hoarding"


SOUTHWEST_GUIDES = {
    "london": {
        "city": "London",
        "title": ("Commercial scaffolding in London, Ontario", "Échafaudages commerciaux à London, en Ontario"),
        "description": (
            "Plan scaffold access for sign work in Old East Village or stairwell painting on Richmond Row. See London project examples and request a quote.",
            "Préparez des travaux d’enseigne dans Old East Village ou de peinture sur Richmond Row. Voyez des exemples à London et demandez une soumission.",
        ),
        "intro": (
            "A shop can close its front door for an afternoon while the upstairs offices still need theirs. For a London rental, mark which entrances share the work area and when each tenant can make space for the trades.",
            "Un commerce peut fermer sa porte le temps d’un après-midi alors que les bureaux à l’étage doivent rester accessibles. Pour une location à London, indiquez quelles entrées donnent sur le chantier et à quel moment chaque locataire peut libérer les lieux.",
        ),
        "asset": "storefront",
        "examples": (
            {
                "title": ("New sign lettering in Old East Village", "Nouveau lettrage d’une enseigne dans Old East Village"),
                "body": (
                    "A sign painter is refreshing the lettering above a Dundas Street shop. The awning projects beyond the sign, and the shop receives stock through the front door on Tuesday mornings. Show the awning from the side and include the delivery window.",
                    "Une peintre en lettres refait le lettrage au-dessus d’une boutique de la rue Dundas. L’auvent s’avance au-delà de l’enseigne et la marchandise arrive par la porte avant le mardi matin. Joignez une photo de profil de l’auvent et précisez l’horaire de livraison.",
                ),
                "package": "sign-band",
            },
            {
                "title": ("A shared staircase on Richmond Row", "Un escalier partagé sur Richmond Row"),
                "body": (
                    "A painter needs to reach the wall above a turn in the stairs to a second-floor studio. A restaurant uses the lower landing for deliveries before lunch. Photos looking up and down the stair show both the work surface and the shared landing.",
                    "Un peintre doit atteindre le mur au-dessus du tournant d’un escalier qui mène à un studio à l’étage. Un restaurant reçoit ses livraisons au palier du bas avant le dîner. Des photos prises du haut et du bas de l’escalier montrent à la fois la surface à peindre et le palier partagé.",
                ),
                "package": "stairwell-painting",
            },
        ),
        "checklist": (
            ("Show where the scaffold components could be unloaded and where they would go next.", "Montrez où le matériel pourrait être déchargé et par où il serait acheminé jusqu’au chantier."),
            ("Include a side view of any projection or a view across the stair landing.", "Joignez une vue de profil des éléments en saillie ou une photo qui montre toute la largeur du palier."),
            ("Give the trades’ work dates and the delivery hours for any shared entrance.", "Précisez les dates d’intervention des gens de métier et les heures de livraison aux entrées partagées."),
        ),
        "resource": {
            "title": ("London work approval permits", "Permis de travaux de la Ville de London (en anglais)"),
            "body": (
                "London’s guide covers equipment or materials stored in the municipal right-of-way. It explains how to show the location and extent of that space on a drawing.",
                "Le guide de London traite de l’entreposage de matériel ou de matériaux dans l’emprise municipale. Il précise comment indiquer sur un plan l’emplacement et l’étendue de l’espace occupé.",
            ),
            "url": (LONDON_PERMIT, LONDON_PERMIT),
        },
    },
    "kitchener-waterloo": {
        "city": "Kitchener–Waterloo",
        "municipalities": ("Kitchener", "Waterloo"),
        "title": ("Commercial scaffolding in Kitchener–Waterloo", "Échafaudages commerciaux à Kitchener–Waterloo"),
        "description": (
            "Plan masonry access in Kitchener or interior lighting work in Waterloo. Find local permit links and request a scaffold quote for the city where you work.",
            "Prévoyez l’accès à un mur de briques à Kitchener ou aux luminaires d’un hall à Waterloo. Consultez les liens municipaux et demandez une soumission.",
        ),
        "intro": (
            "For a scaffold quote in Kitchener or Waterloo, start with the municipality and the entrance the crew would use. A street address may point to the front door even when materials have to come through a rear courtyard or loading dock.",
            "Pour une soumission à Kitchener ou à Waterloo, indiquez la municipalité et l’entrée à utiliser. L’adresse peut mener à la porte principale même si le matériel doit passer par une cour arrière ou un quai de chargement.",
        ),
        "asset": "masonry-access",
        "examples": (
            {
                "city": "kitchener",
                "title": ("Courtyard masonry near Kitchener’s Victoria Park", "Rejointoiement côté cour près du parc Victoria à Kitchener"),
                "body": (
                    "A mason is repointing brick around two office windows facing a courtyard. The only delivery route is a gated passage beside the building. A photo of the open gate, its clear width and a view of the wall help the estimator assess access.",
                    "Un maçon refait les joints autour de deux fenêtres de bureau donnant sur une cour. L’unique passage pour les livraisons est fermé par un portail à côté de l’immeuble. Une photo du portail ouvert, sa largeur libre et une vue du mur aident à évaluer l’accès.",
                ),
                "package": "masonry-repointing",
            },
            {
                "city": "waterloo",
                "title": ("Pendant lights in an Uptown Waterloo lobby", "Luminaires suspendus dans un hall du quartier Uptown à Waterloo"),
                "body": (
                    "An electrician is changing pendant lights over a fixed reception counter. One row hangs over the counter and another over the floor. Mark both rows on a plan and show the distance from each row to the counter edge.",
                    "Une électricienne remplace des luminaires suspendus dans un hall. Une rangée se trouve au-dessus d’un comptoir fixe et l’autre au-dessus du passage. Indiquez les deux rangées sur un plan et mesurez leur distance par rapport au bord du comptoir.",
                ),
                "package": "atrium-lighting",
            },
        ),
        "checklist": (
            ("Name the municipality and identify the actual receiving entrance.", "Précisez la municipalité et indiquez l’entrée où le matériel sera reçu."),
            ("Measure the narrowest gate or doorway on the delivery route.", "Mesurez la largeur libre du portail ou de la porte la plus étroite sur le trajet."),
            ("Mark any permanent obstacle between the scaffold and the surface the trade needs to reach.", "Indiquez tout obstacle fixe entre l’emplacement prévu de l’échafaudage et la surface à atteindre."),
        ),
        "resource": {
            "title": ("Kitchener road occupancy and work permits", "Permis d’occupation et de travaux de Kitchener (en anglais)"),
            "body": (
                "For work reaching a Kitchener sidewalk or roadway, the city’s guide distinguishes municipal streets from regional roads and directs applicants to the appropriate office.",
                "Pour un chantier qui empiète sur un trottoir ou une rue à Kitchener, le guide distingue les voies municipales des routes régionales et indique où déposer la demande.",
            ),
            "url": (KITCHENER_PERMIT, KITCHENER_PERMIT),
        },
        "additional_resources": (
            {
                "title": ("Waterloo road occupancy permits", "Permis d’occupation de la voie publique à Waterloo (en anglais)"),
                "body": (
                    "For a site in Waterloo, consult the city’s guidance on occupying roads, sidewalks, boulevards and trails. It also points to the Region’s permit process for regional roads.",
                    "Pour un chantier à Waterloo, consultez les indications de la Ville sur l’occupation des rues, des trottoirs, des accotements et des sentiers. Le guide renvoie aussi à la procédure de la Région pour les routes régionales.",
                ),
                "url": (WATERLOO_PERMIT, WATERLOO_PERMIT),
            },
        ),
    },
    "windsor": {
        "city": "Windsor",
        "title": ("Commercial scaffolding in Windsor", "Échafaudages commerciaux à Windsor"),
        "description": (
            "Explore access for a Walkerville shop window and a Ford City showroom ceiling. Request a Windsor scaffold quote with the dimensions and dates for your site.",
            "Prévoyez l’accès à une vitrine de Walkerville ou au plafond d’une salle d’exposition de Ford City. Demandez une soumission pour votre chantier à Windsor.",
        ),
        "intro": (
            "A scaffold rental may need to fit around a glass delivery or a showroom that can free up only one bay at a time. For a Windsor enquiry, describe the sequence of work and when the space will be clear for setup and pickup.",
            "La location doit parfois tenir compte d’une livraison de verre ou d’une salle d’exposition dont on ne peut libérer qu’une section à la fois. Pour votre chantier à Windsor, précisez l’ordre des travaux et les moments où l’espace sera libre pour le montage et la reprise.",
        ),
        "asset": "glazing-bay",
        "examples": (
            {
                "title": ("Transom glass at a Walkerville corner shop", "Une imposte à remplacer dans une boutique de Walkerville"),
                "body": (
                    "A glazier is replacing a cracked transom above the display window on one side of a corner shop. Glass arrives at the side door while customers use the corner entrance. A sketch of both street fronts makes the glass delivery route clear.",
                    "Un vitrier remplace une imposte fissurée au-dessus d’une vitrine d’angle. Le verre arrive par la porte latérale pendant que la clientèle entre par la porte au coin de la rue. Un croquis des deux façades permet de repérer le trajet du verre.",
                ),
                "package": "glazing-bay",
            },
            {
                "title": ("Showroom ceiling beams in Ford City", "Poutres au plafond d’une salle d’exposition à Ford City"),
                "body": (
                    "A painter is refinishing ceiling beams over two vehicle displays. The dealer can clear one bay this week and the second after a scheduled pickup. Give the ceiling height over each bay and show the passage between the fixed display stands.",
                    "Un peintre refait la finition des poutres au-dessus de deux véhicules en exposition. Le concessionnaire peut libérer une section cette semaine et l’autre après la remise d’un véhicule. Précisez la hauteur du plafond dans chaque section et montrez le passage entre les présentoirs fixes.",
                ),
                "package": "interior-tower",
            },
        ),
        "checklist": (
            ("Mark the work face and the entrance used for fragile deliveries.", "Indiquez la surface à atteindre et l’entrée prévue pour les livraisons de matériaux fragiles."),
            ("Show which displays, vehicles or furniture can move before setup.", "Précisez quels présentoirs, véhicules ou meubles pourront être déplacés avant le montage."),
            ("List the work periods for each bay and the date the last bay must reopen.", "Indiquez les périodes de travaux prévues dans chaque section et la date de réouverture de la dernière."),
        ),
        "resource": {
            "title": ("Windsor construction hoarding permits", "Permis de palissade de chantier à Windsor (en anglais)"),
            "body": (
                "If a proposed fence or enclosure takes up public space, Windsor’s hoarding guide describes the site drawing and pedestrian or traffic plan reviewed with a permit application.",
                "Si une clôture ou une palissade doit occuper une partie de la voie publique, le guide de Windsor décrit le dessin du chantier et le plan de circulation des piétons ou des véhicules examinés avec la demande de permis.",
            ),
            "url": (WINDSOR_PERMIT, WINDSOR_PERMIT),
        },
    },
}
