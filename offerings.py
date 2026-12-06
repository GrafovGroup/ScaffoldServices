"""Bilingual project scopes and quote-only scaffold configurations."""
from html import escape
from urllib.parse import urlencode

from assets import asset_url
from city_content import CITY_PAGES, city_name, quote_city_locations


# Stable keys are used in quote links, the form and the private receiver.
OFFERINGS = {
    "glazing-bay": {
        "slug_fr": "vitrines",
        "service": "exterior",
        "name": ("Storefront glazing access", "Accès aux vitrines"),
        "scope": (
            "Request scaffold access to a single storefront bay so your glazier can reach the upper glass or transom.",
            "Demandez un échafaudage devant une section de vitrine pour que le vitrier puisse atteindre le vitrage supérieur ou l’imposte.",
        ),
        "details": (
            "Mark the pane on a photo and tell us when customers use the door below.",
            "Indiquez la vitre sur une photo et précisez à quelles heures la clientèle utilise la porte située en dessous.",
        ),
        "planning": (
            "Trace the path from the glass truck to the opening. An upper pane may sit above a fixed display window while the replacement glass comes through a side entrance.",
            "Tracez le trajet du camion de livraison jusqu’à l’ouverture. La vitre à remplacer peut se trouver au-dessus d’une vitrine fixe alors que le nouveau verre doit passer par une entrée latérale.",
        ),
        "faq": (
            (("Which dimensions does the glazier need to share?", "Quelles dimensions le vitrier doit-il fournir?"),
             ("Give the approximate size of each pane and its height above the sidewalk. Mark which side of the glass the glazier needs to reach.", "Indiquez les dimensions approximatives de chaque vitre, sa hauteur par rapport au trottoir et le côté du vitrage auquel le vitrier doit accéder.")),
            (("What if the glass arrives on a separate day?", "Et si le verre arrive un autre jour?"),
             ("List the delivery and glazing dates separately so the quote can identify when the platform needs to be in place.", "Précisez les dates de livraison et de pose séparément pour que la soumission indique à quel moment la plateforme doit être en place.")),
        ),
    },
    "masonry-repointing": {
        "slug_fr": "rejointoiement",
        "service": "exterior",
        "name": ("Masonry repointing access", "Accès pour le rejointoiement"),
        "scope": (
            "Scope a run of scaffold along the brickwork your masonry contractor intends to repoint.",
            "Délimitez la longueur d’échafaudage nécessaire pour que le maçon puisse refaire les joints de la façade.",
        ),
        "details": (
            "Show where the repair starts and ends. Identify delivery doors or neighbouring entrances along that stretch.",
            "Montrez les deux extrémités de la zone à réparer ainsi que les portes de livraison et les entrées voisines le long du mur.",
        ),
        "planning": (
            "A long wall may have only a few damaged sections. Mark the joints on a wide view, including any corner the mason needs to reach around, so the estimator can distinguish continuous access from separate work positions.",
            "Un long mur peut ne compter que quelques sections abîmées. Sur une vue d’ensemble, situez les joints à reprendre, y compris ceux qui se prolongent sur un mur en retour, pour distinguer une zone continue de plusieurs postes de travail.",
        ),
        "faq": (
            (("How should I describe a stepped wall?", "Comment décrire un mur qui longe un terrain en pente?"),
             ("Give the joint height from the ground directly below each work area. A single measurement at the highest point can conceal a lower entrance or sloping lane.", "Mesurez la hauteur des joints depuis le sol au pied de chaque section. Une seule mesure au point le plus élevé peut masquer une entrée plus basse ou une voie en pente.")),
            (("Can the mason work on different walls on different dates?", "Le maçon peut-il travailler sur les murs à des dates différentes?"),
             ("Send the preferred sequence and the date each wall needs to be clear. Separate visits and changes in access can then be priced in the written quote.", "Indiquez l’ordre souhaité et la date à laquelle il faut dégager chaque mur. La soumission pourra chiffrer les visites et les changements de configuration.")),
        ),
    },
    "sign-band": {
        "slug_fr": "bandeaux-enseignes",
        "service": "exterior",
        "name": ("Fascia and sign-band access", "Accès au fascia et au bandeau d’enseigne"),
        "scope": (
            "Request a platform for a sign contractor or painter working on the band above a shopfront.",
            "Demandez une plateforme pour l’enseigniste ou le peintre qui doit atteindre le bandeau au-dessus d’une devanture.",
        ),
        "details": (
            "Share the band length, any projecting awning and the agreed hours for work near the shop entrance.",
            "Précisez la longueur du bandeau, la présence d’un auvent en saillie et les heures de travail convenues près de l’entrée.",
        ),
        "planning": (
            "A recessed door or a fixed canopy can sit directly below the letters. Send a side view showing the distance from the face of the sign to the front edge of the canopy.",
            "Une entrée en retrait ou un auvent fixe peut se trouver directement sous les lettres. Une vue de côté permet d’indiquer la distance entre la face de l’enseigne et le bord de l’auvent.",
        ),
        "faq": (
            (("Does the sign face open?", "La face de l’enseigne s’ouvre-t-elle?"),
             ("Ask the sign contractor which panel swings out or comes off. Its open position shows where the installer and the panel need room.", "Demandez à l’enseigniste quel panneau pivote ou se retire. Sa position ouverte indique l’espace nécessaire pour l’équipe et le panneau.")),
            (("What if several tenants share the fascia?", "Et si plusieurs commerces partagent le même bandeau?"),
             ("Mark each section and the door serving each tenant. Give the installer’s preferred order and the opening hours for those doors.", "Situez chaque section et la porte de chaque commerce. Indiquez l’ordre de travail souhaité par l’enseigniste ainsi que les heures d’ouverture.")),
        ),
    },
    "stairwell-painting": {
        "slug_fr": "peinture-cages-escalier",
        "service": "interior",
        "name": ("Stairwell painting access", "Accès pour peindre une cage d’escalier"),
        "scope": (
            "Plan access for a painter reaching high stairwell walls and the ceiling above a landing.",
            "Planifiez l’accès aux murs en hauteur et au plafond au-dessus d’un palier pour votre équipe de peinture.",
        ),
        "details": (
            "Photograph the staircase and landings from both ends. Tell us when occupants need to use the stairs.",
            "Photographiez l’escalier et les paliers depuis les deux extrémités. Précisez quand les occupants ont besoin de cet escalier.",
        ),
        "planning": (
            "Identify the flight or landing below each surface to be painted. A ceiling over an open stairwell may look as though it sits above a landing in a photo taken from the upper floor.",
            "Pour chaque surface à peindre, précisez quelle volée ou quel palier se trouve en dessous. Sur une photo prise de l’étage, un plafond au-dessus du vide de l’escalier peut sembler surplomber le palier.",
        ),
        "faq": (
            (("Which measurements help on a return stair?", "Quelles mesures prendre dans un escalier à demi-tour?"),
             ("Give each flight’s clear width and the landing dimensions. Note handrails that project into the space and doors that swing onto the landing.", "Indiquez la largeur libre de chaque volée et les dimensions du palier. Situez les mains courantes en saillie et les portes qui s’ouvrent sur le palier.")),
            (("How should we plan around residents or staff?", "Comment tenir compte des occupants et du personnel?"),
             ("Ask the building manager to identify when the stair must remain available and any agreed alternative route. Include these constraints before setting painting dates.", "Demandez au gestionnaire quand l’escalier doit rester accessible et quel autre trajet a été convenu, le cas échéant. Précisez ces contraintes avant de fixer les dates de peinture.")),
        ),
    },
    "atrium-lighting": {
        "slug_fr": "luminaires-atrium",
        "service": "interior",
        "name": ("Atrium lighting access", "Accès aux luminaires d’un atrium"),
        "scope": (
            "Request access for your electrician to reach a fixture or a group of lights above an atrium floor.",
            "Demandez un accès en hauteur pour que l’électricien puisse atteindre un luminaire ou un groupe de luminaires au-dessus d’un atrium.",
        ),
        "details": (
            "Identify the fixtures on a photo, their spacing and the route from the unloading point to the atrium.",
            "Indiquez les luminaires sur une photo, précisez leur espacement et décrivez le trajet entre le point de déchargement et l’atrium.",
        ),
        "planning": (
            "On pendant lights, the ceiling connection and the lamp can be at different heights. Mark the part the electrician will service and the nearest fixed furniture beneath it.",
            "Pour un luminaire suspendu, la fixation au plafond et la lampe se trouvent à des hauteurs différentes. Indiquez la pièce à laquelle l’électricien doit accéder et le mobilier fixe le plus proche au sol.",
        ),
        "faq": (
            (("How should I describe a group of fixtures?", "Comment décrire un groupe de luminaires?"),
             ("Number the lights on a sketch and give the spacing between them. Indicate whether the electrician needs access to all of them during the same visit.", "Numérotez les luminaires sur un croquis et indiquez la distance entre eux. Précisez si l’électricien doit tous les atteindre au cours d’une seule visite.")),
            (("What changes when the work is over a reception area?", "Quelles précisions fournir au-dessus d’une réception?"),
             ("Show the counter footprint and the time the reception team needs it back. Include time for installation and removal in the access window.", "Dessinez l’emprise du comptoir et indiquez l’heure à laquelle le personnel doit le récupérer. La plage d’accès doit tenir compte du montage et du démontage.")),
        ),
    },
    "lobby-ceiling": {
        "slug_fr": "plafonds-halls",
        "service": "interior",
        "name": ("Lobby ceiling maintenance access", "Accès pour l’entretien du plafond d’un hall"),
        "scope": (
            "Scope a platform below an access panel, diffuser or ceiling finish for a building maintenance crew.",
            "Précisez les besoins de l’équipe d’entretien pour une plateforme sous une trappe d’accès, un diffuseur ou un fini de plafond.",
        ),
        "details": (
            "Show the item to reach, reception desk locations and the periods when the lobby floor can be set aside.",
            "Montrez l’élément à atteindre et l’emplacement du comptoir d’accueil. Indiquez quand une partie du hall peut être réservée aux travaux.",
        ),
        "planning": (
            "Mark each access hatch or ceiling panel on a simple floor plan. Where a panel swings down, the maintenance crew should indicate its opening direction and the space they need below.",
            "Situez chaque trappe ou panneau de plafond sur un plan sommaire du hall. Si un panneau s’ouvre vers le bas, demandez à l’équipe d’entretien d’indiquer le sens d’ouverture et l’espace nécessaire en dessous.",
        ),
        "faq": (
            (("What if the ceiling tiles all look alike?", "Comment repérer la bonne dalle de plafond?"),
             ("Identify the tile by a fixed point such as the elevator door or reception counter. A marked overall photo and a close view of the opening help locate the same spot.", "Situez la dalle par rapport à un repère fixe comme la porte d’ascenseur ou le comptoir d’accueil. Ajoutez une vue d’ensemble annotée et un gros plan de l’ouverture.")),
            (("Can the lobby be handed back between visits?", "Peut-on libérer le hall entre deux visites?"),
             ("Give the maintenance crew’s return date and the period the lobby must be clear. The estimator can assess separate setup and removal visits.", "Indiquez la date de retour de l’équipe d’entretien et la période où le hall doit être dégagé. L’estimateur pourra évaluer les visites de montage et de démontage nécessaires.")),
        ),
    },
    "facade-platforms": {
        "slug_fr": "plateformes-facade",
        "service": "exterior",
        "equipment": True,
        "name": ("Linked façade platforms", "Plateformes d’échafaudage en façade"),
        "scope": (
            "Request a connected run of decked scaffold bays for a trade working along several windows or masonry sections.",
            "Demandez une série de travées d’échafaudage avec planchers pour travailler le long de plusieurs fenêtres ou sections de maçonnerie.",
        ),
        "details": (
            "Give the approximate frontage and point out corners, level changes and gaps between work areas. The quote identifies the proposed layout and rental period.",
            "Indiquez la longueur approximative, les angles, les différences de niveau et les interruptions entre les zones de travail. La soumission précise la configuration proposée et la durée de location.",
        ),
        "planning": (
            "Number the bays along the frontage. A row of upper windows can span several tenant entrances, each with its own deliveries or open hours. Note where the working run needs to start, stop or return around a corner.",
            "Numérotez les travées le long de la façade. Une rangée de fenêtres peut surplomber plusieurs entrées de commerces aux horaires différents. Indiquez les limites de la zone de travail et tout retour à prévoir au coin du bâtiment.",
        ),
        "faq": (
            (("Should I list the whole building width?", "Faut-il fournir la largeur de tout le bâtiment?"),
             ("Mark the first and last work points and give the distance between them. Include any gaps where the trade does not need access.", "Situez le premier et le dernier point d’intervention et donnez la distance qui les sépare. Indiquez les intervalles où l’entrepreneur n’a pas besoin d’accès.")),
            (("What if separate trades use the same frontage?", "Et si plusieurs corps de métier travaillent sur la même façade?"),
             ("List the area, dates and work height for each trade. The written quote can identify where their access requirements coincide and where they differ.", "Pour chaque corps de métier, indiquez la zone, les dates et la hauteur de travail. La soumission pourra préciser les besoins communs et ceux qui exigent une autre configuration.")),
        ),
    },
    "interior-tower": {
        "slug_fr": "tour-interieure-fixe",
        "service": "interior",
        "equipment": True,
        "name": ("Stationary interior scaffold tower", "Tour d’échafaudage intérieure fixe"),
        "scope": (
            "Request an installed tower and work platform for a concentrated overhead task, such as one ceiling fixture.",
            "Demandez une tour avec plateforme, montée sur place, pour un travail en hauteur à un endroit précis, par exemple sous un luminaire.",
        ),
        "details": (
            "Send the work height if known, available floor space and narrowest doorway on the delivery route. We review the setup and removal windows with you.",
            "Indiquez la hauteur si vous la connaissez, l’espace au sol disponible et la largeur de la porte la plus étroite sur le trajet de livraison. Nous vérifions avec vous les plages de montage et de démontage.",
        ),
        "planning": (
            "Start with the spot on the floor directly below the work. Show any counters or fixed seating there, then trace the route through doors, corridors and turns from the delivery entrance.",
            "Repérez d’abord le point au sol directement sous les travaux. Situez les comptoirs ou les sièges fixes à cet endroit, puis tracez le trajet depuis la porte de livraison, y compris les couloirs et les virages.",
        ),
        "faq": (
            (("Does a second work position need to be listed?", "Faut-il indiquer un deuxième emplacement de travail?"),
             ("Yes. This is a stationary installation. Give the distance and floor conditions at the next point so a second setup can be reviewed and priced.", "Oui. Il s’agit d’une installation fixe. Indiquez la distance entre les deux points et l’état du sol au deuxième emplacement pour faire évaluer et chiffrer une autre installation.")),
            (("What should I record about the delivery route?", "Quels détails fournir sur le trajet de livraison?"),
             ("Give the narrowest doorway, tight turns and any lift dimensions or booking times. These details matter even if the work area itself is spacious.", "Indiquez la largeur de la porte la plus étroite, les virages serrés, les dimensions du monte-charge et ses heures de réservation, même si la zone de travail est dégagée.")),
        ),
    },
    "window-sealant": {
        "slug_fr": "joints-de-fenetres",
        "service": "exterior",
        "name": ("Window perimeter sealant access", "Accès aux joints de fenêtres"),
        "scope": ("Scope installed access for a sealing contractor renewing the perimeter joints of upper windows on a low-rise commercial façade.", "Prévoyez un échafaudage pour l’entrepreneur qui renouvelle les joints au pourtour des fenêtres d’un bâtiment commercial de faible hauteur."),
        "details": ("Mark the heads, sills and jambs that need new sealant and show how the ground level changes along the wall.", "Indiquez les traverses, les appuis et les montants dont il faut refaire les joints. Montrez les changements de niveau au pied du mur."),
        "planning": ("A joint may run along one sill or around an entire opening. Count the affected windows and outline the edges on a photo so access to a single corner can be distinguished from a full row of frames.", "Le joint peut longer un seul appui ou entourer toute la fenêtre. Comptez les fenêtres visées et tracez les joints sur une photo pour distinguer une intervention ponctuelle d’une rangée complète de cadres."),
        "faq": (
            (("What if the contractor needs a second visit?", "Et si l’entrepreneur doit revenir?"),
             ("Give the timing they expect for removal, application and follow-up. The quote can show how long access remains in place across those visits.", "Précisez les dates prévues pour le retrait des anciens joints, l’application et le suivi. La soumission indiquera pour quelle période l’échafaudage doit rester en place.")),
            (("What should I show below the windows?", "Que faut-il montrer sous les fenêtres?"),
             ("Include window wells, canopies and entrances. A side view shows the setback between the face of the frame and the ground area available for setup.", "Situez les margelles, les marquises et les entrées. Une vue de côté montre le retrait du cadre par rapport à la surface au sol disponible pour le montage.")),
        ),
    },
    "cladding-repair": {
        "slug_fr": "reparation-revetement-exterieur",
        "service": "exterior",
        "name": ("Low-rise cladding repair access", "Accès pour réparer le revêtement extérieur"),
        "scope": ("Arrange scaffold access for your cladding contractor to replace a damaged panel or repair a section of siding on a low-rise commercial building.", "Prévoyez un échafaudage pour l’entrepreneur qui doit remplacer un panneau abîmé ou réparer une section de parement sur un bâtiment commercial de faible hauteur."),
        "details": ("Mark the panel and the adjacent trims that need to come off. Give the panel dimensions and identify the route from unloading.", "Situez le panneau et les moulures voisines à retirer. Indiquez les dimensions du panneau et son trajet depuis le point de déchargement."),
        "planning": ("The replacement panel may be wider than the damaged area. Ask the installer which edges they need to reach for the fasteners and where they plan to receive the replacement piece.", "Le panneau de remplacement peut dépasser la zone endommagée. Demandez à l’installateur quels bords il doit atteindre pour accéder aux fixations et où il prévoit réceptionner le panneau neuf."),
        "faq": (
            (("Does a corner panel change the brief?", "Que faut-il préciser pour un panneau d’angle?"),
             ("Photograph both sides of the corner and give the length of each return. Indicate whether both sides need to be accessible at the same time.", "Photographiez les deux faces de l’angle et mesurez chaque retour. Précisez si l’entrepreneur doit pouvoir atteindre les deux faces en même temps.")),
            (("Is handling the replacement panel included?", "La manutention du panneau neuf est-elle comprise?"),
             ("Identify who will deliver and handle the panel, and what equipment they plan to use. Those arrangements need to be agreed separately from the scaffold access.", "Précisez qui livrera et manutentionnera le panneau ainsi que le matériel prévu. Ces modalités sont à convenir séparément de l’accès par échafaudage.")),
        ),
    },
    "acoustic-panels": {
        "slug_fr": "panneaux-acoustiques",
        "service": "interior",
        "name": ("High-wall acoustic panel access", "Accès aux panneaux acoustiques en hauteur"),
        "scope": ("Plan scaffold access for a finishes contractor replacing acoustic panels high on an auditorium, meeting-room or commercial interior wall.", "Planifiez l’accès en hauteur pour l’entrepreneur en finition qui remplace des panneaux acoustiques sur le mur d’une salle de spectacle, de réunion ou d’un autre local commercial."),
        "details": ("Number the panels on a wall photo and show any fixed seating, platform steps or floor-level cabinets below them.", "Numérotez les panneaux sur une photo du mur et situez les sièges fixes, les marches d’estrade et les armoires sous la zone visée."),
        "planning": ("Replacement panels may need space to lift clear of their brackets. Give the installer’s panel size and the clearance to the ceiling, especially at the top row.", "Il faut parfois soulever les panneaux pour les dégager de leurs supports. Indiquez les dimensions fournies par l’installateur et le dégagement sous le plafond, surtout pour la rangée supérieure."),
        "faq": (
            (("Do you need the height from the stage or the aisle?", "Faut-il mesurer depuis la scène ou l’allée?"),
             ("Measure from the surface directly below each panel group. If the floor steps down, mark that change on the sketch.", "Mesurez depuis la surface au sol qui se trouve à l’aplomb de chaque groupe de panneaux. Si le plancher change de niveau, indiquez-le sur le croquis.")),
            (("Can work be planned between room bookings?", "Peut-on prévoir les travaux entre les réservations de la salle?"),
             ("Send the time the room becomes available and the next booking. Include the installer’s expected work duration so setup and removal can be reviewed together.", "Indiquez l’heure à laquelle la salle se libère et celle de la prochaine réservation. Précisez la durée de l’intervention pour qu’on puisse aussi prévoir le montage et le démontage.")),
        ),
    },
}


