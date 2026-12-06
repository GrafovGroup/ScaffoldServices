"""Bilingual source material for the scaffold safety guide and its printable edition."""

REVIEWED = "2026-12-06"

SOURCES = {
    "directory": (
        ("CCOHS directory of safety regulators", "Répertoire des organismes de prévention du CCHST"),
        ("https://www.ccohs.ca/oshanswers/information/govt.html",
         "https://www.cchst.ca/oshanswers/information/govt.html"),
    ),
    "federal-scope": (
        ("Canada Labour Code, Part II, s. 123", "Code canadien du travail, partie II, art. 123"),
        ("https://laws-lois.justice.gc.ca/eng/acts/L-2/section-123.html",
         "https://laws-lois.justice.gc.ca/fra/lois/L-2/section-123.html"),
    ),
    "federal-scaffolds": (
        ("Canada Occupational Health and Safety Regulations, s. 3.10",
         "Règlement canadien sur la santé et la sécurité au travail, art. 3.10"),
        ("https://laws-lois.justice.gc.ca/eng/regulations/SOR-86-304/section-3.10.html",
         "https://laws-lois.justice.gc.ca/fra/reglements/DORS-86-304/section-3.10.html"),
    ),
    "nova-scotia": (
        ("Nova Scotia Workplace Health and Safety Regulations, s. 23.3(1)",
         "Règlement de la Nouvelle-Écosse, par. 23.3(1) (en anglais)"),
        ("https://novascotia.ca/just/regulations/regs/ohsworkplace.htm",
         "https://novascotia.ca/just/regulations/regs/ohsworkplace.htm"),
    ),
    "ontario-falls": (
        ("Ontario Construction Projects, ss. 26–26.3", "Chantiers de construction (Ontario), art. 26–26.3"),
        ("https://www.ontario.ca/laws/regulation/910213#BK8",
         "https://www.ontario.ca/lois/reglement/910213#BK8"),
    ),
    "ontario-training": (
        ("Ontario training regulation 297/13, ss. 6–10", "Formation en Ontario, règl. 297/13, art. 6–10"),
        ("https://www.ontario.ca/laws/regulation/130297",
         "https://www.ontario.ca/lois/reglement/130297"),
    ),
    "ontario-scaffolds": (
        ("Ontario Construction Projects, ss. 126–135", "Chantiers de construction (Ontario), art. 126–135"),
        ("https://www.ontario.ca/laws/regulation/910213#BK27",
         "https://www.ontario.ca/lois/reglement/910213#BK27"),
    ),
    "ontario-inspections": (
        ("Ontario Construction Projects, s. 14(3)–(4)", "Ontario, Chantiers de construction, par. 14(3) et (4)"),
        ("https://www.ontario.ca/laws/regulation/910213#BK5",
         "https://www.ontario.ca/lois/reglement/910213#BK5"),
    ),
    "ontario-suspended": (
        ("Ontario Construction Projects, ss. 136.2, 141.2 and 141.5", "Règl. 213/91, art. 136.2, 141.2 et 141.5"),
        ("https://www.ontario.ca/laws/regulation/910213#BK28",
         "https://www.ontario.ca/lois/reglement/910213#BK28"),
    ),
}

