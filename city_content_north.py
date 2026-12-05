"""Bilingual commercial scaffold planning guides for northern Ontario."""

SUDBURY_PERMITS = (
    "https://www.greatersudbury.ca/live/transportation-parking-and-roads/traffic-interruptions-or-road-closures/",
    "https://www.grandsudbury.ca/vivre/transport-stationnement-et-routes/"
    "perturbation-de-la-circulation-vehiculaire-et-fermeture-routiere/",
)
THUNDER_BAY_CLOSURES = "https://www.thunderbay.ca/growth/build-thunder-bay-your-one-stop-development-shop"

NORTHERN_GUIDES = {
    "greater-sudbury": {
        "city": "Greater Sudbury",
        "city_fr": "Grand Sudbury",
        "slug_fr": "grand-sudbury",
        "in_city_fr": "dans le Grand Sudbury",
        "title": ("Commercial scaffolding in Greater Sudbury", "Échafaudages commerciaux dans le Grand Sudbury"),
        "description": (
            "Plan scaffold access for an overhead repair in a Lively workshop or gable repointing in Capreol. Request a Greater Sudbury quote for your site.",
            "Prévoyez l’accès à un atelier de Lively ou à un pignon à rejointoyer à Capreol. Demandez une soumission d’échafaudage dans le Grand Sudbury.",
        ),
        "intro": (
            "In Greater Sudbury, include the community and the receiving entrance when giving a project address. At a workshop in Lively that might be a service bay on Fielding Road. At a hall in Capreol it might be the yard beside the building.",
            "Dans le Grand Sudbury, précisez la localité et l’entrée de livraison avec l’adresse du chantier. Pour un atelier à Lively, il peut s’agir d’une porte de service sur le chemin Fielding. Pour une salle à Capreol, ce peut être la cour latérale.",
        ),
        "asset": "masonry-access",
        "examples": (
            {
                "title": ("An overhead hose reel in a Lively pump shop", "Un enrouleur de tuyau en hauteur dans un atelier de pompes à Lively"),
                "body": (
                    "A maintenance technician needs to reach a hose reel above a pump test bench. The shop can empty the bench for one shift, but the bench itself is anchored to the floor. Show the reel from the aisle, give its height and mark the clear floor space on either side of the bench.",
                    "Un technicien d’entretien doit atteindre un enrouleur de tuyau au-dessus d’un banc d’essai de pompes. L’atelier peut libérer le banc pour un quart de travail, mais celui-ci reste ancré au sol. Photographiez l’enrouleur depuis l’allée, précisez sa hauteur et indiquez l’espace libre de chaque côté du banc.",
                ),
                "package": "interior-tower",
            },
            {
                "title": ("Repointing a hall gable in Capreol", "Rejointoiement du pignon d’une salle à Capreol"),
                "body": (
                    "A mason is repairing brick joints high in the gable of a meeting hall. A porch roof projects below the centre of the repair, while the two ends face open ground. A side view showing the porch depth and a marked front view let the estimator assess how the mason could reach all three sections.",
                    "Un maçon répare les joints de briques dans le haut du pignon d’une salle de réunion. Le toit d’un porche s’avance sous la partie centrale des travaux, tandis que le terrain est dégagé aux deux extrémités. Une photo de profil montrant la profondeur du porche et une vue de face annotée permettent d’évaluer l’accès aux trois sections.",
                ),
                "package": "masonry-repointing",
            },
        ),
        "checklist": (
            ("Name the community, receiving entrance and person who can release the work area.", "Précisez la localité, l’entrée de livraison et la personne qui peut libérer la zone de travail."),
            ("Measure the height and the horizontal distance from clear ground to the item above.", "Mesurez la hauteur de l’élément à atteindre et sa distance horizontale par rapport à l’espace libre au sol."),
            ("Include a side view of the bench or porch and mark what will stay in place.", "Joignez une vue de profil du banc ou du porche et indiquez les éléments qui resteront en place."),
        ),
        "resource": {
            "title": ("Greater Sudbury road closures and occupancy permits", "Fermetures de rue et permis d’occupation routière du Grand Sudbury"),
            "body": (
                "The city explains the difference between closing a road to traffic and occupying part of a street, sidewalk or right-of-way. Show the part of the public space that your proposed work would use.",
                "La Ville distingue la fermeture complète d’une rue de l’occupation d’une partie d’une rue, d’un trottoir ou de l’emprise routière. Indiquez quelle partie de l’espace public serait utilisée pour votre chantier.",
            ),
            "url": SUDBURY_PERMITS,
        },
    },
    "thunder-bay": {
        "city": "Thunder Bay",
        "title": ("Commercial scaffolding in Thunder Bay", "Échafaudages commerciaux à Thunder Bay"),
        "description": (
            "Plan access for painted lettering on a Westfort wall or a projector in a Bay and Algoma screening room. Request a Thunder Bay scaffold quote.",
            "Planifiez l’accès à un lettrage mural à Westfort ou à un projecteur dans le quartier de Bay et Algoma. Demandez une soumission à Thunder Bay.",
        ),
        "intro": (
            "For a Thunder Bay project, take one photo from the trade’s working side. Lettering that is easy to see from across a street may face a narrow lane. A projector visible from the back row may hang well forward of the last level landing.",
            "Pour un chantier à Thunder Bay, prenez une photo du côté où l’entrepreneur devra travailler. Un lettrage bien visible depuis la rue peut donner sur une voie étroite. Un projecteur visible du dernier rang peut se trouver loin du dernier palier de niveau.",
        ),
        "asset": "facade",
        "examples": (
            {
                "title": ("Restoring painted lettering on a Westfort shop", "Restauration d’un lettrage peint sur un commerce de Westfort"),
                "body": (
                    "A sign painter is touching up a long painted name on the side wall of a Frederica Street shop. A neighbouring business uses the lane for waste collection. Mark the full length of the lettering on a photo and the lane width at the narrowest point, then give the regular collection day.",
                    "Une peintre en lettres retouche le nom peint en grandes lettres sur le mur latéral d’un commerce de la rue Frederica. Un voisin utilise la ruelle pour la collecte des déchets. Sur une photo, indiquez toute la longueur du lettrage et la largeur de la ruelle à son point le plus étroit, puis précisez le jour de collecte.",
                ),
                "package": "facade-platforms",
            },
            {
                "title": ("A projector in a Bay and Algoma screening room", "Un projecteur dans une salle de projection du quartier de Bay et Algoma"),
                "body": (
                    "An audiovisual technician is replacing a projector above the last row of fixed seats. The aisle slopes away from a level entrance landing. A side view and the distance from the landing to the projector help assess access before the venue sets its next screening time.",
                    "Un technicien en audiovisuel remplace un projecteur au-dessus de la dernière rangée de sièges fixes. L’allée descend à partir du palier d’entrée. Une photo de profil et la distance entre le palier et le projecteur aident à évaluer l’accès avant que la salle fixe l’heure de la prochaine projection.",
                ),
                "package": "interior-tower",
            },
        ),
        "checklist": (
            ("Show the approach from the lane or aisle and identify the closest clear, level area.", "Montrez l’approche depuis la ruelle ou l’allée et repérez l’espace dégagé et de niveau le plus proche."),
            ("Give both the height to reach and any horizontal gap to the wall or ceiling fixture.", "Indiquez la hauteur à atteindre et la distance horizontale jusqu’au mur ou à l’appareil au plafond."),
            ("Include collection times or scheduled screenings that limit the rental window.", "Précisez les heures de collecte ou de projection dont il faut tenir compte pour la location."),
        ),
        "resource": {
            "title": ("Build Thunder Bay construction closures", "Fermetures pour travaux à Thunder Bay (en anglais)"),
            "body": (
                "Build Thunder Bay has a section on street and sidewalk closures for construction. It explains where to request an application if your setup would need a temporary closure.",
                "Le portail Build Thunder Bay consacre une section aux fermetures de rues et de trottoirs pour des travaux. On y indique comment obtenir le formulaire si votre installation nécessite une fermeture temporaire.",
            ),
            "url": (THUNDER_BAY_CLOSURES, THUNDER_BAY_CLOSURES),
        },
    },
}
