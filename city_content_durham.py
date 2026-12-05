"""Bilingual scaffold planning guides for Durham municipalities."""

PICKERING_PERMIT = (
    "https://www.pickering.ca/property-roads-safety/parking-roads-and-driveways/"
    "road-occupancy-permits/"
)
AJAX_PERMIT = "https://ajax.ca/life-in-ajax/town-services/roads/"
WHITBY_PERMIT = "https://www.whitby.ca/services-and-payments/parking-roads-and-transportation/road-permits/"
CLARINGTON_PERMIT = "https://www.clarington.net/community-and-people/roads-and-transportation/occupying-our-roadway/"


DURHAM_GUIDES = {
    "pickering": {
        "city": "Pickering",
        "title": ("Commercial scaffolding in Pickering", "Échafaudages commerciaux à Pickering"),
        "description": (
            "Plan scaffold access for a Nautical Village gable or a loading-bay light in Brock Industrial. Request a Pickering quote around site access and deliveries.",
            "Prévoyez l’accès à un pignon de Nautical Village ou à un feu de quai dans le secteur industriel Brock. Demandez une soumission à Pickering.",
        ),
        "intro": (
            "An empty space in a photo may fill up when the next boat or trailer arrives. For a Pickering rental, tell us what normally occupies the space below the work, who can clear it and how long it can stay free.",
            "Un espace libre sur une photo peut être occupé dès l’arrivée du prochain bateau ou de la prochaine remorque. Pour une location à Pickering, indiquez ce qui se trouve normalement sous les travaux, qui peut dégager les lieux et pour combien de temps.",
        ),
        "asset": "facade",
        "examples": (
            {
                "title": ("Repainting a sail loft gable in Nautical Village", "Peinture du pignon d’une voilerie à Nautical Village"),
                "body": (
                    "A painter is refinishing the siding around two high louvres on a sail loft. During the week, dinghies on wheeled cradles stand along that wall. Mark the full run of siding and show how much ground will be clear after the boats move to their launch spot.",
                    "Un peintre refait la finition du parement autour de deux grilles d’aération dans le haut du pignon d’une voilerie. En semaine, des dériveurs sur des bers roulants sont rangés le long du mur. Indiquez la longueur du parement à traiter et l’espace qui sera libre au sol après le déplacement des bateaux vers la mise à l’eau.",
                ),
                "package": "facade-platforms",
            },
            {
                "title": ("An indoor dock signal in Brock Industrial", "Un feu de quai intérieur dans le secteur industriel Brock"),
                "body": (
                    "An electrician is replacing a signal light above a warehouse loading bay. When the sectional door is raised, its panels sit just below the light. Send photos with the door open and closed and give the interval between the last trailer leaving and the next one backing in.",
                    "Un électricien doit remplacer un feu de signalisation au-dessus d’un quai de chargement. Une fois la porte sectionnelle ouverte, ses panneaux se trouvent juste sous le feu. Envoyez des photos de la porte ouverte et fermée, puis précisez le temps qui sépare le départ d’une remorque de l’arrivée de la suivante.",
                ),
                "package": "interior-tower",
            },
        ),
        "checklist": (
            ("Show the ground or floor directly below the work before and after movable equipment is cleared.", "Montrez le sol ou le plancher sous les travaux avant et après le déplacement du matériel mobile."),
            ("Give the length of siding to reach or the height of the dock signal.", "Précisez la longueur du parement à traiter ou la hauteur du feu de quai."),
            ("Confirm how long the boat storage area or loading bay can remain empty.", "Confirmez combien de temps l’aire de rangement des bateaux ou le quai pourra rester libre."),
        ),
        "resource": {
            "title": ("Pickering road occupancy permits", "Permis d’occupation de la voie publique à Pickering (en anglais)"),
            "body": (
                "Pickering lists sidewalk obstructions affecting pedestrians among the activities covered by its road occupancy process. Consult the guide if a proposed setup would extend from private property into the public walkway.",
                "Pickering inclut les entraves à la circulation piétonne sur un trottoir dans sa démarche d’occupation de la voie publique. Consultez le guide si l’installation prévue doit déborder du terrain privé sur le trottoir.",
            ),
            "url": (PICKERING_PERMIT, PICKERING_PERMIT),
        },
    },
    "ajax": {
        "city": "Ajax",
        "title": ("Commercial scaffolding in Ajax", "Échafaudages commerciaux à Ajax"),
        "description": (
            "Scope scaffold access to a brick carriage arch in Pickering Village or a showroom window off Harwood Avenue. Request a quote for your Ajax project.",
            "Planifiez l’accès à une arche de briques à Pickering Village ou à une vitrine près de l’avenue Harwood. Demandez une soumission pour votre chantier à Ajax.",
        ),
        "intro": (
            "Measuring an opening means different things to a mason and a glazier. For a brick arch in Ajax, the mason may need the height at the crown and at each side. For glazing, the route from the delivery truck to the window matters as much as the pane size.",
            "Les mesures d’une ouverture dépendent des travaux à réaliser. Pour une arche de briques à Ajax, le maçon peut avoir besoin de la hauteur au sommet et sur les côtés. Pour du vitrage, le trajet du camion à la fenêtre compte autant que les dimensions de la vitre.",
        ),
        "asset": "masonry-access",
        "examples": (
            {
                "title": ("Brick joints over a carriage passage in Pickering Village", "Joints de briques au-dessus d’un passage cocher à Pickering Village"),
                "body": (
                    "A baker in Ajax’s Pickering Village receives flour through an arched passage into a rear court. A mason is pricing the joints where the brickwork curves over the opening. Outline those joints on a photo and give the hours the flour carts pass through.",
                    "Une boulangerie de Pickering Village, à Ajax, reçoit sa farine dans une cour arrière accessible par un passage voûté. Un maçon doit chiffrer le rejointoiement de l’arche sur toute sa courbe. Tracez les joints à refaire sur une photo et précisez les heures de passage des chariots de farine.",
                ),
                "package": "masonry-repointing",
            },
            {
                "title": ("A tall showroom pane off Harwood Avenue", "Une grande vitre de salle d’exposition près de l’avenue Harwood"),
                "body": (
                    "A glazier needs exterior scaffold access beside a showroom entrance. The replacement pane is stored inside, and its crate is too long to turn in the vestibule. Mark the side doors the glazier can use to bring the glass out and where the crate can stand beside the work area.",
                    "Un vitrier a besoin d’un échafaudage extérieur près de l’entrée d’une salle d’exposition. La vitre de remplacement est entreposée à l’intérieur et sa caisse est trop longue pour tourner dans le vestibule. Indiquez par quelles portes latérales le vitrier pourra sortir le verre et où il pourra déposer la caisse près du chantier.",
                ),
                "package": "glazing-bay",
            },
        ),
        "checklist": (
            ("Mark the edges of the repair and note the height at each end and at the highest point.", "Délimitez la réparation et notez la hauteur à chaque extrémité ainsi qu’au point le plus haut."),
            ("Trace the route used by delivery carts or the glass crate, including turns and doors.", "Tracez le trajet des chariots de livraison ou de la caisse de verre en indiquant les virages et les portes."),
            ("Give the delivery time and the earliest time the scaffold can be collected.", "Précisez l’heure de livraison et le moment à partir duquel l’échafaudage pourra être repris."),
        ),
        "resource": {
            "title": ("Ajax road occupancy permit guidance", "Démarche d’occupation de la voie publique à Ajax (en anglais)"),
            "body": (
                "The town’s road maintenance page lists partial and full sidewalk closures under road occupancy permits. Its permit section explains how to apply if a project would affect a municipal road or boulevard.",
                "La page d’Ajax sur la voirie traite des fermetures partielles ou complètes de trottoirs. La section sur l’occupation de la voie publique explique comment déposer une demande si le chantier touche une rue municipale ou sa bordure.",
            ),
            "url": (AJAX_PERMIT, AJAX_PERMIT),
        },
    },
    "whitby": {
        "city": "Whitby",
        "title": ("Commercial scaffolding in Whitby", "Échafaudages commerciaux à Whitby"),
        "description": (
            "Plan access to a two-faced sign in Brooklin or a ceiling fan in a Port Whitby sailing school. Request a scaffold quote with the work area and dates.",
            "Prévoyez l’accès à une enseigne à deux faces à Brooklin ou à un ventilateur dans une école de voile à Port Whitby. Demandez une soumission.",
        ),
        "intro": (
            "A front photo can hide the face of a sign that turns the corner or a rack directly under a ceiling fan. For a Whitby quote, include a second angle and identify the side from which your contractor needs to work.",
            "Une photo de face peut masquer le retour d’une enseigne à l’angle d’un bâtiment ou un support sous un ventilateur de plafond. Pour une soumission à Whitby, joignez une deuxième vue et précisez de quel côté l’entrepreneur doit intervenir.",
        ),
        "asset": "storefront",
        "examples": (
            {
                "title": ("A sign at a clipped storefront corner in Brooklin", "Une enseigne sur un pan coupé à Brooklin"),
                "body": (
                    "A sign maker is replacing panels on a Brooklin shop. One panel faces the street and the second follows the angled wall above the corner door. Give the width of each panel and show the angle between them so the estimator can allow for both working positions.",
                    "Un enseigniste remplace les panneaux d’une boutique de Brooklin. L’un donne sur la rue et l’autre suit le mur en biais au-dessus de la porte d’angle. Indiquez la largeur de chaque panneau et montrez l’angle entre les deux pour que l’estimation tienne compte des deux postes de travail.",
                ),
                "package": "sign-band",
            },
            {
                "title": ("A ceiling fan at a Port Whitby sailing school", "Un ventilateur de plafond dans une école de voile à Port Whitby"),
                "body": (
                    "A service technician needs to reach a fan above a teaching room used to store training sails. The sail carts can go outside during a class on the water, but the wall-mounted storage arms stay in place. Show how far the arms project into the room and when the sails are due back.",
                    "Un technicien doit atteindre un ventilateur dans une salle de cours où l’on range aussi les voiles d’entraînement. Les chariots de voiles peuvent sortir pendant un cours sur l’eau, mais les bras des supports muraux restent en place. Indiquez de combien ils avancent dans la salle et à quelle heure les voiles doivent rentrer.",
                ),
                "package": "interior-tower",
            },
        ),
        "checklist": (
            ("Photograph the work from two angles and label the sign panels or fan.", "Photographiez les travaux sous deux angles et identifiez les panneaux d’enseigne ou le ventilateur."),
            ("Measure any corner setback or projecting storage arm below the working position.", "Mesurez le retrait du pan coupé ou la saillie des supports sous la zone de travail."),
            ("State when staff can clear the space and when equipment or customers return.", "Précisez quand le personnel pourra dégager les lieux et à quelle heure le matériel ou la clientèle sera de retour."),
        ),
        "resource": {
            "title": ("Whitby road permits", "Permis de voirie à Whitby (en anglais)"),
            "body": (
                "Whitby’s road permits page describes construction that blocks a traffic lane with equipment or materials. Consult its road occupancy section if unloading or staging would extend into a lane.",
                "La page de Whitby sur les permis de voirie traite notamment des travaux où le matériel ou les matériaux bloquent une voie de circulation. Consultez la section sur l’occupation de la voie publique si le déchargement ou l’entreposage doit empiéter sur une voie.",
            ),
            "url": (WHITBY_PERMIT, WHITBY_PERMIT),
        },
    },
    "clarington": {
        "city": "Clarington",
        "title": ("Commercial scaffolding in Clarington", "Échafaudages commerciaux à Clarington"),
        "description": (
            "Request scaffold access for service-bay brickwork in Newcastle or a garment conveyor in Bowmanville. See what to include in a Clarington quote request.",
            "Demandez un échafaudage pour la maçonnerie d’un garage à Newcastle ou un convoyeur à vêtements à Bowmanville. Préparez votre soumission à Clarington.",
        ),
        "intro": (
            "A Newcastle garage may be able to close one service bay while a Bowmanville cleaner can only stop its whole line after hours. Tell us which part of your operation can pause and what needs to stay available through setup and removal.",
            "Un garage de Newcastle peut parfois fermer une seule baie de service, tandis qu’un nettoyeur de Bowmanville doit attendre la fermeture pour arrêter son convoyeur. Précisez quelle partie de vos activités peut être suspendue et ce qui doit rester accessible pendant le montage et le démontage.",
        ),
        "asset": "masonry-access",
        "examples": (
            {
                "title": ("Brick piers at a Newcastle service garage", "Piliers de brique d’un garage à Newcastle"),
                "body": (
                    "A mason is repointing the sides of two brick piers between recessed overhead doors. Vehicles still need to enter through the end bay. A view from the forecourt shows the depth of each recess and which pier borders the active driveway.",
                    "Un maçon doit refaire les joints sur les côtés de deux piliers de brique entre des portes de garage en retrait. Les véhicules doivent continuer d’entrer par la dernière baie. Une photo prise depuis la cour avant montre la profondeur des retraits et le pilier qui borde l’accès utilisé.",
                ),
                "package": "masonry-repointing",
            },
            {
                "title": ("A garment conveyor at a Bowmanville cleaner", "Un convoyeur à vêtements chez un nettoyeur de Bowmanville"),
                "body": (
                    "A service technician needs to reach the overhead drive at one end of a garment conveyor. The owner can empty the rail, but the sorting counter below it stays in place. A photo of that end of the line and the counter depth help locate the available floor space.",
                    "Un technicien doit atteindre le mécanisme d’entraînement en hauteur à une extrémité du convoyeur à vêtements. Le propriétaire peut retirer les vêtements, mais le comptoir de tri reste en place. Une photo de cette extrémité et la profondeur du comptoir aident à situer l’espace libre au sol.",
                ),
                "package": "interior-tower",
            },
        ),
        "checklist": (
            ("Identify the community, street address and bay or end of the line involved.", "Précisez la localité, l’adresse et la baie ou l’extrémité du convoyeur visée."),
            ("Measure the depth of the doorway recess or the counter below the work.", "Mesurez la profondeur du retrait de la porte ou du comptoir sous la zone de travail."),
            ("Give the operating hours for the adjacent bay or the last garment collection.", "Indiquez les heures d’utilisation de la baie voisine ou l’heure de la dernière collecte de vêtements."),
        ),
        "resource": {
            "title": ("Clarington road occupancy permits", "Permis d’occupation de la voie publique à Clarington (en anglais)"),
            "body": (
                "Clarington’s guide covers temporary use of municipal roads, sidewalks and the adjoining public strip. For work involving more than one address, it asks applicants to identify every address where the right-of-way would be occupied.",
                "Le guide de Clarington couvre l’occupation temporaire des rues municipales, des trottoirs et de la bande de terrain publique en bordure de rue. Si plusieurs adresses sont concernées, la Municipalité demande de préciser chacune de celles où l’emprise sera occupée.",
            ),
            "url": (CLARINGTON_PERMIT, CLARINGTON_PERMIT),
        },
    },
}
