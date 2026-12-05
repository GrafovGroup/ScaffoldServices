"""Render an Ontario project-planning guide from its bilingual city record."""
from html import escape

from city_content import CITY_PAGES, city_name
from offerings import package_quote_link


def render_city(page):
    guide = CITY_PAGES[page.key]
    i = page.i
    t = page.t
    city = escape(guide["city"])
    french_location = escape(guide.get("in_city_fr", "à " + city_name(guide, "fr")))
    municipalities = guide.get("municipalities", ())
    context = ""
    if municipalities:
        slugs = " ".join(name.lower() for name in municipalities)
        context = f' data-guide-municipalities="{escape(slugs)}"'
    examples = []
    for example in guide["examples"]:
        quote = package_quote_link(page, example["package"], t("Request a similar setup", "Demander une configuration semblable"), city=example.get("city", page.key))
        examples.append(f'''<article>
<h3>{escape(example["title"][i])}</h3><p>{escape(example["body"][i])}</p>{quote}</article>''')
    checklist = ''.join(f'<li>{escape(item[i])}</li>' for item in guide["checklist"])
    resources = []
    for resource in (guide["resource"], *guide.get("additional_resources", ())):
        resources.append(f'<p>{escape(resource["body"][i])}</p><a class="textlink" href="{escape(resource["url"][i])}">{escape(resource["title"][i])}</a>')
    return f'''<section class="frame detail-hero city-hero"{context}>
<div class="page-intro"><h1>{escape(guide["title"][i])}</h1><p>{escape(guide["intro"][i])}</p>{page.quote()}</div>
{page.photo(guide["asset"], hero=True)}</section>
<section class="city-examples"><div class="frame">
<h2>{t(f"Project examples in {city}", f"Exemples de projets {french_location}")}</h2>
<p>{t("These fictional briefs show what to include when requesting a similar setup.", "Ces scénarios fictifs illustrent les renseignements à fournir pour demander une configuration semblable.")}</p>
<div class="city-scenarios">{"".join(examples)}</div></div></section>
<section class="frame text-grid city-planning">
<div><h2>{t("What to send with your quote request", "Renseignements à joindre à votre demande")}</h2><ul>{checklist}</ul></div>
<div><h2>{t("Working near a public right-of-way", "Travaux près de la voie publique")}</h2>
{"".join(resources)}</div></section>
<section class="action-strip"><div class="frame"><div><h2>{t(f"Planning a project in {city}?", f"Un projet {french_location}?")}</h2>
<p>{t("We check equipment, crew and delivery availability for your site and dates.", "Nous vérifions la disponibilité du matériel, de l’équipe et du transport pour votre chantier aux dates souhaitées.")}</p></div>{page.quote()}</div></section>'''
