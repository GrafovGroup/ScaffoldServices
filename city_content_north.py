"""Bilingual commercial scaffold planning guides for northern Ontario."""

SUDBURY_PERMITS = (
    "https://www.greatersudbury.ca/live/transportation-parking-and-roads/traffic-interruptions-or-road-closures/",
    "https://www.grandsudbury.ca/vivre/transport-stationnement-et-routes/"
    "perturbation-de-la-circulation-vehiculaire-et-fermeture-routiere/",
)
THUNDER_BAY_CLOSURES = "https://www.thunderbay.ca/growth/build-thunder-bay-your-one-stop-development-shop"
SAULT_STE_MARIE_ROAD_BYLAW = "https://saultstemarie.ca/wp-content/uploads/2024/09/2020-70-Road-Cuts.pdf"
NORTH_BAY_PERMITS = "https://northbay.ca/city-services/streets-sidewalks/road-sidewalk-permits/"
TIMMINS_PERMIT = "https://www.timmins.ca/doing_business/street_occupancy_permits"

NORTHERN_GUIDES = {
    "greater-sudbury": {
        "city": "Greater Sudbury",
        "city_fr": "Grand Sudbury",
        "slug_fr": "grand-sudbury",
        "in_city_fr": "dans le Grand Sudbury",
        "title": ("Commercial Scaffold Rental & Installation in Greater Sudbury",
                  "Location d’échafaudages commerciaux avec montage dans le Grand Sudbury"),
        "compact_french_heading": True,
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
        "title": ("Commercial Scaffold Rental & Installation in Thunder Bay",
                  "Location d’échafaudages commerciaux avec montage à Thunder Bay"),
        "compact_french_heading": True,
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
    "sault-ste-marie": {
        "city": "Sault Ste. Marie",
        "title": ("Commercial scaffolding in Sault Ste. Marie", "Échafaudages commerciaux à Sault Ste. Marie"),
        "description": (
            "Plan scaffold access for a Queen Street East marquee or an indoor batting cage in Steelton. Request a Sault Ste. Marie quote around venue bookings.",
            "Prévoyez l’accès à une marquise rue Queen Est ou à une cage d’entraînement au baseball à Steelton. Demandez une soumission à Sault Ste. Marie.",
        ),
        "intro": (
            "For an entertainment or sports venue in Sault Ste. Marie, show the work area as it will look when the crew arrives. A queue may form beneath a marquee, while a screen of retracted netting can still occupy part of a training lane.",
            "Pour un lieu de spectacle ou de sport à Sault Ste. Marie, montrez la zone de travail telle qu’elle sera à l’arrivée de l’équipe. Une file d’attente peut se former sous une marquise et un filet replié peut encore occuper une partie d’un couloir d’entraînement.",
        ),
        "asset": "storefront",
        "examples": (
            {
                "title": ("Letter tracks on a Queen Street East marquee", "Rails de lettres sur une marquise de la rue Queen Est"),
                "body": (
                    "A sign contractor is replacing the channels that hold changeable letters along the front edge of a cinema marquee. The ticket window is set well back under the canopy. Show the distance from the window to the marquee face and where the evening ticket line starts.",
                    "Un enseigniste remplace les rails qui retiennent les lettres amovibles sur la face avant d’une marquise de cinéma. La billetterie est en retrait sous la marquise. Montrez la distance entre le guichet et la face à réparer ainsi que le point de départ de la file pour les séances du soir.",
                ),
                "package": "sign-band",
            },
            {
                "title": ("A ceiling camera over a Steelton batting cage", "Une caméra au-dessus d’une cage d’entraînement au baseball à Steelton"),
                "body": (
                    "An installer needs to reach a ball-tracking camera above a practice lane. The net retracts toward the pitching end and hangs in a bundle that takes up floor space. Photograph the lane with the net gathered, mark the camera position and give the time of the next team booking.",
                    "Un installateur doit atteindre une caméra qui suit la trajectoire des balles au-dessus d’un couloir d’entraînement. Le filet se replie du côté du lanceur et, une fois regroupé, empiète sur l’espace disponible. Photographiez le couloir avec le filet replié, indiquez la position de la caméra et précisez l’heure du prochain entraînement réservé.",
                ),
                "package": "interior-tower",
            },
        ),
        "checklist": (
            ("Show the marquee projection or the room left by the gathered net.", "Montrez la saillie de la marquise ou l’espace qui reste une fois le filet replié."),
            ("Mark the edge of the sign or the camera position and its height above the floor or sidewalk.", "Indiquez le bord de l’enseigne ou l’emplacement de la caméra, puis la hauteur par rapport au trottoir ou au plancher."),
            ("Include setup and removal time before the next ticket sale or team booking.", "Indiquez le temps disponible pour le montage et le démontage avant l’ouverture de la billetterie ou le prochain entraînement."),
        ),
        "resource": {
            "title": ("Sault Ste. Marie road occupancy bylaw (PDF)", "Règlement de Sault Ste. Marie sur l’occupation de la voie publique (PDF en anglais)"),
            "body": (
                "The city’s bylaw describes the particulars of a proposed road occupancy, including its start date and duration. When a project reaches the public right-of-way, show the area it would occupy and for how long.",
                "Le règlement municipal décrit les renseignements à fournir sur l’occupation prévue de la voie publique, dont la date de début et la durée. Si le chantier déborde sur l’emprise publique, indiquez l’espace qui serait occupé et pour combien de temps.",
            ),
            "url": (SAULT_STE_MARIE_ROAD_BYLAW, SAULT_STE_MARIE_ROAD_BYLAW),
        },
    },
    "north-bay": {
        "city": "North Bay",
        "title": ("Commercial scaffolding in North Bay", "Échafaudages commerciaux à North Bay"),
        "description": (
            "Explore scaffold access for a carved stone on Main Street West or a film-studio paint repair in North Bay. Prepare a quote around your site and dates.",
            "Prévoyez un échafaudage pour une pierre sculptée de la rue Main Ouest ou une retouche de peinture dans un studio de tournage à North Bay. Demandez une soumission.",
        ),
        "intro": (
            "On a North Bay storefront or film set, a projecting entrance or a curved backdrop can keep the crew back from the work. Include a side view and a measurement from the nearest usable floor space to the surface your trade needs to reach.",
            "Devant un commerce ou dans un studio de North Bay, une entrée en saillie ou un décor incurvé peut éloigner l’équipe de son point de travail. Joignez une vue de côté et mesurez la distance entre l’espace dégagé au sol et la surface à atteindre.",
        ),
        "asset": "masonry-access",
        "examples": (
            {
                "title": ("Mortar around a date stone on Main Street West", "Joints autour d’une pierre millésimée sur la rue Main Ouest"),
                "body": (
                    "A mason plans to repoint the joints around a carved date stone above a shop entrance. The doorway projects beyond the wall, and the next shop shares its front step. Send the dimensions of the stone, a side view of the doorway and the neighbouring tenant’s opening hours.",
                    "Un maçon doit refaire les joints autour d’une pierre portant une année gravée, au-dessus de l’entrée d’un commerce. L’entrée est en saillie et la marche dessert aussi la boutique voisine. Fournissez les dimensions de la pierre, une vue latérale de l’entrée et les heures d’ouverture de la boutique voisine.",
                ),
                "package": "masonry-repointing",
            },
            {
                "title": ("A blue-screen touch-up in a North Bay film studio", "Retouche d’un fond bleu dans un studio de tournage à North Bay"),
                "body": (
                    "A scenic painter needs to touch up a high patch on a studio’s blue wall before the next shoot. The wall curves into the floor, leaving the flat working surface set back from the patch. A section sketch can show that distance, the patch height and the floor space the set crew can clear.",
                    "Avant le prochain tournage, un peintre-décorateur doit retoucher une zone en hauteur sur le fond bleu d’un studio. Le raccord arrondi entre le mur et le plancher éloigne la surface plane de la zone à peindre. Un croquis en coupe peut montrer cette distance, la hauteur de la retouche et l’espace que l’équipe de plateau peut dégager au sol.",
                ),
                "package": "interior-tower",
            },
        ),
        "checklist": (
            ("Show the work height and the distance back to an unobstructed, level surface.", "Indiquez la hauteur des travaux et la distance jusqu’à une surface plane et dégagée."),
            ("Mark the carved area or paint repair on a close-up and an overall photo.", "Situez la pierre sculptée ou la retouche de peinture sur une photo de près et une vue d’ensemble."),
            ("Give the next shop opening or studio call time that sets the removal deadline.", "Précisez l’heure de réouverture du commerce ou de convocation de l’équipe de tournage avant laquelle le matériel doit être enlevé."),
        ),
        "resource": {
            "title": ("North Bay road and sidewalk permits", "Permis de voirie et de trottoir à North Bay (en anglais)"),
            "body": (
                "North Bay’s permit guide distinguishes work that obstructs a sidewalk or parking space from a temporary closure. It links to both the street work and construction closure applications.",
                "Le guide de North Bay distingue les travaux qui entravent un trottoir ou une place de stationnement des fermetures temporaires. On y trouve les formulaires de demande pour les travaux de voirie et pour les fermetures liées à un chantier.",
            ),
            "url": (NORTH_BAY_PERMITS, NORTH_BAY_PERMITS),
        },
    },
    "timmins": {
        "city": "Timmins",
        "title": ("Commercial scaffolding in Timmins", "Échafaudages commerciaux à Timmins"),
        "description": (
            "Plan scaffold access for a rotating barber pole on Third Avenue or a hockey jersey display in South Porcupine. Request a Timmins quote for your site.",
            "Prévoyez un accès à l’enseigne d’un barbier du centre-ville ou à une vitrine de hockey à South Porcupine. Demandez une soumission à Timmins.",
        ),
        "intro": (
            "For a Timmins scaffold rental, show the part your trade needs to remove and the space it takes up when it moves. A barber pole may need room above its bracket, while the glass door on a wall display can swing out over a counter.",
            "Pour une location d’échafaudage à Timmins, montrez la pièce à retirer et le dégagement nécessaire. Le cylindre d’une enseigne de barbier peut avoir besoin d’espace au-dessus du support. La porte vitrée d’une vitrine murale peut s’ouvrir au-dessus d’un comptoir.",
        ),
        "asset": "storefront",
        "examples": (
            {
                "title": ("A rotating barber pole on Third Avenue", "L’enseigne tournante d’un barbier du centre-ville"),
                "body": (
                    "A sign technician needs to lift the striped cylinder out of its wall bracket at a downtown barbershop. The shop cornice sits just above the cap of the pole. A side photo with the gap marked lets the technician explain how much space the job needs. Include the hours when customers use the doorway below.",
                    "Sur Third Avenue, un technicien en enseignes doit soulever le cylindre rayé pour le sortir de son support mural. La corniche de la devanture se trouve juste au-dessus du capuchon. Sur une photo de côté, indiquez le dégagement entre les deux. Précisez aussi les heures où la clientèle emprunte la porte en dessous.",
                ),
                "package": "sign-band",
            },
            {
                "title": ("A goalie jersey above a South Porcupine skate counter", "Un maillot de gardien au-dessus d’un comptoir d’affûtage à South Porcupine"),
                "body": (
                    "A skate shop on Bruce Avenue is having a framer replace the backing in a high display case. The hinged glass front opens over a fixed skate-sharpening counter. Show which side has the hinges, the width of the glass door and when the counter is free between team pickups.",
                    "Dans un magasin de patins de l’avenue Bruce, un encadreur doit remplacer le fond d’une vitrine murale installée en hauteur. Sa porte vitrée s’ouvre au-dessus du comptoir d’affûtage fixe. Montrez de quel côté se trouvent les charnières, mesurez la largeur de la porte et précisez quand le comptoir se libère entre les collectes de patins des équipes.",
                ),
                "package": "interior-tower",
            },
        ),
        "checklist": (
            ("Identify the storefront and the door where scaffold components can arrive.", "Indiquez la devanture visée et la porte par laquelle le matériel d’échafaudage peut entrer."),
            ("Mark the gap above the pole or the space needed to open the display case.", "Montrez le dégagement au-dessus de l’enseigne ou l’espace nécessaire pour ouvrir la vitrine."),
            ("Give the shop’s first booked haircut or skate pickup after the work.", "Précisez l’heure du premier rendez-vous de coiffure ou de la première collecte de patins après les travaux."),
        ),
        "resource": {
            "title": ("Timmins street occupancy permits", "Permis d’occupation de la voie publique à Timmins (en anglais)"),
            "body": (
                "The City’s permit guide specifically covers building maintenance carried out from a sidewalk. If the sign work would use municipal space, identify that stretch of sidewalk in the quote request. The guide links to the Public Works application.",
                "Le guide municipal traite expressément de l’entretien d’un bâtiment depuis le trottoir. Si les travaux d’enseigne empiètent sur le domaine public, indiquez la portion du trottoir visée dans votre demande de soumission. Le guide donne accès au formulaire des travaux publics.",
            ),
            "url": (TIMMINS_PERMIT, TIMMINS_PERMIT),
        },
    },
}