EXAMPLES = {
    "glazing-bay": {
        "city": "toronto",
        "asset": "glazing-bay",
        "name": ("Two days of glazing above a Toronto shop", "Deux jours de vitrerie au-dessus d’un commerce à Toronto"),
        "brief": (
            "A glazier needs to replace two upper panes. The tenant wants to keep the adjacent customer entrance open, and the glass delivery has its own time slot.",
            "Un vitrier doit remplacer deux vitres en hauteur. Le locataire souhaite garder l’entrée voisine ouverte et la livraison du verre est prévue à une heure précise.",
        ),
        "request": (
            "Send a front-on photo with the two panes marked, the proposed two-day rental and the time the glass arrives. Identify which doorway the tenant needs.",
            "Joignez une photo de face en indiquant les deux vitres, les deux jours de location souhaités et l’heure de livraison du verre. Précisez quelle porte doit rester accessible.",
        ),
        "review": (
            "The quote can set out the bay position, the proposed erection and pickup windows, and any change to the rental if glazing takes a third day.",
            "La soumission peut préciser l’emplacement de la travée, les plages de montage et de reprise ainsi que les modalités de prolongation si les travaux prennent une troisième journée.",
        ),
    },
    "masonry-repointing": {
        "city": "hamilton",
        "asset": "masonry-access",
        "name": ("Brick repairs beside a Hamilton loading bay", "Réparation de briques près d’un quai de livraison à Hamilton"),
        "brief": (
            "A mason plans to repoint two stretches of wall on a low-rise commercial building. The longer stretch borders a lane the tenant uses for deliveries.",
            "Un maçon prévoit refaire les joints de deux sections du mur d’un petit immeuble commercial. La plus longue section longe une voie utilisée par le locataire pour ses livraisons.",
        ),
        "request": (
            "Mark both stretches on a wide photo, estimate their lengths and list the regular delivery times. Show where scaffold components could be unloaded.",
            "Indiquez les deux sections sur une photo d’ensemble, estimez leur longueur et précisez l’horaire habituel des livraisons. Montrez où le matériel pourrait être déchargé.",
        ),
        "review": (
            "Ask for the scaffold layout and dates for each stretch so the mason and tenant can review the delivery lane and any extra visits before agreeing on the work.",
            "Demandez la configuration et les dates prévues pour chaque section. Le maçon et le locataire pourront ainsi examiner l’accès au quai et les visites supplémentaires avant de convenir des travaux.",
        ),
    },
    "atrium-lighting": {
        "city": "ottawa",
        "asset": "atrium-lighting",
        "name": ("An evening lighting change in an Ottawa atrium", "Remplacement de luminaires en soirée dans un atrium à Ottawa"),
        "brief": (
            "An electrician needs access to a group of lights over the lobby floor. The building manager can reserve part of the atrium after reception closes.",
            "Un électricien doit atteindre plusieurs luminaires au-dessus du hall. La gestionnaire de l’immeuble peut réserver une partie de l’atrium après la fermeture de l’accueil.",
        ),
        "request": (
            "Photograph the fixtures and the material route from the service door. Note the narrowest doorway, the floor finish and the time reception reopens.",
            "Photographiez les luminaires et le trajet du matériel depuis la porte de service. Précisez la largeur de la porte la plus étroite, le revêtement de sol et l’heure de réouverture de l’accueil.",
        ),
        "review": (
            "Review the proposed work positions and whether setup, the electrician’s work and dismantling fit the evening window. Confirm arrangements for daytime access if a second visit is needed.",
            "Vérifiez les emplacements proposés et le temps prévu pour le montage, le travail de l’électricien et le démontage. Convenez des accès à maintenir le jour si une deuxième visite est nécessaire.",
        ),
    },
}


