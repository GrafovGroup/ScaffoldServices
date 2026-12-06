"""Printable site visit worksheet for commercial scaffold enquiries."""
from html import escape

from assets import asset_url


def render_checklist(page):
    t = page.t

    def writing_lines(labels):
        return "".join(f'<div class="visit-field">{escape(label)}<span aria-hidden="true"></span></div>'
                       for label in labels)

    def checkboxes(labels):
        return '<ul class="visit-checks">' + "".join(
            f'<li><label><input type="checkbox"> <span>{escape(label)}</span></label></li>'
            for label in labels
        ) + '</ul>'

    project_fields = (
        t("Site address and city", "Adresse du chantier et ville"),
        t("Site contact and phone", "Personne à joindre et téléphone"),
        t("Trade and work to be done", "Corps de métier et travaux prévus"),
        t("Work area and approximate height (ft or m)", "Zone de travail et hauteur approximative (pi ou m)"),
        t("Requested dates and rental duration", "Dates souhaitées et durée de location"),
        t("Hours available for setup, work and removal", "Heures disponibles pour le montage, les travaux et le démontage"),
    )
    route_fields = (
        t("Unloading point and route to the work area", "Point de déchargement et trajet jusqu’à la zone de travail"),
        t("Doors, walkways or occupied rooms to keep open", "Portes, passages ou locaux occupés à garder accessibles"),
    )
    exterior = (
        t("Mark the wall section and its approximate length.", "Indiquer la partie du mur visée et sa longueur approximative."),
        t("Note steps, slopes, canopies or window wells along the wall.", "Repérer les marches, pentes, marquises ou margelles au pied du mur."),
        t("Mark each position the trade needs to reach.", "Indiquer chaque endroit que l’entrepreneur doit atteindre."),
    )
    interior = (
        t("Record the narrowest door width and any tight turns.", "Noter la largeur de la porte la plus étroite et les virages serrés."),
        t("Note freight elevator dimensions and booking times.", "Noter les dimensions du monte-charge et les plages de réservation."),
        t("Identify stairs, fixed furniture and floors to protect.", "Repérer les escaliers, le mobilier fixe et les planchers à protéger."),
    )
    photos = (
        t("Wide view of the work area", "Vue d’ensemble de la zone de travail"),
        t("Detail of the work location", "Détail de l’endroit à atteindre"),
        t("Route from the unloading point", "Trajet depuis le déchargement"),
    )
    return f'''<article class="visit-sheet frame" aria-labelledby="visit-title">
<header class="visit-head">
<p class="visit-print-brand">ScaffoldServices.ca</p>
<h1 id="visit-title">{t("Site visit checklist", "Liste de visite de chantier")}</h1>
<p>{t("Print this sheet to take on site. Record what you can see from the floor or ground and mark estimates as approximate.", "Imprimez cette fiche pour la visite. Notez ce que vous pouvez observer depuis le sol ou le plancher et indiquez les mesures approximatives.")}</p>
<button id="visit-print" class="button" type="button" hidden>{t("Print checklist", "Imprimer la liste")}</button>
<noscript><p>{t("Use your browser’s Print command to print this sheet.", "Utilisez la commande Imprimer de votre navigateur pour imprimer cette fiche.")}</p></noscript>
<p class="visit-guide">{page.link("safety", t("Read the scaffold safety guide before the visit", "Consulter le guide de sécurité avant la visite"), "textlink")}</p>
</header>
<div class="visit-body">
<section><h2>{t("Project and timing", "Projet et horaire")}</h2>
<div class="visit-fields">{writing_lines(project_fields)}</div></section>
<section><h2>{t("Access to the work area", "Accès à la zone de travail")}</h2>
<div class="visit-fields">{writing_lines(route_fields)}</div></section>
<div class="visit-conditions">
<section><h2>{t("Exterior work", "Travaux extérieurs")}</h2>{checkboxes(exterior)}</section>
<section><h2>{t("Interior work", "Travaux intérieurs")}</h2>{checkboxes(interior)}</section>
</div>
<section><h2>{t("Optional photos", "Photos facultatives")}</h2>
<p>{t("Photograph from ground or floor level. Keep people and confidential documents out of the frame.", "Prenez les photos depuis le sol ou le plancher. Gardez les personnes et les documents confidentiels hors du cadre.")}</p>
<div class="visit-photos">{checkboxes(photos)}</div></section>
<section><h2>{t("Notes or sketch", "Notes ou croquis")}</h2>
<div class="visit-notes" aria-hidden="true"></div></section>
<p class="visit-paper-link">{t("Quote form", "Formulaire de soumission")} · ScaffoldServices.ca{page.url("quote")}</p>
</div></article>
<script src="{asset_url("checklist.js")}" defer></script>'''
