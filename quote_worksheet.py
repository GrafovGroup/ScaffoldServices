"""Printable comparison of two installed-scaffold quotes."""
from html import escape

from assets import asset_url


def render_quote_worksheet(page):
    t = page.t
    project_fields = (
        t("Project and site address", "Projet et adresse du chantier"),
        t("Trade and work area", "Corps de métier et zone de travail"),
        t("Requested work dates", "Dates souhaitées pour les travaux"),
        t("Quote needed by", "Date limite de réception des soumissions"),
    )
    criteria = (
        t("Supplier and quote number", "Fournisseur et numéro de soumission"),
        t("Work and access areas included", "Travaux et zones d’accès inclus"),
        t("Exclusions and optional items", "Exclusions et options"),
        t("Delivery date and cost", "Date et frais de livraison"),
        t("Erection date and cost", "Date et frais de montage"),
        t("Rental period and amount included", "Durée et montant de location inclus"),
        t("Extension rate and billing unit", "Tarif de prolongation et unité de facturation"),
        t("Notice, approval and fees for changes", "Préavis, approbation et frais de modification"),
        t("Dismantling date and cost", "Date et frais de démontage"),
        t("Pickup date and cost", "Date et frais de reprise du matériel"),
        t("Who obtains and pays for permits?", "Qui obtient et paie les permis?"),
        t("Who arranges and pays for drawings or inspections?", "Qui commande et paie les plans ou les inspections?"),
        t("Subtotal", "Sous-total"),
        t("Taxes", "Taxes"),
        t("Total including taxes", "Total, taxes comprises"),
    )
    fields = "".join(f'<div class="bid-project-field">{escape(label)}</div>' for label in project_fields)
    rows = "".join(f'<tr><th scope="row">{escape(label)}</th><td></td><td></td></tr>' for label in criteria)

    return f'''<article class="bid-worksheet frame" aria-labelledby="bid-title">
<header class="bid-head">
<p class="bid-print-brand">ScaffoldServices.ca</p>
<h1 id="bid-title">{escape(page.title("worksheet"))}</h1>
<p>{t("Print a copy and enter one written quote in each column. If a supplier leaves something out, write “to confirm” beside it.", "Imprimez la grille et reportez une soumission écrite dans chaque colonne. Si un renseignement manque, inscrivez « à confirmer » dans la case.")}</p>
<button type="button" class="button" data-print-sheet hidden>{t("Print worksheet", "Imprimer la grille")}</button>
<noscript><p>{t("Use your browser’s Print command to print the worksheet.", "Utilisez la commande Imprimer de votre navigateur pour imprimer la grille.")}</p></noscript>
</header>
<div class="bid-paper">
<section class="bid-project"><h2>{t("Project details", "Renseignements sur le projet")}</h2>
<div class="bid-project-fields">{fields}</div></section>
<section class="bid-example">
<h2>{t("Storefront example", "Exemple pour une devanture")}</h2>
<p>{t("A glazier needs one storefront bay for two weekdays. Both quotes cover erection. Supplier A includes Friday pickup. Supplier B leaves pickup open. Ask B for the pickup date and cost before comparing totals.", "Un vitrier doit accéder à une vitrine pendant deux jours de semaine. Les deux soumissions incluent le montage. Le fournisseur A prévoit la reprise vendredi. Le fournisseur B ne la précise pas. Demandez-lui la date et les frais de reprise avant de comparer les totaux.")}</p>
</section>
<table class="bid-table">
<caption>{t("Compare the written quotes", "Comparer les soumissions écrites")}</caption>
<colgroup><col class="bid-criterion"><col><col></colgroup>
<thead><tr><th scope="col">{t("Item to compare", "Élément à comparer")}</th><th scope="col">{t("Supplier A", "Fournisseur A")}</th><th scope="col">{t("Supplier B", "Fournisseur B")}</th></tr></thead>
<tbody>{rows}</tbody></table>
<section class="bid-notes"><h2>{t("Questions to resolve before booking", "Points à clarifier avant de réserver")}</h2>
<div aria-hidden="true"></div></section>
</div></article>
<script src="{asset_url('checklist.js')}" defer></script>'''