def package_quote_url(page, slug, city=None):
    query = urlencode({"package": slug, "service": OFFERINGS[slug]["service"]})
    fragment = "#" + urlencode({"city": city}) if city else ""
    return f'{page.url("quote")}?{query}{fragment}'


def package_quote_link(page, slug, text, city=None):
    offering = OFFERINGS[slug]
    label = escape(f'{text} — {offering["name"][page.i]}', quote=True)
    return (f'<a href="{escape(package_quote_url(page, slug, city), quote=True)}" '
            f'class="textlink" aria-label="{label}">{escape(text)}</a>')


SEARCH_TERMS = {
    "glazing-bay": ("replace storefront glass display windows glaziers glazing",
                    "remplacer changer une vitre vitrine vitriers vitrerie verre"),
    "masonry-repointing": ("tuckpointing tuck pointing repointing brick repair bricks mortar joints bricklaying",
                           "réparer un mur de briques rejointoyer refaire les joints réparation de maçonnerie mortier"),
    "sign-band": ("exterior signage install replace storefront signs sign installer",
                  "installer remplacer enseigne extérieure affichage commercial signalisation"),
    "window-sealant": ("caulking recaulk recaulking caulk reseal resealing window seals",
                       "calfeutrer calfeutrage calfeutreurs remplacer le scellant des fenêtres réfection des joints"),
    "cladding-repair": ("replace repair damaged siding panels exterior finish",
                        "réparation remplacer des panneaux de revêtement extérieur bardage"),
    "stairwell-painting": ("repaint stairwell walls painters stairs staircase landing",
                           "repeindre peinture murs cage escaliers peintres palier"),
    "atrium-lighting": ("change changing replace light bulbs lightbulbs lamps lighting fixtures electricians",
                        "changer remplacer ampoules lampes luminaires éclairage électriciens"),
    "lobby-ceiling": ("replace overhead suspended drop ceiling tiles access hatch",
                      "changer remplacer dalles plafond suspendu trappe de visite hall"),
    "acoustic-panels": ("replace acoustic sound panels auditorium soundproofing",
                        "installer remplacer panneaux acoustiques auditorium insonorisation"),
    "facade-platforms": ("connected exterior platforms continuous scaffold bays",
                         "plateformes reliées façade rangée de travées continues"),
    "interior-tower": ("fixed indoor tower stationary scaffold platform",
                       "tour fixe intérieure plateforme d’échafaudage stationnaire"),
}


