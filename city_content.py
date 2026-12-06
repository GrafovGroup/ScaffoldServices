"""Bilingual copy for Ontario city pages. Project scenarios are illustrative."""
from city_content_central_east import CENTRAL_EAST_GUIDES
from city_content_durham import DURHAM_GUIDES
from city_content_halton import HALTON_GUIDES
from city_content_niagara import NIAGARA_GUIDES
from city_content_north import NORTHERN_GUIDES
from city_content_southwest import SOUTHWEST_GUIDES
from city_content_york_peel import YORK_PEEL_GUIDES

TORONTO_PERMIT = (
    "https://www.toronto.ca/services-payments/building-construction/"
    "infrastructure-city-construction/construction-standards-permits/"
    "construction-permits/street-occupation-permit/"
)
MISSISSAUGA_PERMIT = (
    "https://www.mississauga.ca/services-and-programs/transportation-and-streets/"
    "roads-and-sidewalks/apply-for-a-road-occupancy-permit/"
)
HAMILTON_PERMIT = (
    "https://www.hamilton.ca/home-neighbourhood/getting-around/"
    "driving-traffic/temporary-road-use-permits"
)

CITY_PAGES = {
    "toronto": {
        "city": "Toronto",
        "title": ("Commercial Scaffold Rental & Installation in Toronto",
                  "Location d’échafaudages commerciaux avec montage à Toronto"),
        "compact_french_heading": True,
        "description": (
            "Plan scaffold access for Toronto storefront glazing and commercial façades. Explore local project examples and request a quote for your site.",
            "Planifiez l’accès aux vitrines et aux façades commerciales à Toronto. Consultez les exemples de projets et demandez une soumission pour votre chantier.",
        ),
        "intro": (
            "On a Toronto storefront, the glass may span one bay while the work affects two entrances and a busy sidewalk. Tell us which part of the façade your trade needs to reach and who still needs to get through.",
            "À Toronto, une seule baie vitrée à remplacer peut toucher deux entrées et un trottoir achalandé. Indiquez quelle partie de la façade doit être accessible aux gens de métier et qui doit pouvoir circuler pendant les travaux.",
        ),
        "asset": "glazing-bay",
        "examples": (
            {
                "title": ("A glazing bay on Roncesvalles Avenue", "Une baie vitrée sur l’avenue Roncesvalles"),
                "body": (
                    "A glazier needs to replace the upper pane of a shop window. The neighbouring doorway serves apartments upstairs. A useful brief marks the pane on a storefront photo and shows the route residents use.",
                    "Un vitrier doit remplacer la partie supérieure d’une vitrine. La porte voisine donne accès aux logements à l’étage. Pour préparer la demande, indiquez la vitre visée sur une photo de la devanture et montrez le passage emprunté par les locataires.",
                ),
                "package": "glazing-bay",
            },
            {
                "title": ("A sign above two shop entrances", "Une enseigne au-dessus de deux entrées"),
                "body": (
                    "A sign installer is replacing a single fascia sign that crosses two leased units. Each shop opens at a different time. Identifying both doors and each tenant’s opening hours helps define when scaffold access is needed.",
                    "Un installateur remplace une enseigne en bandeau qui s’étend sur deux locaux commerciaux. Les boutiques ouvrent à des heures différentes. L’emplacement des deux portes et les horaires de chaque commerce aident à préciser les périodes d’accès nécessaires.",
                ),
                "package": "sign-band",
            },
        ),
        "checklist": (
            ("Mark the work area and adjacent doorways on a street-level photo.", "Sur une photo prise de la rue, indiquez la zone de travail et les portes voisines."),
            ("Give the approximate height and width of the glazing or sign.", "Précisez la hauteur et la largeur approximatives du vitrage ou de l’enseigne."),
            ("Note the hours when residents, customers or deliveries need access.", "Précisez les heures d’accès à prévoir pour les résidents, la clientèle et les livraisons."),
        ),
        "resource": {
            "title": ("Toronto street occupation permits", "Permis d’occupation de la rue à Toronto (en anglais)"),
            "body": (
                "Toronto’s permit guide shows how to document a sidewalk beside a proposed scaffold, including the property line, street furniture and available width.",
                "Le guide municipal montre comment décrire le trottoir à côté de l’échafaudage prévu, notamment sa largeur disponible, le mobilier urbain et la limite de propriété.",
            ),
            "url": (TORONTO_PERMIT, TORONTO_PERMIT),
        },
    },
    "mississauga": {
        "city": "Mississauga",
        "title": ("Commercial Scaffold Rental & Installation in Mississauga",
                  "Location d’échafaudages commerciaux avec montage à Mississauga"),
        "compact_french_heading": True,
        "description": (
            "Scope scaffold access for occupied office lobbies and retail ceilings in Mississauga. See example briefs and request a project quote.",
            "Prévoyez l’accès par échafaudage aux plafonds de halls et de commerces occupés à Mississauga. Voyez des exemples et demandez une soumission.",
        ),
        "intro": (
            "For interior work in Mississauga, the route from the receiving door to the work area matters as much as the ceiling height. Show us the doorways, floor finishes and occupied spaces along that route.",
            "Pour des travaux intérieurs à Mississauga, le trajet depuis la porte de livraison compte autant que la hauteur du plafond. Indiquez les portes à franchir, les revêtements de sol et les espaces occupés en chemin.",
        ),
        "asset": "interior",
        "examples": (
            {
                "title": ("Ceiling repairs in a City Centre lobby", "Réparation du plafond d’un hall au centre-ville"),
                "body": (
                    "A finishing contractor needs access above the reception desk in an office lobby. The desk can be moved after closing, but the elevators stay in use. A marked floor plan shows where staff still need to walk.",
                    "Un entrepreneur en finition doit accéder au plafond au-dessus de la réception d’un immeuble de bureaux. Le comptoir peut être déplacé après la fermeture, mais les ascenseurs restent en service. Un plan annoté montre où le personnel doit pouvoir passer.",
                ),
                "package": "lobby-ceiling",
            },
            {
                "title": ("Two work areas in a Port Credit shop", "Deux zones de travail dans une boutique de Port Credit"),
                "body": (
                    "A painter has two ceiling sections to finish, one above display tables and another by the stockroom. Include the clear width of the connecting doorway and say which fixtures the retailer can move.",
                    "Un peintre doit finir deux sections de plafond, l’une au-dessus des présentoirs, l’autre près de la réserve. Indiquez la largeur libre de la porte entre les deux zones et les présentoirs que le commerce peut déplacer.",
                ),
                "package": "interior-tower",
            },
        ),
        "checklist": (
            ("Show the delivery entrance and the narrowest doorway on the way in.", "Montrez l’entrée de livraison et la porte la plus étroite sur le trajet."),
            ("Identify finished flooring and furniture that will stay in place.", "Précisez le type de revêtement de sol et les meubles qui resteront en place."),
            ("List the work areas in the order the tenant can release them.", "Indiquez dans quel ordre le locataire pourra libérer les zones de travail."),
        ),
        "resource": {
            "title": ("Mississauga road occupancy permits", "Permis d’occupation de la voie publique à Mississauga (en anglais)"),
            "body": (
                "If your delivery or staging area extends onto a City road, sidewalk or boulevard, Mississauga’s guide identifies the types of road occupancy permits and the information requested for each.",
                "Si la livraison ou l’entreposage du matériel empiète sur une rue, un trottoir ou une bordure de rue de la Ville, le guide de Mississauga décrit les permis d’occupation et les renseignements demandés pour chacun.",
            ),
            "url": (MISSISSAUGA_PERMIT, MISSISSAUGA_PERMIT),
        },
    },
    "hamilton": {
        "city": "Hamilton",
        "title": ("Commercial Scaffold Rental & Installation in Hamilton",
                  "Location d’échafaudages commerciaux avec montage à Hamilton"),
        "compact_french_heading": True,
        "description": (
            "Plan scaffold access for brick repointing and commercial façade repairs in Hamilton. Review two local examples and request a quote.",
            "Planifiez l’accès aux façades commerciales à Hamilton pour le rejointoiement ou la réfection du parement. Voyez deux exemples et demandez une soumission.",
        ),
        "intro": (
            "For a Hamilton masonry job, start with the stretch of wall the mason can finish in one phase. A marked photo helps distinguish the work above a shopfront from a return wall that faces a delivery lane.",
            "Pour un chantier de maçonnerie à Hamilton, commencez par la portion de mur que le maçon compte terminer en une phase. Annotez une photo pour distinguer les travaux au-dessus d’une vitrine de ceux sur le mur latéral donnant sur une voie de livraison.",
        ),
        "asset": "masonry-access",
        "examples": (
            {
                "title": ("Brick repointing on James Street North", "Rejointoiement sur la rue James Nord"),
                "body": (
                    "A mason is pricing the joints around three upper windows above a shop. The owner wants the entrance available during business hours. The window spacing, work height and position of the awning help define the access request.",
                    "Un maçon chiffre le rejointoiement autour de trois fenêtres au-dessus d’un commerce. Le propriétaire souhaite garder l’entrée accessible pendant les heures d’ouverture. L’espacement des fenêtres, la hauteur des travaux et la position de l’auvent aident à préciser la demande.",
                ),
                "package": "masonry-repointing",
            },
            {
                "title": ("Cladding repairs beside a receiving door", "Réfection du parement près d’une porte de réception"),
                "body": (
                    "A contractor needs access to two sections of cladding on a commercial building. One sits above the receiving door. A sketch can show which section is available first and when deliveries return to the lane.",
                    "Un entrepreneur doit accéder à deux sections du parement d’un immeuble commercial, dont une au-dessus de la porte de réception. Un croquis peut montrer quelle section sera libre en premier et à quel moment les livraisons reprendront.",
                ),
                "package": "facade-platforms",
            },
        ),
        "checklist": (
            ("Mark the wall length and the highest course of brick to be reached.", "Indiquez la longueur du mur et le rang de briques le plus haut à atteindre."),
            ("Photograph awnings, signs and any loading doors below the work.", "Photographiez les auvents, les enseignes et les portes de livraison sous la zone de travail."),
            ("Identify the frontage or lane the building must keep in use.", "Indiquez quelle partie de la devanture ou de la voie de livraison doit rester accessible."),
        ),
        "resource": {
            "title": ("Hamilton temporary road use permits", "Permis d’utilisation temporaire de la voie publique à Hamilton (en anglais)"),
            "body": (
                "Hamilton’s guide covers temporary use of a traffic lane or sidewalk for construction and includes walk-through scaffolding among its examples.",
                "Le guide de Hamilton traite de l’occupation temporaire d’une voie de circulation ou d’un trottoir pour des travaux. Il donne entre autres l’exemple d’un échafaudage muni d’un passage piétonnier.",
            ),
            "url": (HAMILTON_PERMIT, HAMILTON_PERMIT),
        },
    },
    "ottawa": {
        "city": "Ottawa",
        "title": ("Commercial Scaffold Rental & Installation in Ottawa",
                  "Location d’échafaudages commerciaux avec montage à Ottawa"),
        "compact_french_heading": True,
        "description": (
            "Plan access for atrium lighting and stairwell painting in Ottawa. Explore project examples for occupied buildings and request a scaffold quote.",
            "Planifiez l’accès aux luminaires d’un atrium ou aux murs d’un escalier à Ottawa. Découvrez des exemples en bâtiment occupé et demandez une soumission.",
        ),
        "intro": (
            "In an occupied Ottawa building, a lighting or painting job may cross spaces with very different hours. Tell us where the work starts, which floors it reaches and when the building manager can make each space available.",
            "Dans un immeuble occupé à Ottawa, des travaux d’éclairage ou de peinture peuvent toucher plusieurs espaces accessibles à des heures différentes. Précisez le point de départ, les étages visés et les périodes où le gestionnaire pourra libérer chaque espace.",
        ),
        "asset": "atrium-lighting",
        "examples": (
            {
                "title": ("Lighting above a downtown atrium", "Éclairage d’un atrium au centre-ville"),
                "body": (
                    "An electrician needs to reach a row of fixtures above an atrium that also serves as the route to reception. A ceiling plan and photos from the floor show the fixture positions and the entrance that stays busy throughout the day.",
                    "Un électricien doit atteindre une rangée de luminaires dans un atrium que l’on traverse pour se rendre à la réception. Un plan du plafond et des photos prises du sol montrent les luminaires et l’entrée fréquentée tout au long de la journée.",
                ),
                "package": "atrium-lighting",
            },
            {
                "title": ("Painting a stairwell near the ByWard Market", "Peinture d’une cage d’escalier près du marché By"),
                "body": (
                    "A property manager is scheduling repainting above a half-landing in a mixed-use building. The painter needs access to the high wall over the turn. A view from each landing shows the change in level and the doors that open onto the stair.",
                    "Un gestionnaire prévoit de faire repeindre le mur au-dessus d’un palier intermédiaire dans un immeuble à usage mixte. Le peintre doit atteindre le haut du mur à l’endroit où l’escalier change de direction. Une photo prise de chaque palier montre le dénivelé et les portes donnant sur l’escalier.",
                ),
                "package": "stairwell-painting",
            },
        ),
        "checklist": (
            ("Give the height above the floor or landing directly below the work.", "Donnez la hauteur des travaux par rapport au plancher ou au palier situé directement en dessous."),
            ("Mark occupied routes and any change in floor level on the access path.", "Indiquez les passages fréquentés et les dénivellations sur le trajet d’accès."),
            ("Include the building contact and the work periods available to the trade.", "Indiquez la personne à joindre sur place et les plages horaires prévues pour les travaux."),
        ),
        "resource": {
            "title": ("Ottawa construction encroachment permits", "Permis d’empiètement temporaire à Ottawa"),
            "body": (
                "For work extending outside the building, Ottawa describes temporary use of City property for construction, including scaffolds with covered pedestrian walkways.",
                "Pour les travaux qui débordent à l’extérieur de l’immeuble, la Ville d’Ottawa décrit l’utilisation temporaire du domaine public, notamment pour les échafaudages avec passage piétonnier couvert.",
            ),
            "url": (
                "https://ottawa.ca/en/planning-development-and-construction/construction-right-way/temporary-construction-related-encroachments",
                "https://ottawa.ca/fr/urbanisme-amenagement-et-construction/construction-sur-lemprise/empietements-temporaires-relies-la-construction",
            ),
        },
    },
    **YORK_PEEL_GUIDES,
    **SOUTHWEST_GUIDES,
    **HALTON_GUIDES,
    **CENTRAL_EAST_GUIDES,
    **DURHAM_GUIDES,
    **NIAGARA_GUIDES,
    **NORTHERN_GUIDES,
}


def city_name(guide, lang):
    return guide.get("city_fr", guide["city"]) if lang == "fr" else guide["city"]


def quote_city_locations(lang):
    locations = {slug: city_name(guide, lang) + ", ON" for slug, guide in CITY_PAGES.items()}
    for guide in CITY_PAGES.values():
        for name in guide.get("municipalities", ()):
            locations[name.lower()] = name + ", ON"
    return locations


# The Ontario directory lists individual municipalities, including both members
# of a shared guide. The quote form also accepts the shared guide's own slug.
GUIDE_BY_MUNICIPALITY = {
    name: slug
    for slug, guide in CITY_PAGES.items()
    for name in guide.get("municipalities", (guide["city"],))
}
