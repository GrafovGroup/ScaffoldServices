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
BRANTFORD_PERMIT = "https://www.brantford.ca/living-here/my-property/right-of-way-activity/"


GUELPH_PERMIT = "https://guelph.ca/business/licences-and-permits/street-occupancy-permits/"
CAMBRIDGE_PERMIT = (
    "https://www.cambridge.ca/resident-services/roads-sidewalks/"
    "transportation-corridor-management/"
)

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
    "guelph": {
        "city": "Guelph",
        "title": ("Commercial scaffolding in Guelph", "Échafaudages commerciaux à Guelph"),
        "description": (
            "Request scaffold access for stonework on Wyndham Street or a workshop repair in Guelph’s Ward neighbourhood. See which dimensions to include.",
            "Demandez un échafaudage pour un mur de pierre de la rue Wyndham ou un atelier du quartier St. Patrick’s Ward à Guelph. Voyez quelles mesures fournir.",
        ),
        "intro": (
            "A mason repairing one course of stone and a technician servicing a workshop door need different views of the site. For a Guelph quote, mark both ends of the repair on a photo and show what stands between the crew and the wall.",
            "Un maçon qui répare une assise de pierre et un technicien qui remet en état une porte d’atelier ont besoin de vues différentes du chantier. Pour une soumission à Guelph, indiquez sur une photo les deux extrémités de la réparation et ce qui se trouve entre l’équipe et le mur.",
        ),
        "asset": "masonry-access",
        "examples": (
            {
                "title": ("Repointing a stone band on Wyndham Street", "Rejointoiement d’un bandeau de pierre sur la rue Wyndham"),
                "body": (
                    "A mason is pricing the mortar joints along a narrow band of stone above a downtown shop. Some joints continue behind a projecting cornice. Mark the visible damage and the section the mason wants to inspect before confirming the length of the repair.",
                    "Un maçon estime le coût du rejointoiement d’un mince bandeau de pierre au-dessus d’un commerce du centre-ville. Certains joints se prolongent derrière une corniche en saillie. Sur une photo, distinguez les joints abîmés de la section que le maçon veut examiner avant de confirmer la longueur à réparer.",
                ),
                "package": "masonry-repointing",
            },
            {
                "title": ("A sliding door track in St. Patrick’s Ward", "Le rail d’une porte coulissante dans St. Patrick’s Ward"),
                "body": (
                    "A joinery shop needs a technician to reach the upper track of a sliding partition between two workrooms. A fixed workbench stops short of one end of the track. The owner can give the track height, the gap beside the bench and the hours when both rooms can be taken out of use.",
                    "Dans un atelier de menuiserie, un technicien doit atteindre le rail supérieur d’une cloison coulissante entre deux salles de travail. Un établi fixe s’arrête juste avant une extrémité du rail. Le propriétaire peut préciser la hauteur du rail, l’espace libre près de l’établi et les heures où les deux salles peuvent être libérées.",
                ),
                "package": "interior-tower",
            },
        ),
        "checklist": (
            ("Give the length and height of the stone band or track.", "Précisez la longueur et la hauteur du bandeau de pierre ou du rail."),
            ("Show the depth of cornices, benches or other projections below the work.", "Indiquez la profondeur des corniches, des établis ou des autres éléments en saillie sous la zone visée."),
            ("Flag any section the trade needs to inspect before committing to a repair.", "Indiquez toute section que l’entrepreneur doit inspecter avant de confirmer les réparations."),
        ),
        "resource": {
            "title": ("Guelph road occupancy permits", "Permis d’occupation de la voie publique à Guelph (en anglais)"),
            "body": (
                "Guelph’s road occupancy guide lists scaffold placement, temporary storage and deliveries as distinct activities. Identify which of those activities would take place on the municipal right-of-way.",
                "Le guide de Guelph distingue la mise en place d’un échafaudage, l’entreposage temporaire et les livraisons. Précisez lesquelles de ces activités auraient lieu sur l’emprise municipale.",
            ),
            "url": (GUELPH_PERMIT, GUELPH_PERMIT),
        },
    },
    "cambridge": {
        "city": "Cambridge",
        "title": ("Commercial scaffolding in Cambridge", "Échafaudages commerciaux à Cambridge"),
        "description": (
            "Plan access for a window survey in Galt or acoustic panel work in Hespeler. Explore Cambridge scaffold examples and request a quote for your site.",
            "Planifiez l’accès pour un relevé de fenêtres à Galt ou des travaux acoustiques à Hespeler. Consultez les exemples à Cambridge et demandez une soumission.",
        ),
        "intro": (
            "A Cambridge renovation may start with a survey before the replacement parts are ordered. Tell us whether the trade needs a short visit to take measurements, a return visit for installation or access throughout both stages.",
            "À Cambridge, un projet de rénovation peut commencer par un relevé avant la commande des pièces. Indiquez si l’entrepreneur prévoit une courte visite pour mesurer, une deuxième visite pour la pose ou un accès continu entre les deux.",
        ),
        "asset": "facade",
        "examples": (
            {
                "title": ("A survey of upper windows in Galt", "Relevé des fenêtres à l’étage à Galt"),
                "body": (
                    "A window contractor needs to measure four openings across the upper storey of a commercial building before a supplier can fabricate the frames. Numbering the openings on a photo makes it clear which ones the survey covers and which ones might need a second visit.",
                    "Un entrepreneur en fenestration doit mesurer quatre ouvertures à l’étage d’un immeuble commercial avant que le fournisseur puisse fabriquer les cadres. Une photo où les ouvertures sont numérotées permet de préciser celles à mesurer et celles qui pourraient nécessiter une deuxième visite.",
                ),
                "package": "facade-platforms",
            },
            {
                "title": ("Acoustic panels in a Hespeler rehearsal room", "Panneaux acoustiques dans une salle de répétition à Hespeler"),
                "body": (
                    "A studio owner is replacing two damaged acoustic panels high on an end wall. The installer needs the floor in front of the panels cleared of instruments for one visit. A photo from the opposite wall shows the panel edges and the stage riser below them.",
                    "Dans un studio, deux panneaux acoustiques en hauteur sur le mur du fond sont à remplacer. Pour la visite de l’installateur, le propriétaire peut retirer les instruments qui se trouvent devant les panneaux. Une photo prise du mur opposé montre leur contour et la plateforme de scène en dessous.",
                ),
                "package": "interior-tower",
            },
        ),
        "checklist": (
            ("Number the windows or panels and mark their approximate heights.", "Numérotez les fenêtres ou les panneaux et indiquez leur hauteur approximative."),
            ("Show where the floor or ground changes level below the work.", "Montrez les changements de niveau du plancher ou du sol sous la zone de travail."),
            ("List the survey and installation dates separately if a return visit is planned.", "Si une deuxième visite est prévue, donnez séparément les dates du relevé et de la pose."),
        ),
        "resource": {
            "title": ("Cambridge highway occupancy permits", "Permis d’occupation de la voie publique à Cambridge (en anglais)"),
            "body": (
                "Cambridge’s transportation corridor guide covers work that occupies a City roadway or sidewalk. It links to the highway occupancy permit application and explains which parts of the public right-of-way it covers.",
                "Le guide de Cambridge traite des travaux qui occupent une chaussée ou un trottoir municipal. Il précise les parties de l’emprise publique visées et donne accès à la demande de permis d’occupation.",
            ),
            "url": (CAMBRIDGE_PERMIT, CAMBRIDGE_PERMIT),
        },
    },
    "brantford": {
        "city": "Brantford",
        "title": ("Commercial scaffolding in Brantford", "Échafaudages commerciaux à Brantford"),
        "description": (
            "Explore access for a Colborne Street glazing job and an overhead speaker repair in Braneida Business Park. Prepare a Brantford scaffold quote request.",
            "Préparez une soumission à Brantford pour des travaux de vitrage rue Colborne ou pour atteindre un haut-parleur dans un atelier du parc d’affaires Braneida.",
        ),
        "intro": (
            "A contractor quoting a Brantford shop window needs to know which face of the glass is accessible. Inside a workshop, a workbench or machine can leave the same horizontal gap between the crew and its task. A side view shows that gap much better than a close-up.",
            "Pour des travaux sur une vitrine à Brantford, l’entrepreneur doit savoir de quel côté du verre l’équipe peut travailler. Dans un atelier, un établi ou une machine peut aussi éloigner l’équipe de l’élément à atteindre. Une vue de côté montre bien cet écart.",
        ),
        "asset": "glazing-bay",
        "examples": (
            {
                "title": ("Matching a patterned pane on Colborne Street", "Remplacement d’un verre texturé sur la rue Colborne"),
                "body": (
                    "A downtown shop has a cracked patterned pane at the top of its display window. Its glazier wants to inspect the pattern and rebate before ordering a match. The tenant can identify the pane and confirm whether the display backing can be removed for access from inside.",
                    "Dans le haut de la vitrine d’un commerce du centre-ville, un panneau de verre texturé est fêlé. Le vitrier veut examiner le motif et la feuillure avant de commander un panneau assorti. Le locataire peut indiquer le panneau visé et préciser si le fond de la vitrine se démonte pour permettre l’accès de l’intérieur.",
                ),
                "package": "glazing-bay",
            },
            {
                "title": ("A paging speaker in a Braneida workshop", "Un haut-parleur d’appel dans un atelier de Braneida"),
                "body": (
                    "A communications technician needs to replace a wall-mounted speaker above an assembly bench in Braneida Business Park. The bench stays in place, but the adjacent aisle can close between production runs. A floor plan showing the bench depth and the free aisle width helps scope that access.",
                    "Un technicien en télécommunications doit remplacer un haut-parleur mural au-dessus d’un établi d’assemblage dans le parc d’affaires Braneida. L’établi reste en place, mais l’allée voisine peut être fermée entre deux séries de production. Un plan indiquant la profondeur de l’établi et la largeur libre de l’allée permet de préciser l’accès nécessaire.",
                ),
                "package": "interior-tower",
            },
        ),
        "checklist": (
            ("Mark the exact pane or device and identify the side the trade needs to reach.", "Indiquez le panneau ou l’appareil visé et le côté auquel l’équipe doit accéder."),
            ("Photograph any display backing, bench or partition that affects the approach.", "Photographiez le fond de vitrine, l’établi ou la cloison qui influe sur l’accès."),
            ("Say when an inspection can happen and whether installation needs a separate visit.", "Précisez quand l’inspection peut avoir lieu et si une deuxième visite est prévue pour la pose."),
        ),
        "resource": {
            "title": ("Brantford right-of-way activity permits", "Permis d’utilisation de l’emprise publique à Brantford (en anglais)"),
            "body": (
                "Brantford’s guide addresses equipment and materials occupying public space during work on private property. It also covers temporary sidewalk closures. Show any proposed use of the sidewalk separately from the work on the building.",
                "Le guide de Brantford traite du matériel et des matériaux qui occupent l’emprise publique pendant des travaux sur un terrain privé, ainsi que des fermetures temporaires de trottoirs. Indiquez séparément l’espace à occuper sur le trottoir et les travaux prévus sur l’immeuble.",
            ),
            "url": (BRANTFORD_PERMIT, BRANTFORD_PERMIT),
        },
    },
}