def _entry(page, slug, offering):
    title = offering["name"][page.i]
    quote = package_quote_link(page, slug, page.t("Request this scope", "Demander une soumission"))
    keywords = escape(SEARCH_TERMS.get(slug, ("", ""))[page.i], quote=True)
    return f"""<article class="scope-option" id="{slug}" data-search-terms="{keywords}">
<h3>{page.link(slug, title)}</h3><p>{offering["scope"][page.i]}</p>
{quote}</article>"""


def render_configuration_compare(page):
    t = page.t
    exterior, interior = "facade-platforms", "interior-tower"
    columns = []
    settings = (
        (exterior,
         t("Access along a row of storefront windows or several sections of masonry.",
           "Travaux le long d’une rangée de vitrines ou de plusieurs sections de maçonnerie."),
         t("Distance from the first work point to the last, approximate work height, and any gaps or corners.",
           "Distance entre le premier et le dernier point de travail, hauteur approximative et présence d’interruptions ou d’angles."),
         t("Show the unloading point, entrances along the frontage and the hours each must stay open.",
           "Indiquez le point de déchargement, les entrées le long de la façade et les heures où chacune doit rester ouverte."),
         t("Request façade platforms", "Demander des plateformes en façade")),
        (interior,
         t("A fixed work position below an overhead fixture or a group of high wall panels.",
           "Poste de travail fixe sous un luminaire ou devant un groupe de panneaux muraux en hauteur."),
         t("Approximate work height, clear floor space below the task and the narrowest door on the route.",
           "Hauteur de travail approximative, espace libre au sol et largeur de la porte la plus étroite sur le trajet."),
         t("Trace the route from the delivery entrance. Note tight turns, freight elevator bookings and occupied areas.",
           "Décrivez le trajet depuis l’entrée de livraison, les virages serrés, les réservations du monte-charge et les zones occupées."),
         t("Request an interior tower", "Demander une tour intérieure")),
    )
    for slug, setting, measurements, delivery, quote_label in settings:
        details = (
            (t("Work area", "Zone de travail"), setting),
            (t("What to measure", "Mesures à prendre"), measurements),
            (t("Delivery and access", "Livraison et accès"), delivery),
        )
        rows = "".join(f"<div><dt>{label}</dt><dd>{body}</dd></div>" for label, body in details)
        columns.append(f'''<article class="configuration-option">
<h3>{page.link(slug, style="textlink")}</h3><dl>{rows}</dl>
{package_quote_link(page, slug, quote_label)}</article>''')
    return f'''<details id="compare-configurations" class="configuration-compare">
<summary><h2>{t("Compare installed configurations", "Comparer les configurations avec montage")}</h2></summary>
<div class="configuration-columns">{"".join(columns)}</div></details>'''