SECTIONS = (
    {
        "title": ("Which rules apply to the job?", "Quelles règles s’appliquent au chantier?"),
        "items": (
            (
                ("Identify the regulator", "Identifier l’organisme responsable"),
                ("For an Ontario construction project under provincial jurisdiction, start with Ontario Regulation "
                 "213/91. The CCOHS directory lists provincial, territorial and federal regulators for other jobs.",
                 "En Ontario, consultez le Règlement 213/91 pour les chantiers de compétence provinciale. Le "
                 "CCHST répertorie les organismes provinciaux, territoriaux et fédéraux."),
                ("directory", "ontario-scaffolds"),
            ),
            (
                ("Confirm federal jurisdiction", "Vérifier la compétence fédérale"),
                ("Section 123 of the Canada Labour Code defines the employment covered by Part II. Where the "
                 "federal scaffolding regulation applies, a qualified person must carry out or supervise "
                 "erection, use, dismantling and removal.",
                 "L’article 123 précise les emplois visés par la partie II du Code. Lorsque le règlement fédéral "
                 "s’applique, une personne qualifiée doit effectuer "
                 "ou surveiller le montage, l’utilisation, le démontage et l’enlèvement."),
                ("federal-scope", "federal-scaffolds"),
            ),
            (
                ("Check the edition of a CSA standard", "Vérifier l’édition de la norme CSA"),
                ("Ask which standard and edition apply at the site. For example, Nova Scotia’s section 23.3(1) "
                 "specifies CSA Z797:18 (R2023), Code of practice for access scaffold, for activities including "
                 "installation, use and inspection.",
                 "En Nouvelle-Écosse, le paragraphe 23.3(1) désigne la norme CSA Z797:18 (R2023), Code of practice "
                 "for access scaffold, notamment pour l’installation, l’utilisation et l’inspection des échafaudages d’accès."),
                ("nova-scotia",),
            ),
        ),
    },
    {
        "title": ("Ontario fall protection and training", "Protection contre les chutes et formation en Ontario"),
        "items": (
            (
                ("Describe the fall exposure", "Décrire le risque de chute"),
                ("Report openings, operating machinery and water below the work. Section 26 covers these hazards "
                 "separately from falls over three metres. Before a worker uses fall arrest or a safety net, their "
                 "employer must prepare written rescue procedures under section 26.1(4).",
                 "Signalez les ouvertures, les machines en marche et l’eau sous la zone de travail. L’article 26 "
                 "distingue ces risques des chutes de plus de trois mètres. Avant l’utilisation d’un dispositif "
                 "antichute ou d’un filet, l’employeur doit établir des procédures écrites de sauvetage (par. 26.1(4))."),
                ("ontario-falls",),
            ),
            (
                ("Plan for open scaffold edges", "Prévoir les côtés ouverts de la plateforme"),
                ("Section 26.3(1) requires guardrails where a worker can reach the platform perimeter or an open "
                 "side and could fall 2.4 metres or more. For hazards covered by section 26.1, the regulation "
                 "ranks the alternatives to use when installing guardrails is impracticable.",
                 "Le paragraphe 26.3(1) exige un garde-corps si un travailleur a accès au pourtour ou à un côté "
                 "ouvert de la plateforme et risque une chute d’au moins 2,4 mètres. Pour les risques visés "
                 "à l’article 26.1, l’employeur doit prévoir le moyen de protection réalisable le mieux classé "
                 "si la pose d’un garde-corps est impraticable."),
                ("ontario-falls",),
            ),
            (
                ("Ask about training for the system in use", "Vérifier la formation sur le dispositif utilisé"),
                ("For workers covered by the working-at-heights training rule, ask the employer to confirm "
                 "recognized training is current. An Ontario-approved course is valid for three years. The employer "
                 "must also ensure workers receive training on the fall protection system and oral and written "
                 "instructions from a competent person.",
                 "Vérifiez la validité de la formation en hauteur des travailleurs visés. "
                 "Un cours approuvé par l’Ontario est valide trois ans. L’employeur veille aussi à ce qu’une "
                 "personne compétente les forme au dispositif utilisé et donne des instructions orales et écrites."),
                ("ontario-training", "ontario-falls"),
            ),
        ),
    },
    {
        "title": ("Ontario supervision and inspections", "Surveillance et inspections en Ontario"),
        "items": (
            (
                ("Name the person supervising changes", "Identifier la personne qui surveille les modifications"),
                ("Ask who will supervise the scaffold crew if a doorway or delivery route changes. Section 131 "
                 "requires a competent worker to supervise erection, alteration and dismantling.",
                 "Si une livraison impose une modification, identifiez le responsable. Seul un travailleur compétent "
                 "peut surveiller le montage, la modification et le démontage (art. 131)."),
                ("ontario-scaffolds",),
            ),
            (
                ("Confirm the inspection schedule", "Confirmer la fréquence des inspections"),
                ("Under section 14(3)–(4), the supervisor or their designated competent person inspects project "
                 "equipment, temporary supports and access routes at least weekly, and more often when the "
                 "supervisor considers it necessary.",
                 "Selon les paragraphes 14(3) et (4), le superviseur ou la personne compétente qu’il désigne "
                 "inspecte notamment le matériel, les supports provisoires et les voies d’accès au moins une "
                 "fois par semaine, et plus souvent si le superviseur le juge nécessaire."),
                ("ontario-inspections",),
            ),
            (
                ("Ask for the drawings and inspection record", "Demander les plans et l’attestation d’inspection"),
                ("Section 130 requires an engineer’s design above 15 metres from the base, or above 10 metres "
                 "for tube-and-clamp scaffolds. An engineer or the project supervisor’s designated competent "
                 "worker must inspect before use. The constructor keeps the drawings and written finding on site "
                 "while the scaffold is erected.",
                 "L’article 130 exige des plans d’ingénieur au-delà de 15 mètres depuis la base, ou de 10 mètres "
                 "pour un système de tubes et d’étriers. Avant l’utilisation, un ingénieur ou un travailleur "
                 "compétent désigné par le superviseur du chantier inspecte l’échafaudage. Le constructeur "
                 "conserve les plans et l’attestation sur le chantier tant que l’échafaudage y est monté."),
                ("ontario-scaffolds",),
            ),
        ),
    },
    {
        "title": ("Platform loads and suspended access in Ontario", "Charges et accès suspendu en Ontario"),
        "items": (
            (
                ("Describe the loads and access", "Préciser les charges et les accès"),
                ("List workers, tools and materials expected on the platform together. Sections 126(3) and 134(3) "
                 "prohibit exceeding the scaffold or platform design load. Ask where workers will get on and off. "
                 "Section 135(1) requires a means of access and protection at openings.",
                 "Précisez l’effectif, les outils et les matériaux présents simultanément. Respectez la charge prévue "
                 "pour l’échafaudage et la plateforme (par. 126(3) et 134(3)). Le paragraphe 135(1) exige un accès "
                 "et des ouvertures protégées."),
                ("ontario-scaffolds",),
            ),
            (
                ("If suspended access is proposed", "Si un accès suspendu est proposé"),
                ("For a suspended work platform system or boatswain’s chair, the owner provides the constructor "
                 "with a roof plan meeting CSA Z271-10, clause 10.1.2, approved in writing by an engineer. Before "
                 "first use on the project, the employer has a competent person assess risks and write the site "
                 "work plan and emergency rescue procedures. Separate rules cover multi-point suspended platforms.",
                 "Pour un système de plateformes suspendues ou une sellette, le propriétaire remet au constructeur "
                 "un plan du toit conforme à la norme CSA Z271-10 (art. 10.1.2), approuvé par écrit par un ingénieur. "
                 "Avant la première utilisation au chantier, l’employeur charge une personne compétente d’évaluer les "
                 "risques et de rédiger le plan propre au site et les procédures de sauvetage. Les plateformes "
                 "suspendues multipoints relèvent d’autres dispositions."),
                ("ontario-suspended",),
            ),
        ),
    },
)
