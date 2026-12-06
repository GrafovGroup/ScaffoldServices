"""Bilingual scaffold planning guides for cities in York and Peel."""

BRAMPTON_PERMIT = (
    "https://www.brampton.ca/EN/residents/Roads-and-Traffic/"
    "Permits-and-Applications/Pages/Road-Occupancy-Permit.aspx"
)
VAUGHAN_PERMIT = "https://www.vaughan.ca/residential/roads-and-traffic/road-permits"
MARKHAM_PERMIT = "https://www.markham.ca/permits-licences-taxes/permits/road-permit"
RICHMOND_HILL_PERMIT = "https://www.richmondhill.ca/roads-parking/road-occupancy-permit/"
NEWMARKET_PERMIT = "https://www.newmarket.ca/roads-transportation/roads-sidewalks/road-occupancy-permit"

YORK_PEEL_GUIDES = {
    "brampton": {
        "city": "Brampton",
        "title": ("Commercial Scaffold Rental & Installation in Brampton",
                  "Location d’échafaudages commerciaux avec montage à Brampton"),
        "compact_french_heading": True,
        "description": (
            "Request scaffold access for a brick storefront in downtown Brampton or an interior repair in Bramalea. See what to include in your quote request.",
            "Demandez une soumission pour un échafaudage en façade au centre-ville de Brampton ou pour des travaux intérieurs à Bramalea. Voyez quels détails fournir.",
        ),
        "intro": (
            "A short repair can involve more than one tenant. For a Brampton shop or commercial unit, show where the trade will work, how materials will arrive and which entrances the neighbouring businesses share.",
            "Même une petite réparation peut toucher plusieurs locataires. Pour un commerce à Brampton, montrez l’endroit où l’équipe travaillera, le trajet des matériaux et les entrées que partagent les commerces voisins.",
        ),
        "asset": "storefront",
        "examples": (
            {
                "title": ("Brickwork above a Main Street shop", "Maçonnerie au-dessus d’un commerce de la rue Main"),
                "body": (
                    "A bricklayer is pricing repairs to the joints between the second-storey windows of a downtown shop. A fabric awning projects over the display window. A side view shows its depth and the gap between the awning and the brickwork.",
                    "Un briqueteur prépare une soumission pour refaire les joints entre les fenêtres à l’étage d’un commerce du centre-ville. Un auvent en toile surplombe la vitrine. Une photo de côté montre la saillie de l’auvent et l’espace qui le sépare de la maçonnerie à réparer.",
                ),
                "package": "masonry-repointing",
            },
            {
                "title": ("A ceiling hatch in a Bramalea clinic", "Une trappe de plafond dans une clinique à Bramalea"),
                "body": (
                    "A maintenance technician needs access to a hatch above a waiting room. Fixed benches leave only part of the floor available, and an adjacent clinic uses the same entrance. The manager can mark the benches on a floor plan and identify a gap between appointment blocks.",
                    "Un technicien d’entretien doit atteindre une trappe au plafond d’une salle d’attente. Des bancs fixes occupent une partie du plancher et la clinique voisine utilise la même entrée. Le gestionnaire peut situer les bancs sur un plan et préciser quand la salle sera libre entre deux séries de rendez-vous.",
                ),
                "package": "lobby-ceiling",
            },
        ),
        "checklist": (
            ("Photograph the repair head-on and from the side to show any projections.", "Photographiez la zone à réparer de face et de côté pour montrer les éléments en saillie."),
            ("Mark fixed furniture or awnings below the work and give their dimensions.", "Indiquez les dimensions et l’emplacement des meubles fixes ou des auvents sous la zone de travail."),
            ("List the tenants who share the delivery route and the times they use it.", "Précisez quels locataires empruntent le trajet de livraison et à quelles heures."),
        ),
        "resource": {
            "title": ("Brampton road occupancy and access permits", "Permis d’occupation et d’accès à la voie publique à Brampton (en anglais)"),
            "body": (
                "Brampton’s guide explains occupancy of City roads and boulevards and links to Peel Region for work on regional roads. Check which authority manages the street beside your site.",
                "Le guide de Brampton décrit l’occupation des emprises municipales et renvoie à la région de Peel pour les routes régionales. Vérifiez de quelle administration relève la rue qui longe le chantier.",
            ),
            "url": (BRAMPTON_PERMIT, BRAMPTON_PERMIT),
        },
    },
    "vaughan": {
        "city": "Vaughan",
        "title": ("Commercial Scaffold Rental & Installation in Vaughan",
                  "Location d’échafaudages commerciaux avec montage à Vaughan"),
        "compact_french_heading": True,
        "description": (
            "Plan scaffold access for an office atrium in Vaughan Metropolitan Centre or a storefront sign on Woodbridge Avenue. Request a quote for your site.",
            "Planifiez l’accès à un atrium au Vaughan Metropolitan Centre ou à une enseigne sur l’avenue Woodbridge. Demandez une soumission pour votre chantier.",
        ),
        "intro": (
            "For work above an office atrium or a row of shops in Vaughan, mark each fixture or sign panel the crew needs to reach. The distance between them helps establish whether the work can be done from one location.",
            "Pour des travaux dans un atrium de bureaux ou devant une rangée de commerces à Vaughan, indiquez chaque luminaire ou panneau d’enseigne à atteindre. La distance entre ces éléments aide à déterminer si l’équipe peut travailler d’un seul endroit.",
        ),
        "asset": "atrium-lighting",
        "examples": (
            {
                "title": ("Pendant lights at Vaughan Metropolitan Centre", "Luminaires suspendus au Vaughan Metropolitan Centre"),
                "body": (
                    "An electrician needs to replace three pendants in an office atrium. Two hang over open floor space and the third hangs above a fixed planter. A photo marked with all three positions shows where access changes within the same job.",
                    "Un électricien doit remplacer trois luminaires suspendus dans un atrium de bureaux. Deux surplombent une aire dégagée et le troisième, une jardinière fixe. Une photo indiquant les trois emplacements permet de voir où l’accès change en cours de travaux.",
                ),
                "package": "atrium-lighting",
            },
            {
                "title": ("Repainting a Woodbridge Avenue sign band", "Peinture d’un bandeau d’enseigne sur l’avenue Woodbridge"),
                "body": (
                    "A shop is changing its name. A painter needs to refinish the band above the windows after the old lettering comes down. The tenant can give the band length and the time between removal of the letters and installation of the new sign.",
                    "Un commerce change de nom. Une fois l’ancien lettrage enlevé, un peintre doit repeindre le bandeau au-dessus des vitrines. Le locataire peut préciser sa longueur et le délai prévu entre la dépose des lettres et la pose de la nouvelle enseigne.",
                ),
                "package": "sign-band",
            },
        ),
        "checklist": (
            ("Give the height of each fixture or sign panel above the surface below it.", "Donnez la hauteur de chaque luminaire ou panneau d’enseigne par rapport à la surface située en dessous."),
            ("Mark the distance between work areas and any permanent obstacles below.", "Indiquez la distance entre les zones de travail et les obstacles fixes qui se trouvent en dessous."),
            ("Identify which trade goes first and when the next one needs the space.", "Précisez quel corps de métier intervient en premier et quand le suivant aura besoin de l’espace."),
        ),
        "resource": {
            "title": ("Vaughan road permits", "Permis de voirie à Vaughan (en anglais)"),
            "body": (
                "Vaughan explains the difference between occupying part of a City road allowance and closing a road for construction. Its guide also links to sample traffic control plans.",
                "Vaughan distingue l’occupation d’une partie de l’emprise municipale de la fermeture d’une rue pour des travaux. Son guide fournit aussi des exemples de plans de gestion de la circulation.",
            ),
            "url": (VAUGHAN_PERMIT, VAUGHAN_PERMIT),
        },
    },
    "markham": {
        "city": "Markham",
        "title": ("Commercial Scaffold Rental & Installation in Markham",
                  "Location d’échafaudages commerciaux avec montage à Markham"),
        "compact_french_heading": True,
        "description": (
            "Explore scaffold access for a Unionville storefront window or an office stairwell in Markham Centre. Use the examples to prepare a quote request.",
            "Préparez une demande de soumission pour un échafaudage devant une vitrine à Unionville ou dans une cage d’escalier de bureaux à Markham Centre.",
        ),
        "intro": (
            "For a Markham glazing or painting job, the height on a drawing tells only part of the story. Include a view of the ground or landing below so the quote can account for a recessed doorway, a step or a change in level.",
            "Pour des travaux de vitrerie ou de peinture à Markham, complétez les hauteurs indiquées au plan par une photo du sol ou du palier sous la zone visée. Une entrée en retrait, une marche ou un dénivelé peuvent changer les besoins d’accès.",
        ),
        "asset": "glazing-bay",
        "examples": (
            {
                "title": ("A transom on Main Street Unionville", "Une imposte vitrée sur la rue Main à Unionville"),
                "body": (
                    "A glazier is replacing the transom over a recessed shop door. The glass is set back from the display windows on either side. A photo from the pavement and the depth of the recess help the glazier explain exactly where access is needed.",
                    "Un vitrier remplace l’imposte d’un commerce dont la porte est en retrait par rapport aux vitrines voisines. Une photo prise du trottoir et la profondeur du retrait l’aident à situer précisément le vitrage à atteindre.",
                ),
                "package": "glazing-bay",
            },
            {
                "title": ("A stairwell mural in Markham Centre", "Une murale dans un escalier à Markham Centre"),
                "body": (
                    "A painter is refreshing a mural that runs from a lower landing up the wall of an office stairwell. A sketch of the stair flight shows where the mural begins and ends. The building manager can identify when staff need the landing.",
                    "Un peintre rafraîchit une murale qui part du palier inférieur et longe la volée d’escalier d’un immeuble de bureaux. Un croquis de l’escalier montre les deux extrémités de la murale. Le gestionnaire peut préciser quand le personnel doit emprunter le palier.",
                ),
                "package": "stairwell-painting",
            },
        ),
        "checklist": (
            ("Give the height of the glass or painted area from the nearest step or landing.", "Indiquez la hauteur du vitrage ou de la zone à peindre par rapport à la marche ou au palier le plus proche."),
            ("Photograph the doorway recess or stair flight from two directions.", "Photographiez l’entrée en retrait ou la volée d’escalier sous deux angles."),
            ("Show which door must remain accessible while the trade is on site.", "Montrez quelle porte doit rester accessible pendant l’intervention."),
        ),
        "resource": {
            "title": ("Markham road permit guide", "Guide des permis de voirie de Markham (en anglais)"),
            "body": (
                "For a project involving the municipal right-of-way, Markham’s guide directs applicants doing work other than third-party utility work to the City’s road occupancy application.",
                "Pour un projet qui touche l’emprise municipale, le guide de Markham indique où demander un permis d’occupation de la voie publique lorsque les travaux ne concernent pas le réseau d’un fournisseur de services publics.",
            ),
            "url": (MARKHAM_PERMIT, MARKHAM_PERMIT),
        },
    },
    "richmond-hill": {
        "city": "Richmond Hill",
        "title": ("Commercial Scaffold Rental & Installation in Richmond Hill",
                  "Location d’échafaudages commerciaux avec montage à Richmond Hill"),
        "compact_french_heading": True,
        "description": (
            "Explore scaffold access for masonry behind a Yonge Street sign and ceiling maintenance in Beaver Creek Business Park. Request a Richmond Hill quote.",
            "Planifiez l’accès à la maçonnerie d’un commerce de la rue Yonge ou au plafond d’un bureau de Beaver Creek. Demandez une soumission à Richmond Hill.",
        ),
        "intro": (
            "For commercial repairs in Richmond Hill, the crew may need to see what sits behind a sign or above a ceiling panel before the full scope is known. Identify what can be reached now and which work depends on another contractor.",
            "À Richmond Hill, une équipe peut devoir examiner le mur derrière une enseigne ou l’espace au-dessus d’un panneau de plafond avant de préciser l’étendue des réparations. Indiquez ce qui est déjà accessible et ce qui dépend de l’intervention d’un autre entrepreneur.",
        ),
        "asset": "storefront",
        "examples": (
            {
                "title": ("Brick repairs behind a Yonge Street sign", "Maçonnerie derrière une enseigne de la rue Yonge"),
                "body": (
                    "A tenant in the historic village is taking down a long sign. The mason expects to repair exposed mortar joints once the sign is off. The tenant can send a photo before removal and a second one afterward to confirm how much brickwork needs access.",
                    "Dans le village historique de Richmond Hill, un locataire fait retirer une longue enseigne. Un maçon prévoit refaire les joints de mortier qui seront mis à découvert. Des photos prises avant et après la dépose permettront de préciser la portion de mur à atteindre.",
                ),
                "package": "masonry-repointing",
            },
            {
                "title": ("A ceiling diffuser in Beaver Creek Business Park", "Un diffuseur au plafond dans le parc d’affaires Beaver Creek"),
                "body": (
                    "A ventilation contractor needs access to a diffuser above the security desk in an office lobby. The desk is fixed, and visitors sign in there all day. A plan showing the diffuser’s position relative to the desk helps the manager describe the space available after reception closes.",
                    "Un entrepreneur en ventilation doit atteindre un diffuseur au-dessus du poste de sécurité dans un hall de bureaux. Le comptoir est fixe et les visiteurs y sont accueillis toute la journée. Un plan situant le diffuseur par rapport au comptoir aidera le gestionnaire à décrire l’espace disponible après la fermeture de l’accueil.",
                ),
                "package": "lobby-ceiling",
            },
        ),
        "checklist": (
            ("Label anything that will be removed before the scaffold is needed.", "Indiquez les éléments qui seront retirés avant la période d’utilisation de l’échafaudage."),
            ("Show the height and horizontal offset from the nearest clear floor space.", "Précisez la hauteur du point à atteindre et la distance horizontale qui le sépare de l’espace libre au sol le plus proche."),
            ("Include the contact who can confirm access after the previous trade finishes.", "Indiquez qui pourra confirmer l’accès une fois les travaux du corps de métier précédent terminés."),
        ),
        "resource": {
            "title": ("Richmond Hill road occupancy permits", "Permis d’occupation de la voie publique à Richmond Hill (en anglais)"),
            "body": (
                "Richmond Hill lists crossing a municipal boulevard for temporary construction access among the activities covered by its road occupancy permit. Check the guide if the route into your site crosses City land.",
                "Le guide de Richmond Hill traite notamment du permis d’occupation pour les chantiers dont l’accès temporaire traverse la bande de terrain municipale en bordure de rue.",
            ),
            "url": (RICHMOND_HILL_PERMIT, RICHMOND_HILL_PERMIT),
        },
    },
    "newmarket": {
        "city": "Newmarket",
        "title": ("Commercial scaffolding in Newmarket", "Échafaudages commerciaux à Newmarket"),
        "description": (
            "Plan scaffold access for a clock set into a Main Street South shop sign or a fabric banner in a Davis Drive atrium. Request a Newmarket quote.",
            "Planifiez l’accès à une horloge sur une enseigne de la rue Main Sud ou à une bannière dans un atrium de la promenade Davis. Demandez une soumission à Newmarket.",
        ),
        "intro": (
            "An item fixed high on a Newmarket building can need more room to open or lower than its outline suggests. For a quote, describe how the trade will handle the item once it can reach it.",
            "Un élément fixé en hauteur sur un immeuble de Newmarket peut demander plus d’espace qu’il n’y paraît au moment de l’ouvrir ou de le descendre. Pour la soumission, décrivez la façon dont l’équipe compte le manipuler une fois qu’elle pourra l’atteindre.",
        ),
        "asset": "storefront",
        "examples": (
            {
                "title": ("A clock in a Main Street South sign band", "Une horloge intégrée à une enseigne rue Main Sud"),
                "body": (
                    "A sign technician needs to service a clock built into the fascia above a shop. Its glazed cover opens toward the street. A side photo showing the open cover, the canopy below and the nearest doorway helps define the space the technician needs.",
                    "Un technicien en enseignes doit réparer une horloge encastrée dans le bandeau d’une boutique. Le couvercle vitré s’ouvre vers la rue. Une photo de côté montrant le couvercle ouvert, l’auvent en dessous et la porte voisine permet de préciser l’espace de travail nécessaire.",
                ),
                "package": "sign-band",
            },
            {
                "title": ("A suspended textile in a Davis Drive atrium", "Une bannière textile suspendue dans un atrium de la promenade Davis"),
                "body": (
                    "An office tenant is taking down a fabric banner for cleaning. It hangs from a rigid bar that has to come down with it. The tenant can give the height of both attachment points and identify an area where the textile can be laid flat for packing.",
                    "Un locataire de bureaux veut faire nettoyer une bannière en tissu. Elle est suspendue à une tringle rigide qui doit descendre avec elle. Le locataire peut fournir la hauteur des deux points d’attache et indiquer où la bannière pourra être étendue à plat pour l’emballage.",
                ),
                "package": "interior-tower",
            },
        ),
        "checklist": (
            ("Mark the hinges or attachment points on a photo and give their heights.", "Indiquez sur une photo les charnières ou les points d’attache, ainsi que leur hauteur."),
            ("Give the dimensions of any cover, bar or panel that must move.", "Précisez les dimensions du couvercle, de la tringle ou du panneau à déplacer."),
            ("Show where removed items can be set down and which doorway must stay clear.", "Indiquez où les éléments déposés peuvent être posés et quelle porte doit rester dégagée."),
        ),
        "resource": {
            "title": ("Newmarket road occupancy permits", "Permis d’occupation de la voie publique à Newmarket (en anglais)"),
            "body": (
                "Newmarket’s permit guide specifically covers temporary scaffolding and construction hoarding in the Town’s right-of-way. Mark where your proposed setup would meet the sidewalk when preparing the request.",
                "Le guide de Newmarket traite des échafaudages et des palissades de chantier temporaires sur l’emprise municipale. En préparant votre demande, indiquez où l’installation prévue rejoindrait le trottoir.",
            ),
            "url": (NEWMARKET_PERMIT, NEWMARKET_PERMIT),
        },
    },
}