def render_catalogue(page):
    t = page.t
    groups = (
        ("exterior", t("Exterior trade access", "Accès pour travaux extérieurs"),
         t("Choose the part of the façade your contractor needs to reach.", "Choisissez la partie de la façade que votre entrepreneur doit atteindre.")),
        ("interior", t("Interior trade access", "Accès pour travaux intérieurs"),
         t("Match the scope to the task overhead and the space available below.", "Précisez les travaux à faire en hauteur et l’espace disponible au sol.")),
        ("equipment", t("Scaffold equipment configurations", "Configurations d’échafaudage"),
         t("Request these equipment options with delivery, erection and removal. We confirm the layout, site suitability and availability in the written quote.",
           "Demandez ces configurations avec livraison, montage et démontage. Nous vérifions la configuration, sa compatibilité avec le chantier et sa disponibilité avant de les confirmer dans la soumission.")),
    )
    jump = " ".join(f'<a href="#{key}">{title}</a>' for key, title, _ in groups)
    sections = []
    for key, title, description in groups:
        cards = []
        for slug, offering in OFFERINGS.items():
            group = "equipment" if offering.get("equipment") else offering["service"]
            if key == group:
                cards.append(_entry(page, slug, offering))
        sections.append(f"""<section class="scope-group" id="{key}"><h2>{title}</h2><p>{description}</p>
<div class="scope-options">{"".join(cards)}</div></section>""")
    return f"""<section class="frame planning-intro"><div>{page.intro()}
<a class="button primary catalogue-start" href="#packages">{t("Find an access package", "Trouver un forfait d’accès")}</a></div>{page.photo("overview", hero=True)}</section>
<div class="frame scope-catalogue" id="packages" data-catalogue>
<nav class="scope-jump" aria-label="{t("Catalogue sections", "Sections du catalogue")}">{jump}</nav>
<div class="scope-finder" hidden>
<div><label for="scope-search">{t("Find a package", "Trouver un forfait")}</label>
<input type="search" id="scope-search" placeholder="{t("Try brick repair or light bulbs", "Réparer des briques ou calfeutrer")}" aria-controls="scope-results"></div>
<div><label for="scope-category">{t("Category", "Catégorie")}</label>
<select id="scope-category" aria-controls="scope-results"><option value="">{t("All categories", "Toutes les catégories")}</option>
{"".join(f'<option value="{key}">{name}</option>' for key, name, _ in groups)}</select></div>
<div class="scope-feedback"><span role="status" aria-live="polite" id="scope-count"></span>
<button type="button" id="scope-reset" hidden>{t("Clear filters", "Effacer les filtres")}</button></div>
<p id="scope-empty" hidden>{page.link("quote", t("Request a quote for another scaffold setup", "Demander une soumission pour une autre configuration d’échafaudage"), "textlink")}</p></div>
{render_configuration_compare(page)}
<div id="scope-results">
{"".join(sections)}
</div>
<div class="service-resources">{page.link("examples", t("See project examples", "Voir les exemples de projets"), "textlink")}
{page.link("checklist", style="textlink")}</div>
</div><script src="{asset_url('catalogue.js')}" defer></script>"""


