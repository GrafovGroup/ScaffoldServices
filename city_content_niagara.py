"""Bilingual commercial scaffold planning guides for Niagara Region."""

ST_CATHARINES_MAP = "https://www.stcatharines.ca/planning-and-development/civic-maps-system/"
NIAGARA_ROAD_PERMITS = (
    "https://www.niagararegion.ca/business-and-development/"
    "planning-and-development/permits/regional-road-permits/"
)
NIAGARA_PERMITS = "https://niagarafalls.ca/roads-parking-and-transportation/road-permits/road-occupancy-permits/"
WELLAND_PERMITS = "https://www.welland.ca/for-wellanders/permits-and-licences/road-occupancy-permits/"

NIAGARA_GUIDES = {
    "st-catharines": {
        "city": "St. Catharines",
        "title": ("Commercial Scaffold Rental & Installation in St. Catharines",
                  "Location d’échafaudages commerciaux avec montage à St. Catharines"),
        "compact_french_heading": True,
        "description": (
            "Scope scaffold access for exterior shutters in Port Dalhousie or a theatre screen in downtown St. Catharines. Request a quote with your project details.",
            "Planifiez l’accès aux volets d’un commerce à Port Dalhousie ou à un écran de salle de spectacle au centre-ville de St. Catharines. Demandez une soumission.",
        ),
        "intro": (
            "A contractor replacing hardware often needs access to a few precise points. For a St. Catharines quote, show those points in the context of the whole shopfront or room, including the space needed to move shutters, screens or other fittings.",
            "Pour remplacer de la quincaillerie, un entrepreneur doit souvent atteindre quelques points précis. Pour une soumission à St. Catharines, situez-les sur une vue d’ensemble de la devanture ou de la salle, en montrant l’espace nécessaire pour manipuler les volets, les écrans ou les autres éléments visés.",
        ),
        "asset": "storefront",
        "examples": (
            {
                "title": ("Upper shutters on a Port Dalhousie shop", "Volets à l’étage d’une boutique de Port Dalhousie"),
                "body": (
                    "A carpenter is repairing the shutter hinges on three upper windows. The shutters swing outward, and a canopy projects below the middle pair. A side photo with the shutters open shows their reach and how far the canopy extends from the wall.",
                    "Un menuisier répare les charnières des volets de trois fenêtres à l’étage. Les volets s’ouvrent vers l’extérieur et un auvent surplombe la vitrine du milieu au rez-de-chaussée. Une photo de côté, volets ouverts, permet de voir leur débattement et la saillie de l’auvent.",
                ),
                "package": "facade-platforms",
            },
            {
                "title": ("A projection screen in a downtown performance space", "Un écran de projection dans une salle de spectacle du centre-ville"),
                "body": (
                    "An audiovisual technician needs to service the mechanism at one end of a retractable screen above a small stage. The venue has a rehearsal booked that evening. A stage plan can show the service end, the route from the loading door and the time the stage must be clear.",
                    "Un technicien audiovisuel doit entretenir le mécanisme à une extrémité d’un écran escamotable situé au-dessus d’une petite scène. Une répétition est prévue le soir même. Sur le plan de scène, indiquez le côté du mécanisme, le trajet depuis la porte de livraison et l’heure à laquelle la scène doit être dégagée.",
                ),
                "package": "interior-tower",
            },
        ),
        "checklist": (
            ("Mark the hinges or service end that the trade must reach.", "Indiquez les charnières ou le côté du mécanisme auquel l’équipe doit accéder."),
            ("Include a side view of the open shutters or the retracted screen.", "Joignez une vue de côté des volets ouverts ou de l’écran relevé."),
            ("Identify the delivery door and the deadline for clearing the shopfront or stage.", "Précisez la porte de livraison et l’heure limite pour dégager la devanture ou la scène."),
        ),
        "resource": {
            "title": ("St. Catharines property and road maps", "Cartes des propriétés et des rues de St. Catharines (en anglais)"),
            "body": (
                "The City’s CIVIC Maps shows the road network and mapped property lines. Use it to locate the frontage when describing which part of the proposed setup approaches public land.",
                "L’outil cartographique CIVIC Maps de la Ville présente le réseau routier et le tracé des limites de propriété. Repérez-y la façade pour préciser quelle partie de l’installation prévue se rapproche du domaine public.",
            ),
            "url": (ST_CATHARINES_MAP, ST_CATHARINES_MAP),
        },
        "additional_resources": (
            {
                "title": ("Niagara Region permits for regional roads", "Permis de la région de Niagara pour les routes régionales (en anglais)"),
                "body": (
                    "For a site beside a regional road, Niagara Region lists its construction encroachment permit and the documents applicants need for work on the regional right-of-way.",
                    "Pour un chantier en bordure d’une route régionale, la région de Niagara présente son permis d’empiètement pour travaux et les documents à fournir pour intervenir sur son emprise.",
                ),
                "url": (NIAGARA_ROAD_PERMITS, NIAGARA_ROAD_PERMITS),
            },
        ),
    },
    "niagara-falls": {
        "city": "Niagara Falls",
        "title": ("Commercial Scaffold Rental & Installation in Niagara Falls",
                  "Location d’échafaudages commerciaux avec montage à Niagara Falls"),
        "compact_french_heading": True,
        "description": (
            "Plan access for a Fallsview ballroom repair or exterior trim on a Lundy’s Lane motel. Request a Niagara Falls scaffold quote around guest bookings.",
            "Prévoyez l’accès à une salle de réception à Fallsview ou à une façade de motel sur Lundy’s Lane. Demandez une soumission à Niagara Falls.",
        ),
        "intro": (
            "A room marked vacant on a hotel calendar may still be full of tables, or its parking space may still be in use. For a Niagara Falls rental, give the time the space will actually be clear and when staff need it back to prepare for guests.",
            "Une salle libre dans le calendrier d’un hôtel peut encore être pleine de tables, et une place de stationnement devant une chambre libre peut rester occupée. Pour une location à Niagara Falls, indiquez quand les lieux seront dégagés et quand le personnel en aura besoin pour accueillir la clientèle.",
        ),
        "asset": "interior",
        "examples": (
            {
                "title": ("A ballroom divider in Fallsview", "Une cloison mobile dans une salle de réception à Fallsview"),
                "body": (
                    "A hotel’s partition contractor needs to reach the end of a ceiling track where a ballroom divider folds away. The banquet crew can clear the floor once breakfast service ends. Mark the end of the track on the room plan and give the time tables must go back for the evening reception.",
                    "Un spécialiste des cloisons mobiles doit atteindre l’extrémité du rail au plafond où se replie la cloison d’une salle de réception. L’équipe des banquets peut dégager le plancher après le déjeuner. Marquez le bout du rail sur le plan de la salle et précisez quand il faudra remettre les tables pour la réception du soir.",
                ),
                "package": "interior-tower",
            },
            {
                "title": ("Repainting motel trim along Lundy’s Lane", "Peinture des boiseries d’un motel sur Lundy’s Lane"),
                "body": (
                    "A painter is refinishing the trim above a row of motel room windows. Guests park directly below them, and the manager can reserve only a few spaces at once. Number the windows and the corresponding parking spaces so the quote can cover the work in stages.",
                    "Un peintre refait la finition des boiseries au-dessus d’une rangée de fenêtres de chambres. La clientèle stationne juste en dessous, et la direction ne peut réserver que quelques places à la fois. Numérotez les fenêtres et les places correspondantes pour faire chiffrer les travaux par étapes.",
                ),
                "package": "facade-platforms",
            },
        ),
        "checklist": (
            ("Identify the work position on a room plan or number the windows on a façade photo.", "Indiquez le poste de travail sur un plan de salle ou numérotez les fenêtres sur une photo de la façade."),
            ("List the furnishings or parking spaces the property can clear for each setup.", "Précisez quels meubles pourront être déplacés ou quelles places pourront être libérées à chaque étape."),
            ("Include the handover time for housekeeping, banquet staff or arriving guests.", "Indiquez quand les lieux doivent être rendus au personnel d’entretien, à l’équipe des banquets ou aux clients qui arrivent."),
        ),
        "resource": {
            "title": ("Niagara Falls road occupancy permits", "Permis d’occupation de la voie publique à Niagara Falls (en anglais)"),
            "body": (
                "The city’s guide explains how to check who manages the road beside a property. It links to the street index and directs applicants to Niagara Region or the Niagara Parks Commission for roads under their authority.",
                "Le guide municipal aide à déterminer qui gère la voie bordant l’immeuble. Il donne accès au répertoire des rues et renvoie à la Région de Niagara ou à la Commission des parcs du Niagara pour les voies relevant de leur compétence.",
            ),
            "url": (NIAGARA_PERMITS, NIAGARA_PERMITS),
        },
    },
    "welland": {
        "city": "Welland",
        "title": ("Commercial scaffolding in Welland", "Échafaudages commerciaux à Welland"),
        "description": (
            "Plan scaffold access for a downtown Welland mural survey or a boat rack beside the recreational canal. See what details to send for a quote.",
            "Prévoyez l’accès par échafaudage à une murale du centre-ville de Welland ou à un râtelier à bateaux près du canal récréatif, puis demandez une soumission.",
        ),
        "intro": (
            "A mural on a side wall and a boat rack in a narrow workshop both call for a view along the work area. Show where the work starts, where it ends and how your trade will reach it.",
            "Qu’il s’agisse d’une murale sur un mur latéral ou d’un râtelier à bateaux dans un atelier étroit, une photo prise dans le sens de la longueur aide à situer les travaux. Indiquez les deux extrémités et la voie d’accès.",
        ),
        "asset": "facade",
        "examples": (
            {
                "title": ("A mural survey near East Main Street", "Examen d’une murale près de la rue East Main"),
                "body": (
                    "A downtown shop owner wants a conservator to examine peeling paint along the top of a privately commissioned mural. The mural spans a level courtyard and a section above two steps. Mark that change in level on a wide photo and show which parts need close inspection.",
                    "Le propriétaire d’une boutique du centre-ville souhaite faire examiner par une restauratrice la peinture qui s’écaille dans le haut d’une murale qu’il a commandée. La murale longe une cour de plain-pied, puis surplombe deux marches. Sur une photo d’ensemble, indiquez ce dénivelé et les parties à examiner de près.",
                ),
                "package": "facade-platforms",
            },
            {
                "title": ("An upper boat rack near the recreational canal", "Un râtelier en hauteur près du canal récréatif"),
                "body": (
                    "A rowing outfitter needs a fabricator to measure the upper brackets on a rack for racing shells. The rack can be emptied, but long boats still pass through the same door for repairs. Give the height of the brackets and the hours when the boat-handling aisle can be cleared.",
                    "Un fournisseur de matériel d’aviron fait mesurer les supports supérieurs d’un râtelier pour des embarcations de course. Le râtelier peut être vidé, mais les bateaux à réparer passent toujours par la même porte. Précisez la hauteur des supports et les heures où l’allée de manutention pourra être libérée.",
                ),
                "package": "interior-tower",
            },
        ),
        "checklist": (
            ("Mark the whole work area on a photo, including changes in floor or ground level.", "Sur une photo, délimitez toute la zone visée et indiquez les dénivellations du sol ou du plancher."),
            ("Give the highest point to inspect or measure, using the surface directly below it.", "Donnez la hauteur du point à examiner ou à mesurer à partir de la surface située directement en dessous."),
            ("Identify the courtyard gate or workshop aisle that other users still need.", "Indiquez le portail de la cour ou l’allée de l’atelier qui doit rester accessible aux autres usagers."),
        ),
        "resource": {
            "title": ("Welland road occupancy permits", "Permis d’occupation de la voie publique à Welland (en anglais)"),
            "body": (
                "Welland’s guide covers placing construction materials within the City’s right-of-way. It also explains that Niagara Region may be involved, depending on the road.",
                "Le guide de Welland traite du dépôt de matériaux de construction sur l’emprise municipale. Il précise aussi qu’un permis de la région de Niagara peut être nécessaire selon la route.",
            ),
            "url": (WELLAND_PERMITS, WELLAND_PERMITS),
        },
    },
}
