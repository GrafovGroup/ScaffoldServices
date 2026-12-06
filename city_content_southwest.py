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
CHATHAM_KENT_PERMIT = "https://www.chatham-kent.ca/apply/permits/Pages/Public-Works-Permits.aspx"
SARNIA_PERMIT = "https://www.sarnia.ca/engineering/road-occupancy-permit-application/"
WOODSTOCK_PERMIT = "https://www.cityofwoodstock.ca/parking-roads-transit/road-closures/"
STRATFORD_PERMIT = "https://www.stratford.ca/live-here/infrastructure-services/engineering/"


GUELPH_PERMIT = "https://guelph.ca/business/licences-and-permits/street-occupancy-permits/"
CAMBRIDGE_PERMIT = (
    "https://www.cambridge.ca/resident-services/roads-sidewalks/"
    "transportation-corridor-management/"
)

SOUTHWEST_GUIDES = {
    "london": {
        "city": "London",
        "title": ("Commercial Scaffold Rental & Installation in London, Ontario",
                  "Location d’échafaudages commerciaux avec montage à London, en Ontario"),
        "compact_french_heading": True,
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
        "title": ("Commercial Scaffold Rental & Installation in Kitchener–Waterloo",
                  "Location d’échafaudages commerciaux avec montage à Kitchener–Waterloo"),
        "compact_french_heading": True,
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
        "title": ("Commercial Scaffold Rental & Installation in Windsor",
                  "Location d’échafaudages commerciaux avec montage à Windsor"),
        "compact_french_heading": True,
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
        "title": ("Commercial Scaffold Rental & Installation in Guelph",
                  "Location d’échafaudages commerciaux avec montage à Guelph"),
        "compact_french_heading": True,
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
        "title": ("Commercial Scaffold Rental & Installation in Cambridge",
                  "Location d’échafaudages commerciaux avec montage à Cambridge"),
        "compact_french_heading": True,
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
    "chatham-kent": {
        "city": "Chatham-Kent",
        "title": ("Commercial scaffolding in Chatham-Kent", "Échafaudages commerciaux à Chatham-Kent"),
        "description": (
            "Plan access to a Blenheim produce market fascia or steel-sash glazing in a Wallaceburg workshop. Request a Chatham-Kent scaffold quote.",
            "Prévoyez l’accès au bandeau d’un marché à Blenheim ou aux fenêtres d’un atelier à Wallaceburg. Demandez une soumission à Chatham-Kent.",
        ),
        "intro": (
            "Include the community with the street address for a Chatham-Kent rental. In a market or a workshop, say where the replacement parts will arrive and whether the scaffold is needed for one visit or for measuring and installation on different dates.",
            "Pour une location à Chatham-Kent, précisez la localité avec l’adresse du chantier. Dans un marché ou un atelier, indiquez où les pièces de remplacement seront livrées et s’il faut prévoir des accès distincts pour la prise de mesures et la pose.",
        ),
        "asset": "storefront",
        "examples": (
            {
                "title": ("A made-to-measure fascia panel in Blenheim", "Un panneau de devanture sur mesure à Blenheim"),
                "body": (
                    "A sign maker is replacing a curved fascia panel above a produce market entrance. The shop drawings are missing, so the sign maker first needs access to take a template and will return with the finished panel. Give the two visit dates and the days produce pallets occupy the space below.",
                    "Un enseigniste remplace un panneau courbe du bandeau au-dessus de l’entrée d’un marché de fruits et légumes. En l’absence des dessins d’atelier, il doit d’abord relever la forme avec un gabarit, puis revenir poser le panneau fabriqué. Précisez les dates des deux visites et les jours où les palettes de produits occupent l’espace en dessous.",
                ),
                "package": "sign-band",
            },
            {
                "title": ("Numbered panes in a Wallaceburg workshop", "Des carreaux numérotés dans un atelier à Wallaceburg"),
                "body": (
                    "A glazier is replacing three broken panes in one large steel-sash window. From the yard they look identical, but their dimensions differ. Number them on an exterior photo, match the numbers to the ordered glass and show the point where the delivery truck can stop without blocking the workshop door.",
                    "Un vitrier remplace trois carreaux cassés dans une grande fenêtre à châssis d’acier. Depuis la cour, ils paraissent identiques, mais leurs dimensions diffèrent. Numérotez-les sur une photo extérieure, associez chaque numéro à la vitre commandée et montrez où le camion peut s’arrêter sans bloquer la porte de l’atelier.",
                ),
                "package": "glazing-bay",
            },
        ),
        "checklist": (
            ("Give the community and the entrance or yard where deliveries should arrive.", "Indiquez la localité et l’entrée ou la cour où les livraisons doivent se présenter."),
            ("Identify the replacement pieces on a photo and note which still need measuring.", "Identifiez les pièces à remplacer sur une photo et précisez celles dont les mesures restent à prendre."),
            ("List the measuring and installation dates alongside stock or glass deliveries.", "Indiquez les dates de prise de mesures et de pose ainsi que les livraisons de marchandises ou de verre."),
        ),
        "resource": {
            "title": ("Chatham-Kent public works permits", "Permis de travaux publics de Chatham-Kent (en anglais)"),
            "body": (
                "Chatham-Kent’s public works page identifies an encroachment permit for private work that occupies or blocks municipal property. It also lists the other permits handled by Public Works.",
                "La page des travaux publics de Chatham-Kent présente le permis d’empiètement qui vise l’occupation ou l’obstruction d’un terrain municipal à des fins privées. Elle répertorie aussi les autres permis relevant de ce service.",
            ),
            "url": (CHATHAM_KENT_PERMIT, CHATHAM_KENT_PERMIT),
        },
    },
    "sarnia": {
        "city": "Sarnia",
        "title": ("Commercial scaffolding in Sarnia", "Échafaudages commerciaux à Sarnia"),
        "description": (
            "Plan scaffold access for brick infill at a Mitton Village print shop or an indoor flag display near Sarnia’s waterfront. Request a quote for your site.",
            "Prévoyez l’accès à un mur de briques à Mitton Village ou à la poulie d’un drapeau dans une salle près des berges. Demandez une soumission à Sarnia.",
        ),
        "intro": (
            "The outline of a former loading door can be hard to spot in a wide photo. A pulley at the end of a balcony is easy to misplace for the same reason. For a Sarnia quote, send one view of the whole wall and mark the precise joints or fitting your trade needs to reach.",
            "Sur une photo d’ensemble, on peut avoir du mal à distinguer le contour d’une ancienne porte de chargement ou à situer une poulie au bout d’une tribune. Pour une soumission à Sarnia, montrez tout le mur et indiquez précisément les joints ou le support à atteindre.",
        ),
        "asset": "masonry-access",
        "examples": (
            {
                "title": ("A bricked-in loading door in Mitton Village", "Une porte de chargement murée à Mitton Village"),
                "body": (
                    "A print shop wants a price for repointing the seam around a former loading door in its rear wall. A fixed awning over the paper recycling bins projects below one corner. Trace the joints to be repaired, measure the awning depth and show which bins can be moved on collection day.",
                    "Une imprimerie veut faire chiffrer le rejointoiement du pourtour d’une ancienne porte de chargement dans son mur arrière. Un auvent fixe abrite les bacs de récupération du papier sous l’un des coins. Tracez les joints à reprendre, mesurez la profondeur de l’auvent et indiquez quels bacs peuvent être déplacés le jour de la collecte.",
                ),
                "package": "masonry-repointing",
            },
            {
                "title": ("An indoor flag display near the Sarnia waterfront", "Un drapeau suspendu dans une salle près des berges à Sarnia"),
                "body": (
                    "A meeting hall is renewing the upper pulley for an indoor ceremonial flag. The fitting is on the wall beside the end of a viewing balcony. A photo along the wall should show whether it sits over the balcony or over the main floor, with the height measured from the surface directly below.",
                    "Une salle de réunion doit remplacer la poulie supérieure d’un drapeau de cérémonie. Le support est fixé au mur près de l’extrémité d’une tribune. Une photo prise dans l’axe du mur permettra de voir si la poulie surplombe la tribune ou le plancher de la salle. Mesurez sa hauteur depuis la surface à l’aplomb.",
                ),
                "package": "interior-tower",
            },
        ),
        "checklist": (
            ("Outline the brickwork or mark the pulley on a wide photo of the wall.", "Tracez le contour de la maçonnerie ou situez la poulie sur une photo du mur entier."),
            ("Show how far the awning or balcony projects below the repair.", "Indiquez jusqu’où l’auvent ou la tribune s’avance sous la réparation."),
            ("Include bin collection times or hall reservations that affect the rental dates.", "Indiquez les heures de collecte du papier ou les réservations de la salle à prendre en compte pour la location."),
        ),
        "resource": {
            "title": ("Sarnia road occupancy and hoarding permits", "Permis d’occupation de la voie publique et de palissade à Sarnia (en anglais)"),
            "body": (
                "Sarnia’s guide distinguishes road occupancy from temporary use of a sidewalk or parking space to support construction on an adjoining property. Review the application that corresponds to the area your work would occupy.",
                "Le guide de Sarnia distingue l’occupation de la voie publique de l’utilisation temporaire d’un trottoir ou d’une place de stationnement pour les besoins d’un chantier voisin. Consultez le formulaire qui correspond à l’espace que vous prévoyez occuper.",
            ),
            "url": (SARNIA_PERMIT, SARNIA_PERMIT),
        },
    },
    "woodstock": {
        "city": "Woodstock",
        "title": ("Commercial scaffolding in Woodstock, Ontario", "Échafaudages commerciaux à Woodstock, en Ontario"),
        "description": (
            "Plan scaffold access for a Dundas Street cornice repair or a showroom mirror on Commerce Way. Request a quote for your Woodstock, Ontario site.",
            "Prévoyez l’accès à une corniche de la rue Dundas ou au miroir d’une salle d’exposition sur Commerce Way. Demandez une soumission à Woodstock, en Ontario.",
        ),
        "intro": (
            "A carpenter pricing a cornice repair needs to see an intact section as well as the damage. For a Woodstock scaffold quote, show both on one photo and mark what sits directly below each spot.",
            "Pour chiffrer la réparation d’une corniche, le menuisier a besoin de voir une section intacte et la partie abîmée. Pour votre demande d’échafaudage à Woodstock, montrez les deux sur une photo et indiquez ce qui se trouve sous chacune.",
        ),
        "asset": "facade",
        "examples": (
            {
                "title": ("Matching a missing cornice block on Dundas Street", "Un motif à reproduire sur une corniche de la rue Dundas"),
                "body": (
                    "A carpenter is replacing a row of small wooden blocks under a shop cornice. The last intact block is over the doorway, several metres from the gap. Mark the block to be copied and the ends of the gap so the quote covers access for both the tracing and the repair.",
                    "Un menuisier doit refaire une rangée de petits blocs de bois sous la corniche d’une boutique. Le dernier bloc intact se trouve au-dessus de la porte, à plusieurs mètres de la partie manquante. Indiquez le bloc à reproduire et les deux extrémités de la réparation pour prévoir l’accès nécessaire au relevé du profil et à la pose.",
                ),
                "package": "facade-platforms",
            },
            {
                "title": ("A convex mirror in a Commerce Way showroom", "Un miroir convexe dans une salle d’exposition sur Commerce Way"),
                "body": (
                    "A showroom manager wants a contractor to replace the ceiling bracket for a mirror above the parts counter. From the aisle the mirror looks easy to reach, but the bracket is directly over a fixed cabinet. On a side photo, label the depth of the cabinet and the height of the bracket above the floor.",
                    "Un responsable de salle d’exposition fait remplacer la fixation au plafond d’un miroir au-dessus du comptoir des pièces. Depuis l’allée, le miroir paraît facile d’accès, mais la fixation se trouve à l’aplomb d’une armoire fixe. Sur une vue de côté, notez la profondeur de l’armoire et la hauteur de la fixation.",
                ),
                "package": "interior-tower",
            },
        ),
        "checklist": (
            ("Give the distance between the cornice sample and the repair, or the depth of the cabinet under the mirror.", "Indiquez la distance entre le motif intact et la réparation, ou la profondeur de l’armoire sous le miroir."),
            ("Show which doorway or counter customers will use while the trade is working.", "Montrez quelle entrée ou quel comptoir restera accessible à la clientèle pendant les travaux."),
            ("If the woodwork must be copied off site, list the measuring visit and the return visit separately.", "Si les pièces de bois doivent être reproduites en atelier, précisez les dates du relevé et de la pose."),
        ),
        "resource": {
            "title": ("Woodstock road occupancy and access permits", "Permis d’occupation de la voie publique et d’accès à Woodstock (en anglais)"),
            "body": (
                "Woodstock’s road closures page links to the road occupancy and access application for work that uses City property. The City lists façade and sign work as examples. Mark the boundary between the storefront and the sidewalk on your sketch.",
                "La page sur les fermetures de rues donne accès au formulaire à remplir pour occuper le domaine municipal. La Ville cite notamment les réfections de façades et la pose d’enseignes. Indiquez sur votre croquis la limite entre la devanture et le trottoir.",
            ),
            "url": (WOODSTOCK_PERMIT, WOODSTOCK_PERMIT),
        },
    },
    "stratford": {
        "city": "Stratford",
        "title": ("Commercial scaffolding in Stratford, Ontario", "Échafaudages commerciaux à Stratford, en Ontario"),
        "description": (
            "Request scaffold access for new awning fabric on Downie Street or a stage arch in a Stratford scene shop. See what to measure for your quote.",
            "Préparez une demande de soumission pour changer la toile d’un auvent rue Downie ou travailler sur une arche dans un atelier de décors à Stratford.",
        ),
        "intro": (
            "When can the installer take down the awning fabric on a busy shopping street? When does a finished set piece have to leave the workshop? For a Stratford scaffold quote, give the hours the crew can use the space and show the route the materials will take.",
            "À quelle heure peut-on retirer la toile d’un auvent sur une rue commerçante? Quand le décor doit-il quitter l’atelier? Pour une soumission à Stratford, précisez les heures où l’équipe aura accès aux lieux et le trajet prévu pour les matériaux.",
        ),
        "asset": "storefront",
        "examples": (
            {
                "title": ("New canvas for two Downie Street awnings", "Des toiles neuves pour deux auvents de la rue Downie"),
                "body": (
                    "A shop near Market Square wants to replace the canvas on two retractable awnings, one on either side of its entrance. The installer needs access along both rollers. Measure each roller and the gap over the door, and show where the old fabric can be rolled up clear of the entrance.",
                    "Un commerce près de Market Square veut remplacer la toile de deux auvents rétractables, un de chaque côté de l’entrée. L’équipe doit pouvoir travailler sur toute la longueur des rouleaux. Mesurez chacun d’eux et l’espace qui les sépare au-dessus de la porte. Indiquez où l’on pourra rouler les anciennes toiles sans encombrer l’entrée.",
                ),
                "package": "facade-platforms",
            },
            {
                "title": ("Test-fitting the crown of a stage arch in Stratford", "Un essai d’assemblage au sommet d’une arche de théâtre à Stratford"),
                "body": (
                    "A theatre carpenter needs to test-fit a painted wooden keystone on a freestanding arch before the set leaves the scene shop. Mark the arch height and the positions of its rear braces on a floor sketch. Include the pickup time and show the path the two halves of the arch will take to the loading door.",
                    "Dans un atelier de décors, une menuisière doit vérifier l’ajustement d’une clé de voûte en bois peint au sommet d’une arche autoportante avant son départ. Notez la hauteur de l’arche et la position des étais arrière sur un croquis. Précisez l’heure d’enlèvement et le trajet des deux moitiés de l’arche jusqu’à la porte de chargement.",
                ),
                "package": "interior-tower",
            },
        ),
        "checklist": (
            ("Give the height and length of each awning roller, or the height of the arch at its centre.", "Indiquez la hauteur et la longueur de chaque rouleau d’auvent, ou la hauteur de l’arche en son centre."),
            ("Mark the shop entrance or the set pickup route on a sketch, with the narrowest clear width.", "Sur un croquis, indiquez l’entrée du commerce ou le trajet de sortie du décor et la largeur libre au point le plus étroit."),
            ("List the time the shop opens or the set truck arrives and when the scaffold can be removed.", "Précisez l’heure d’ouverture du commerce ou l’heure d’arrivée du camion de décors, ainsi que la plage prévue pour le démontage de l’échafaudage."),
        ),
        "resource": {
            "title": ("Stratford street permit requests", "Demandes de permis d’occupation de la rue à Stratford (en anglais)"),
            "body": (
                "Stratford’s Engineering page has a Street Permit Requests section for temporary use of a City sidewalk, boulevard or road without disturbing the ground. If materials or equipment will occupy the sidewalk outside the shop, that section links to the application.",
                "La section « Street Permit Requests » de la page du service du génie porte sur l’occupation temporaire d’un trottoir, d’une bande de terrain municipale en bordure de rue ou de la chaussée, sans travaux dans le sol. Vous y trouverez le formulaire si des matériaux ou du matériel doivent occuper le trottoir devant le commerce.",
            ),
            "url": (STRATFORD_PERMIT, STRATFORD_PERMIT),
        },
    },
}