def render_related(page, service):
    group = ((slug, offering) for slug, offering in OFFERINGS.items() if offering["service"] == service)
    links = "".join(
        f'<li>{page.link(slug, offering["name"][page.i], "textlink")}</li>'
        for slug, offering in group
    )
    title = page.t("Exterior scaffold options", "Options d’échafaudage extérieur") if service == "exterior" else page.t("Interior scaffold options", "Options d’échafaudage intérieur")
    return f"""<section class="frame scope-related"><h2>{title}</h2><ul>{links}</ul></section>"""


def render_package(page):
    slug = page.key
    offering = OFFERINGS[slug]
    questions = "".join(
        f'<details><summary>{escape(question[page.i])}</summary><p>{escape(answer[page.i])}</p></details>'
        for question, answer in offering["faq"]
    )
    t = page.t
    cities = " ".join(quote_city_locations(page.lang))
    return f"""<section class="frame planning-intro package-intro" data-city-options="{escape(cities)}" data-city-quote-path="{page.url('quote')}">
<div>{page.intro()}{page.quote()}</div>{page.photo("package-" + slug, hero=True)}</section>
<section class="frame package-planning"><h2>{t("What to include in your request", "Renseignements à fournir")}</h2>
<div><p>{escape(offering["details"][page.i])}</p><p>{escape(offering["planning"][page.i])}</p>
{page.link("checklist", style="textlink")}</div></section>
<section class="faq"><div class="frame faq-inner"><h2>{t("Planning questions", "Questions de planification")}</h2>
<div>{questions}</div></div></section>
{package_city_examples(page)}
<nav class="frame package-nav" aria-label="{t("Related scaffold services", "Services d’échafaudage connexes")}">
{page.link(offering["service"], style="textlink")}
{page.link("catalogue", t("Compare all access packages", "Comparer tous les forfaits"), "textlink")}</nav>"""


