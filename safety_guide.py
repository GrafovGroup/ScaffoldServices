"""Render the online edition of the bilingual scaffold safety guide."""
from html import escape

from scaffold_safety import REVIEWED, SECTIONS, SOURCES
from site_data import DOMAIN, LANGUAGES


PDF_PATHS = ("/resources/scaffold-safety-ontario-canada.pdf",
             "/resources/securite-echafaudages-ontario-canada.pdf")


def safety_article(page, publisher_id):
    url = DOMAIN + page.url("safety")
    return {
        "@type": "Article", "@id": url + "#guide", "mainEntityOfPage": url,
        "headline": page.title("safety"), "inLanguage": LANGUAGES[page.lang],
        "publisher": {"@id": publisher_id}, "dateModified": REVIEWED,
        "citation": list(dict.fromkeys(urls[page.i] for _, urls in SOURCES.values())),
        "encoding": {"@type": "MediaObject", "encodingFormat": "application/pdf",
                     "contentUrl": DOMAIN + PDF_PATHS[page.i]},
    }


def render_safety_guide(page):
    i = page.i
    t = page.t
    numbers = {key: n for n, key in enumerate(SOURCES, 1)}
    sections = []
    contents = []
    for n, section in enumerate(SECTIONS, 1):
        title = escape(section["title"][i])
        contents.append(f'<li><a href="#section-{n}">{title}</a></li>')
        intro = f'<p>{escape(section["intro"][i])}</p>' if section.get("intro") else ""
        items = []
        for label, body, ids in section["items"]:
            citations = []
            for key in ids:
                source, url = SOURCES[key]
                name = escape(f"Source {numbers[key]} · {source[i]}", quote=True)
                citations.append(f'<a href="{escape(url[i], quote=True)}" aria-label="{name}">[{numbers[key]}]</a>')
            items.append(f'<div><h3>{escape(label[i])}</h3><p>{escape(body[i])} '
                         f'<span class="guide-cites">{" ".join(citations)}</span></p></div>')
        sections.append(f'<section aria-labelledby="section-{n}"><h2 id="section-{n}">{title}</h2>'
                        f'{intro}{"".join(items)}</section>')
    refs = "".join(f'<li><a href="{escape(url[i], quote=True)}">{escape(label[i])}</a></li>'
                   for label, url in SOURCES.values())
    ref_title = t("Sources and standards", "Sources et normes")
    return f'''<article class="frame safety-guide">
<header class="guide-intro"><h1>{escape(page.title("safety"))}</h1>
<p>{t("Before you book, identify which rules apply to the site and what the scaffold supplier and site supervisor need to confirm. Use this guide when you review a quote or plan a site visit.",
       "Avant de réserver, déterminez les règles applicables au chantier et les points à vérifier avec le fournisseur et la personne qui supervise les travaux. Consultez ce guide pour examiner une soumission ou préparer une visite.")}</p>
<a class="button" href="{PDF_PATHS[i]}" download>{t("Download the guide (PDF)", "Télécharger le guide (PDF)")}</a>
<small>{t("Sources checked", "Sources consultées le")} <time datetime="{REVIEWED}">{REVIEWED}</time></small></header>
<div class="guide-layout"><nav class="guide-contents" aria-labelledby="guide-contents-title">
<h2 id="guide-contents-title">{t("In this guide", "Dans ce guide")}</h2>
<ul>{"".join(contents)}<li><a href="#sources">{ref_title}</a></li></ul></nav>
<div class="guide-body">{"".join(sections)}
<section aria-labelledby="sources"><h2 id="sources">{ref_title}</h2><ol class="guide-sources">{refs}</ol></section>
</div></div></article>'''