def package_city_examples(page):
    examples = []
    for key, guide in CITY_PAGES.items():
        for number, example in enumerate(guide["examples"], start=1):
            if example["package"] == page.key:
                town = city_name(guide, page.lang)
                if "city" in example:
                    town = example["city"].capitalize()
                label = f'{town} · {example["title"][page.i]}'
                examples.append((town, page.link(key, label, "textlink", f"#project-{number}")))
    if not examples:
        return ""
    items = [f"<li>{link}</li>" for _, link in sorted(examples)]
    more = ""
    if len(items) > 3:
        count = len(items) - 3
        summary = (page.t("Show one more example", "Voir un autre exemple") if count == 1 else
                   page.t(f"Show {count} more examples", f"Voir les {count} autres exemples"))
        more = f'<details><summary>{summary}</summary><ul>{"".join(items[3:])}</ul></details>'
    return f'''<section class="frame package-examples"><h2>{page.t("Ontario planning examples", "Exemples de planification en Ontario")}</h2>
<ul>{"".join(items[:3])}</ul>{more}</section>'''


def local_example_finder(page):
    t = page.t
    city_names = quote_city_locations(page.lang)
    cities = {}
    by_package = {}
    for guide_slug, guide in CITY_PAGES.items():
        for number, example in enumerate(guide["examples"], start=1):
            city_slug = example.get("city", guide_slug)
            city = city_names[city_slug].removesuffix(", ON")
            cities[city_slug] = city
            title = example["title"][page.i]
            package = example["package"]
            guide_link = page.link(guide_slug, title, "local-example-link", f"#project-{number}")
            quote_url = escape(package_quote_url(page, package, city_slug), quote=True)
            quote_label = t("Request a similar setup", "Demander une configuration semblable")
            quote_context = escape(f"{quote_label} · {city} · {title}", quote=True)
            row = f'''<li data-example-city="{escape(city_slug)}"><div>
<span class="local-example-city">{escape(city)}</span>{guide_link}</div>
<a class="textlink" href="{quote_url}" aria-label="{quote_context}">{quote_label}</a></li>'''
            by_package.setdefault(package, []).append((city, title, row))

    city_options = "".join(f'<option value="{escape(slug)}">{escape(name)}</option>'
                           for slug, name in sorted(cities.items(), key=lambda item: item[1].casefold()))
    package_options = []
    groups = []
    for slug in sorted(by_package, key=lambda key: OFFERINGS[key]["name"][page.i].casefold()):
        name = escape(OFFERINGS[slug]["name"][page.i])
        package_options.append(f'<option value="{slug}">{name}</option>')
        rows = "".join(row for _, _, row in sorted(by_package[slug]))
        groups.append(f'''<details data-example-group="{slug}"><summary>{name}</summary>
<ul>{rows}</ul></details>''')

    return f'''<section class="frame local-examples" id="local-examples" aria-labelledby="local-examples-title">
<h2 id="local-examples-title">{t("Ontario project examples", "Exemples de projets en Ontario")}</h2>
<p>{t("Browse fictional jobs by type of access. Open an example for local site details, or request a quote for a similar setup.", "Parcourez les scénarios fictifs par type d’accès. Consultez un exemple pour connaître les particularités du chantier ou demandez une soumission pour une configuration semblable.")}</p>
<div class="example-filters" hidden>
<label for="example-city">{t("City", "Ville")}<select id="example-city" aria-controls="example-results">
<option value="">{t("All cities", "Toutes les villes")}</option>{city_options}</select></label>
<label for="example-package">{t("Type of access", "Type d’accès")}<select id="example-package" aria-controls="example-results">
<option value="">{t("All types", "Tous les types")}</option>{"".join(package_options)}</select></label>
<div class="example-feedback"><span id="example-count" role="status"></span>
<button id="example-reset" type="button" hidden>{t("Clear filters", "Effacer les filtres")}</button></div></div>
<p id="example-empty" hidden>{t("Choose another city or type of access to see more examples.", "Choisissez une autre ville ou un autre type d’accès pour voir des exemples.")}</p>
<div id="example-results">{"".join(groups)}</div></section>'''


def render_examples(page):
    t = page.t
    cards = []
    for slug, example in EXAMPLES.items():
        city_slug = example["city"]
        city_guide = CITY_PAGES[city_slug]
        city = city_name(city_guide, page.lang)
        location = city_guide.get("in_city_fr", f"à {city}")
        guide = page.link(city_slug, t(f"Scaffolding guide for {city}", f"Guide des échafaudages {location}"), "textlink")
        quote = package_quote_link(page, slug, t("Request a similar setup", "Demander une configuration semblable"), city_slug)
        label = OFFERINGS[slug]["name"][page.i]
        cards.append(f"""<article class="example-story" id="{slug}">
{page.photo(example["asset"], hero=not cards)}<div class="example-text">
<h2>{example["name"][page.i]}</h2><p>{example["brief"][page.i]}</p>
<dl><dt>{t("What to send", "Renseignements à fournir")}</dt><dd>{example["request"][page.i]}</dd>
<dt>{t("What to review in the quote", "À vérifier dans la soumission")}</dt><dd>{example["review"][page.i]}</dd></dl>
<div class="example-actions">{quote}{guide}{page.link(slug, label, "textlink", "#" + urlencode({"city": city_slug}))}</div></div></article>""")
    return f"""<section class="frame project-examples">{page.intro()}
<a class="textlink local-examples-jump" href="#local-examples">{t("Find an Ontario project example", "Trouver un exemple de projet en Ontario")}</a>
{"".join(cards)}</section>{local_example_finder(page)}<script src="{asset_url('examples.js')}" defer></script>"""
