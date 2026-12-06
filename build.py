"""Build the bilingual static site for local preview or public hosting."""
import argparse
from html import escape
import json
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
from urllib.parse import urlencode
from xml.etree import ElementTree as ET

from assets import ASSETS, asset_url
from city_content import CITY_PAGES, city_name
from city_landing import render_city
from site_data import (
    BRAND, DOMAIN, FAQ, LANGUAGES, PAGES, PHONE_DISPLAY, PHONE_E164, PROCESS, QUOTE_EMAIL,
    RELEASE_PAGES, ROUTES, SERVICE_COUNTRY, SERVICES,
)
from quote_flow import render_quote
from quote_worksheet import render_quote_worksheet
from safety_guide import render_safety_guide, safety_article
from site_checklist import render_checklist
from geography import render_area, render_ontario
from offerings import OFFERINGS, package_quote_url, render_catalogue, render_examples, render_package, render_related

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'dist'
CANDIDATE_OUT = ROOT / 'dist-release'
SEARCH_EXCLUDED = {'quote', 'privacy', '404'}
WORDMARK = "brand/crossbrace-reverse.svg"
FOOTER_LOGO = "brand/crossbrace.svg"
FOOTER_LETTERING = "brand/crossbrace-footer-type.svg"
ORGANIZATION_LOGO = "brand/crossbrace.png"
SOCIAL_CARD = "brand/social.png"


def scene_descriptions():
    return json.loads((ROOT / "media-manifest.json").read_text(encoding="utf-8"))


class Page:
    def __init__(self, key, lang, release_candidate=False, descriptions=None):
        self.key = key
        self.lang = lang
        self.i = int(lang == "fr")
        self.release_candidate = release_candidate
        self.pages = RELEASE_PAGES if release_candidate else PAGES
        self.descriptions = descriptions
        self.scenes = {}

    def t(self, en, fr):
        return fr if self.i else en

    def url(self, key):
        return ROUTES[key][self.i]

    def title(self, key):
        return self.pages[key][0][self.i]

    def link(self, key, label=None, style="", query=""):
        return f'<a class="{style}" href="{self.url(key)}{query}">{escape(label or self.title(key))}</a>'

    def quote_url(self, service=""):
        if self.key in OFFERINGS:
            return package_quote_url(self, self.key)
        url = self.url("quote")
        if service:
            url += "?" + urlencode({"service": service})
        if self.key in CITY_PAGES:
            url += "#" + urlencode({"city": self.key})
        return url

    def quote(self, service=""):
        label = self.t("Request a quote", "Demander une soumission")
        return f'<a class="button primary" href="{escape(self.quote_url(service))}">{label}</a>'

    def navigation_quote_url(self):
        if self.key == "quote":
            return "#main"
        return self.quote_url(self.key if self.key in SERVICES else "")

    def wordmark(self, artwork=WORDMARK):
        label = self.t(f"{BRAND} home", f"{BRAND} – Accueil")
        return (f'<a class="wordmark" href="{self.url("home")}" aria-label="{label}">'
                f'<img src="{asset_url(artwork)}" width="389" height="89" alt="{BRAND}"></a>')

    def photo(self, asset, hero=False, panorama=False):
        if self.key in CITY_PAGES:
            slot = f"{self.key}-guide"
        elif asset == f"package-{self.key}":
            slot = asset
        else:
            slot = f"{self.key}-{asset}"
        scene = f"{slot}-{self.lang}"
        if self.descriptions is None:
            self.descriptions = scene_descriptions()
        label = self.descriptions.get(scene)
        if not isinstance(label, str) or not label.strip():
            raise ValueError(f"Missing localized image description for {scene}")
        if scene in self.scenes:
            raise ValueError(f"The image {scene} appears twice on {self.url(self.key)}")
        self.scenes[scene] = label
        base = f'/assets/scenes/{scene}'
        loading = 'fetchpriority="high" loading="eager"' if hero else 'loading="lazy"'
        sizes = "(max-width: 760px) 100vw, (max-width: 1250px) 65vw, 830px" if hero else "(max-width: 760px) 100vw, (max-width: 1250px) 50vw, 600px"
        classes = f"photo {asset}"
        if panorama:
            sizes = "100vw"
            classes += " panorama-photo"
        return f'<figure class="{classes}"><img src="{base}.webp" srcset="{base}-720.webp 720w, {base}.webp 1440w" sizes="{sizes}" {loading} width="1440" height="960" alt="{escape(label, quote=True)}"></figure>'

    def header(self):
        locales = [f'<a lang="{code}-CA" hreflang="{code}-CA" data-locale-switch href="{ROUTES[self.key][j]}"' +
                   (' aria-current="true"' if self.i == j else '') + f'>{code.upper()}</a>' for j, code in enumerate(LANGUAGES)]
        active = self.key
        if self.key in SERVICES or self.key in OFFERINGS or self.key in ("catalogue", "checklist"):
            active = "services"
        elif self.key in CITY_PAGES or self.key == "ontario":
            active = "area"
        links = []
        for key, label in (("services", "Services"), ("examples", self.t("Projects","Projets")),
                           ("area", self.t("Service area","Territoire desservi"))):
            href = "#services" if self.key == "home" and key == "services" else self.url(key)
            current = ' aria-current="page"' if key == self.key else ' class="current"' if key == active else ''
            links.append(f'<a href="{href}"{current}>{label}</a>')
        return f'''<a class="skip" href="#main">{self.t("Skip to content","Aller au contenu")}</a>
<header class="mast"><div class="mast-inner">{self.wordmark()}
<button class="menu-toggle" type="button" aria-controls="site-navigation" aria-expanded="false">Menu</button>
<nav id="site-navigation" class="site-nav" aria-label="{self.t("Main navigation","Navigation principale")}">{''.join(links)}</nav>
<div class="utilities"><nav class="languages" aria-label="{self.t("Language","Langue")}">{''.join(locales)}</nav>
<a class="nav-quote" href="{escape(self.navigation_quote_url())}" aria-label="{self.t("Request a quote","Demander une soumission")}">{self.t("Get a quote","Soumission")}</a>
</div></div></header>'''

    def footer(self):
        t = self.t
        quick_links = (("home", t("Home", "Accueil")), ("about", t("About us", "À propos")),
                       ("examples", t("Project examples", "Exemples de projets")),
                       ("buyers", t("Buyer guide", "Guide d’achat")),
                       ("area", t("Service area", "Territoire desservi")),
                       ("ontario", t("Ontario city guides", "Villes de l’Ontario")))
        service_links = (("services", t("All services", "Tous les services")),
                         ("exterior", t("Storefronts & façades", "Devantures et façades")),
                         ("interior", t("Interior scaffolding", "Échafaudages intérieurs")),
                         ("catalogue", t("Access packages", "Forfaits d’accès")),
                         ("checklist", t("Site visit checklist", "Liste de visite de chantier")),
                         ("safety", t("Scaffold safety", "Sécurité des échafaudages")))

        def link_list(links):
            return "".join(f"<li>{self.link(key, label)}</li>" for key, label in links)

        return f'''<footer id="footer" class="site-footer"><div class="frame">
<div class="footer-columns">
<div class="footer-brand">{self.wordmark(FOOTER_LOGO)}
<p>{t("Commercial scaffold rentals across Canada, with delivery, installation, dismantling and pickup.", "Location d’échafaudages commerciaux partout au Canada, avec livraison, montage, démontage et reprise.")}</p></div>
<nav aria-labelledby="footer-quick"><h2 id="footer-quick">{t("Quick links", "Liens rapides")}</h2>
<ul>{link_list(quick_links)}</ul></nav>
<nav aria-labelledby="footer-services"><h2 id="footer-services">Services</h2>
<ul>{link_list(service_links)}</ul></nav>
<div class="footer-contact"><h2>Contact</h2><ul>
<li><a class="business-phone" href="tel:{PHONE_E164}">{t("Call", "Appelez le")} {PHONE_DISPLAY}</a></li>
<li><a href="{escape(self.navigation_quote_url())}">{t("Request a quote", "Demander une soumission")}</a></li></ul></div>
</div>
<p class="footer-divider">{t("Proudly made in Canada", "Une marque fièrement créée au Canada")}</p>
<img class="footer-lettering" src="{asset_url(FOOTER_LETTERING)}" width="589" height="41" alt="" loading="lazy">
<div class="footer-fineprint"><small>{t("© 2026 Scaffold Services. All rights reserved.", "© 2026 Scaffold Services. Tous droits réservés.")}</small>
{self.link("privacy", t("Privacy", "Confidentialité"))}
<small>{t("Canada · Commercial scaffolding", "Canada · Échafaudages commerciaux")}</small></div>
</div></footer>'''

    def service_cards(self):
        options = [
            ("exterior", "facade",
             self.t("Scaffold access for storefront glazing, brickwork and exterior finishes.", "Des échafaudages pour la vitrerie, la maçonnerie et les finis extérieurs."),
             self.t("Explore exterior access", "Voir le service extérieur")),
            ("interior", "interior",
             self.t("Reach ceilings, fixtures and finishes above lobbies, atriums and stairwells.", "Accédez aux plafonds, aux luminaires et aux finis des halls, des atriums et des cages d’escalier."),
             self.t("Explore interior access", "Voir le service intérieur")),
            ("catalogue", "glazing-bay",
             self.t("Compare installed configurations for glazing bays, signs and maintenance work.", "Comparez les configurations avec montage pour les vitrines, les enseignes et les travaux d’entretien."),
             self.t("Compare access packages", "Comparer les forfaits"))]
        cards = []
        heading = "h2" if self.key == "services" else "h3"
        for key, asset, description, link in options:
            title = self.title(key) if key != "catalogue" else self.t("Access packages & equipment", "Forfaits d’accès et matériel")
            cards.append(f'''<article class="service-card">{self.photo(asset)}<div><{heading}>{title}</{heading}><p>{description}</p>{self.link(key,link,"textlink")}</div></article>''')
        return '<div class="service-grid">'+''.join(cards)+'</div>'

    def steps(self):
        icons = (
            '<path d="M11 7H7v22h18V7h-4M12 4h8v6h-8zM11 17h10m-10 5h7"/>',
            '<path d="M8 3h12l6 6v11m-6-17v7h6M8 3v26h8m-4-14h9m-9 5h4m3 5 3 3 7-8"/>',
            '<path d="M2 7h17v16H9m-7 0h2m15-11h6l5 6v5h-3m-8 0h3M22 15v3h7"/><circle cx="7" cy="24" r="3"/><circle cx="24" cy="24" r="3"/>',
        )
        items = ''.join(f'<li><svg aria-hidden="true" viewBox="0 0 32 32">{icons[index]}</svg><h3>{title[self.i]}</h3><p>{text[self.i]}</p></li>'
                        for index, (title, text) in enumerate(PROCESS))
        return f'<section class="process"><div class="frame"><h2>{self.t("From enquiry to pickup","De la demande à la reprise")}</h2><ol>{items}</ol></div></section>'

    def cta(self):
        return f'<section class="action-strip"><div class="frame"><h2>{self.t("Tell us what you need to reach.","Qu’avez-vous besoin d’atteindre?")}</h2>{self.quote()}</div></section>'

    def panorama(self):
        t = self.t
        photo = self.photo(t("storefront", "facade"), hero=True, panorama=True)
        packages = (
            ("glazing-bay", t("Storefront glazing", "Vitrines"),
             '<rect x="3" y="4" width="18" height="16" rx="1"/><path d="M3 9h18M10 9v11"/>'),
            ("masonry-repointing", t("Masonry access", "Maçonnerie"),
             '<rect x="2" y="5" width="20" height="14" rx="1"/><path d="M2 12h20M8 5v7m7 0v7"/>'),
            ("atrium-lighting", t("Atrium lighting", "Éclairage d’atrium"),
             '<path d="M9 17c0-3-3.5-4-3.5-8a6.5 6.5 0 0 1 13 0c0 4-3.5 5-3.5 8zM9.5 20h5m-4 2h3"/>'),
            ("stairwell-painting", t("Stairwell painting", "Cages d’escalier"),
             '<rect x="3" y="3" width="14" height="6" rx="1.5"/><path d="M17 6h3v6l-8 2v2"/><rect x="10" y="16" width="4" height="6" rx="1"/>'),
        )
        links = ''.join(
            f'<a href="{self.url(slug)}"><span class="panorama-icon"><svg aria-hidden="true" viewBox="0 0 24 24" '
            f'fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{icon}</svg></span><span>{label}</span></a>'
            for slug, label, icon in packages
        )
        return f'''<section class="panorama-hero" aria-labelledby="panorama-title">{photo}
<div class="home-width panorama-inner"><div class="panorama-copy">
<p class="panorama-kicker">{t("Commercial rental · Canada", "Location commerciale · Canada")}</p>
<h1 id="panorama-title"><span class="panorama-line">{t("Scaffold access", "Un échafaudage")}</span>
<span class="panorama-line">{t("for storefronts", "pour vos façades")}</span>
<em class="panorama-line">{t("and interiors.", "et vos intérieurs.")}</em></h1>
<p class="panorama-lede">{t("From delivery to dismantling, we plan access around your trade and the doors that need to stay open.", "De la livraison au démontage, nous planifions l’accès selon vos travaux et les entrées à garder ouvertes.")}</p>
{self.quote()}</div>
<nav class="panorama-scopes" aria-label="{t("Access packages", "Forfaits d’accès")}">{links}</nav></div></section>'''

    def home(self):
        t = self.t
        panorama = self.panorama()
        services = (
            ("exterior", t("facade", "exterior-service"), t("Exterior access", "Accès extérieur"),
             t("Reach a storefront or low-rise façade while planning around entrances and deliveries.",
               "Accédez à une devanture ou à une façade de faible hauteur en tenant compte des entrées et des livraisons."),
             (("glazing-bay", t("Storefront glazing", "Vitrines")),
              ("masonry-repointing", t("Brick repointing", "Rejointoiement")),
              ("sign-band", t("Shop signs", "Enseignes")))),
            ("interior", "interior", t("Interior access", "Accès intérieur"),
             t("Reach high walls and ceilings around stairs, furniture and occupied spaces.",
               "Accédez aux murs en hauteur et aux plafonds en tenant compte des escaliers, du mobilier et des espaces occupés."),
             (("atrium-lighting", t("Atrium lighting", "Éclairage d’atrium")),
              ("stairwell-painting", t("Stairwell painting", "Peinture en cage d’escalier")),
              ("lobby-ceiling", t("Lobby ceilings", "Plafonds de hall")))),
        )
        cards = []
        for key, asset, label, summary, tasks in services:
            task_links = "".join(f"<li>{self.link(slug, task)}</li>" for slug, task in tasks)
            cards.append(f'''<div class="home-service-choice"><a class="home-service" href="{self.url(key)}" aria-labelledby="home-{key}" aria-describedby="home-{key}-summary">
{self.photo(asset)}
<div class="home-service-caption"><h3 id="home-{key}">{label}</h3><p id="home-{key}-summary">{summary}</p></div></a>
<ul class="home-service-tasks" aria-labelledby="home-{key}">{task_links}</ul></div>''')
        resources = (
            ("catalogue", t("Compare access packages", "Comparer les forfaits"),
             t("Match the platform to the trade and the work area.", "Choisissez une configuration selon les travaux et la zone à atteindre.")),
            ("ontario", t("Find your Ontario city", "Trouver ma ville en Ontario"),
             t("Use local examples to plan entrances and deliveries.", "Planifiez les accès et les livraisons à partir d’exemples locaux.")),
            ("area", t("Check another Canadian city", "Vérifier une autre ville au Canada"),
             t("Check delivery and crew availability for your site.", "Vérifiez les disponibilités pour la livraison et le montage sur votre chantier.")),
            ("buyers", t("Prepare your quote request", "Préparer ma demande"),
             t("Gather site measurements, access hours and rental dates.", "Rassemblez les mesures, les heures d’accès et les dates de location souhaitées.")),
        )
        links = ''.join(f'<li><a href="{self.url(key)}"><strong>{label}</strong><span>{summary}</span></a></li>'
                        for key, label, summary in resources)
        planning_photo = self.photo(t("planning", "storefront"))
        examples = (
            ("glazing-bay", t("Upper windows of a Toronto shop", "Vitrines en hauteur à Toronto"),
             t("A glazier needs two days to replace two panes while customers use the adjoining entrance.",
               "Un vitrier prévoit deux jours pour remplacer deux vitres. La clientèle continue d’utiliser l’entrée voisine.")),
            ("atrium-lighting", t("After hours in an Ottawa atrium", "En soirée dans un atrium à Ottawa"),
             t("An electrician needs to reach pendant lights above reception before the lobby reopens.",
               "Un électricien doit atteindre les luminaires suspendus au-dessus de l’accueil avant la réouverture du hall.")),
        )
        stories = []
        for asset, label, summary in examples:
            stories.append(f'''<a class="home-project" href="{self.url("examples")}#{asset}" aria-labelledby="home-{asset}">
{self.photo(asset)}<div><h3 id="home-{asset}">{label}</h3><p>{summary}</p></div></a>''')
        faqs = ''.join(f'<details><summary>{q[self.i]}</summary><p>{a[self.i]}</p></details>' for q, a in FAQ)
        return f'''{panorama}<section class="home-selector" id="services" aria-labelledby="home-question"><div class="home-width">
<div class="home-intro"><h2 id="home-question">{t("Where do you need access?", "Où faut-il un échafaudage?")}</h2>
<p>{t("We rent commercial scaffolding across Canada. Our service includes delivery, installation, dismantling and pickup.", "Nous louons des échafaudages commerciaux partout au Canada. Notre service comprend la livraison, le montage, le démontage et la reprise.")}<br>{self.link("about", t("Proudly made in Canada", "Une marque fièrement créée au Canada"))}</p></div>
<div class="home-services">{"".join(cards)}</div></div></section>
<section class="home-planning" aria-labelledby="home-planning-title"><div class="home-width home-planning-grid">
<h2 id="home-planning-title">{t("Plan your rental.", "Préparez votre location.")}</h2>
<ul class="home-resources">{links}</ul>{planning_photo}</div></section>
<section class="home-examples" aria-labelledby="home-examples-title"><div class="home-width">
<div class="home-examples-intro"><div><h2 id="home-examples-title">{t("Project examples", "Exemples de projets")}</h2>
<p>{t("These fictional projects show how opening hours and the delivery route shape a scaffold request.", "Ces projets fictifs montrent comment les heures d’ouverture et le trajet de livraison influencent la demande de soumission.")}</p></div>
{self.link("examples", t("Find examples by city and type of work", "Trouver des exemples par ville et par type de travaux"), "textlink", "#local-examples")}</div>
<div class="home-projects">{"".join(stories)}</div></div></section>
<section class="faq"><div class="home-width faq-inner"><h2>{t("Before you request a quote", "Avant de demander une soumission")}</h2><div>{faqs}</div></div></section>{self.cta()}'''

    def intro(self, key=None):
        key = key or self.key
        return f'<div class="page-intro"><h1>{self.title(key)}</h1><p>{self.pages[key][1][self.i]}</p></div>'

    def planning_intro(self, controls=""):
        return f'<section class="frame planning-intro"><div>{self.intro()}{controls}</div>{self.photo("planning", hero=True)}</section>'

    def detail(self):
        exterior = self.key == "exterior"
        if exterior:
            bullets = [
                self.t("Length of frontage and approximate height of the glazing, masonry or finish work.", "Longueur de la façade et hauteur approximative des vitrines, de la maçonnerie ou des finis à atteindre."),
                self.t("Where a delivery vehicle can unload and how materials reach the façade.", "Endroit où le véhicule peut décharger et trajet du matériel jusqu’à la façade."),
                self.t("Doorways used by customers, delivery hours and access that needs to stay open.", "Portes utilisées par la clientèle, heures de livraison et accès qui doivent rester ouverts.")]
            ex = self.t("Replacing upper storefront glazing over two days? A wide photo of the frontage and a view of the shop entrance let us discuss access with your glazing crew.","Deux jours de travaux pour remplacer le vitrage au-dessus d’une devanture? Une vue de la façade et de l’entrée nous aidera à planifier l’accès avec votre équipe de vitriers.")
        else:
            bullets = [
                self.t("The task above the lobby, atrium or stairwell and any approximate work height.", "Nature des travaux au-dessus du hall, de l’atrium ou de l’escalier et hauteur approximative, si elle est connue."),
                self.t("Unloading point, door clearances, stairs or lift access along the indoor route.", "Point de déchargement, largeur libre des portes, escaliers ou ascenseur sur le trajet."),
                self.t("Floor finishes, occupied areas and access times agreed with building management.", "Revêtements de sol, espaces occupés et heures d’accès convenues avec la gestion de l’immeuble.")]
            ex = self.t("Changing lights over an atrium? Include a photo looking up at the fixtures and one looking back toward the delivery entrance.","Vous remplacez des luminaires dans un atrium? Ajoutez une photo des appareils en hauteur et une vue du trajet vers l’entrée de livraison.")
        body = ''.join(f'<li>{s}</li>' for s in bullets)
        return f'''<section class="detail-hero frame"><div>{self.intro()}<p>{ex}</p>{self.quote(self.key)}</div>{self.photo("facade" if exterior else "interior",True)}</section>
<section class="frame text-grid"><div><h2>{self.t("What to include","Renseignements à fournir")}</h2><ul>{body}</ul>{self.link("checklist", style="textlink")}</div><div><h2>{self.t("What affects the quote","Ce qui influence le prix")}</h2><p>{self.t("Transport depends on the delivery location and unloading route. Erection and dismantling depend on the access layout and the time available on site. Rental duration is listed separately. If the job runs longer, ask us to review the extension and pickup date.","Le transport dépend du lieu de livraison et du trajet de déchargement. Le montage et le démontage dépendent de la configuration et des heures d’accès. La durée de location est indiquée séparément. Si les travaux se prolongent, nous révisons avec vous la durée et la date de reprise.")}</p></div></section>
{render_related(self,self.key)}
<section class="frame reading"><h2>{self.t("What happens next","Après votre demande")}</h2><p>{self.t("We check the site details and crew availability, follow up on open questions and prepare a written scope. Your trade carries out the repair or maintenance. Installation dates are agreed after you review the quote.","Nous vérifions les détails et la disponibilité de l’équipe, précisons les points en suspens et préparons une soumission écrite. Votre entrepreneur effectue la réparation ou l’entretien. Nous convenons des dates de montage après l’examen de la soumission.")}</p><p>{self.link("safety", self.t("Review scaffold safety requirements before booking", "Consulter les exigences de sécurité avant de réserver"), "textlink")}</p>{self.quote(self.key)}</section>'''

    def buyers(self):
        groups = [
            (self.t("For the trade estimator","Pour la personne qui estime les travaux"),
             [self.t("Describe the trade task and what the crew must reach. An approximate height and frontage are enough for the first enquiry.","Décrivez le travail et les éléments à atteindre. Pour une première demande, une hauteur et une longueur de façade approximatives suffisent."),
              self.t("Estimate the rental duration and flag any other trade that needs the same work area.","Estimez la durée de location et signalez les autres corps de métier qui doivent accéder à la même zone."),
              self.t("Photograph the work face and the unloading route. Note the available setup and removal windows.","Photographiez la zone de travail et le trajet de déchargement. Indiquez les plages possibles pour le montage et le démontage.")]),
            (self.t("For the property manager","Pour le gestionnaire immobilier"),
             [self.t("Identify tenant entrances, shared paths, deliveries and any times when the area must stay accessible.","Indiquez les entrées des occupants, les passages communs, les livraisons et les heures où l’accès doit être maintenu."),
              self.t("List floor finishes, door clearances and any after-hours access request. Confirm who can admit the crew.","Précisez les revêtements de sol, la largeur libre des portes et les besoins en dehors des heures d’ouverture. Indiquez qui accueillera l’équipe."),
              self.t("Tell us if the work dates or sequence change before dismantling so we can review the schedule together.","Avisez-nous d’un changement de dates ou de séquence avant le démontage pour que nous puissions réviser le calendrier avec vous.")])]
        cards = ''.join('<article><h2>'+h+'</h2><ul>'+''.join('<li>'+b+'</li>' for b in items)+'</ul></article>' for h,items in groups)
        t = self.t
        ontario_guidance = t("https://www.ontario.ca/page/hazards-construction-sector",
                             "https://www.ontario.ca/fr/page/dangers-dans-le-secteur-de-la-construction")
        resources = f'''<section class="frame reading" aria-labelledby="buyer-resources">
<h2 id="buyer-resources">{t("Site planning resources", "Ressources pour préparer le chantier")}</h2>
<p>{self.link("safety", style="textlink")}<br>{t("Check which rules apply to your project and download the guide to use at your next site meeting.", "Vérifiez les règles applicables à votre projet et téléchargez le guide pour votre prochaine réunion de chantier.")}</p>
<p>{self.link("checklist", style="textlink")}<br>{t("Take this sheet on site to record the unloading route, entrances, working hours and views the estimator needs.", "Apportez cette fiche sur place pour noter le trajet de déchargement, les entrées, les heures de travail et les photos utiles à l’estimation.")}</p>
<p>{self.link("worksheet", style="textlink")}<br>{t("Print the worksheet when you have two written quotes. Compare what each supplier includes, when extra charges apply and who arranges pickup.", "Imprimez la grille lorsque vous avez deux soumissions. Comparez ce que chaque fournisseur inclut, les frais supplémentaires possibles et qui organise la reprise du matériel.")}</p>
<p>{self.link("catalogue", t("Installed scaffold options", "Options d’échafaudage avec montage"), "textlink")}<br>{t("Compare access for a single storefront bay, a longer façade or a work area inside the building.", "Comparez les options pour une seule vitrine, une longue façade ou une zone de travail à l’intérieur.")}</p>
<p><a class="textlink" href="{ontario_guidance}">{t("Ontario construction hazards", "Dangers dans le secteur de la construction en Ontario")}</a><br>{t("Review the province’s guidance on falls from heights with the person coordinating safety on your Ontario project.", "Consultez les renseignements de la province sur les chutes de hauteur avec la personne responsable de la sécurité de votre chantier ontarien.")}</p>
<p><a class="textlink" href="https://www.osha.gov/scaffolding" hreflang="en">{t("U.S. OSHA scaffolding overview", "Échafaudages aux États-Unis — OSHA (en anglais)")}</a><br>{t("For U.S. projects, OSHA lists scaffold hazards and links to the federal standards by industry.", "Pour les chantiers aux États-Unis, l’OSHA présente les dangers liés aux échafaudages et les normes fédérales par secteur.")}</p>
</section>'''
        return self.planning_intro()+f'<div class="frame text-grid buyers-grid">{cards}</div>'+resources+self.cta()

    def privacy(self):
        if self.release_candidate:
            email = f'<a href="mailto:{QUOTE_EMAIL}">{QUOTE_EMAIL}</a>'
            policy = f'<a href="https://formspree.io/legal/privacy-policy/">{self.t("Formspree’s privacy policy", "Politique de confidentialité de Formspree (en anglais)")}</a>'
            return f'''<section class="frame reading">{self.intro()}
<h2>{self.t("What you send", "Renseignements transmis")}</h2>
<p>{self.t("We ask for your name, email address or phone number, the project city or postal code and a description of the work. You can also include your company, preferred contact language, service or access package, site constraints, timing, rental duration and approximate work height.", "Nous vous demandons votre nom, votre courriel ou numéro de téléphone, la ville ou le code postal du chantier et une description des travaux. Vous pouvez préciser le nom de votre entreprise, votre langue de communication, le service ou le forfait souhaité, les contraintes d’accès, les dates, la durée de location et la hauteur de travail approximative.")}</p>
<h2>{self.t("Who receives the request?", "Qui reçoit la demande?")}</h2>
<p>{self.t("When you submit the form, your browser sends your entries, any photos you attach and the form language to Formspree. Formspree processes the submission for Scaffold Services. We use it to review access and availability, prepare your quote and contact you about the project.", "Lorsque vous envoyez le formulaire, votre navigateur transmet à Formspree vos réponses, les photos que vous joignez et la langue du formulaire. Formspree traite la demande pour Scaffold Services. Nous utilisons ces renseignements pour évaluer les accès, vérifier les disponibilités, préparer votre soumission et communiquer avec vous au sujet du chantier.")}</p>
<p>{self.t("Formspree may collect technical information such as your IP address and browser type to operate and protect its service. It may process information in the United States and other countries where it operates.", "Formspree peut recueillir des renseignements techniques, comme votre adresse IP et le type de navigateur, pour assurer le fonctionnement et la sécurité de son service. Le traitement des renseignements peut avoir lieu aux États-Unis et dans d’autres pays où Formspree exerce ses activités.")} {policy}.</p>
<h2>{self.t("Changing the form language", "Changement de langue")}</h2>
<p>{self.t("If you switch languages while filling out the form, your browser temporarily keeps a draft in this tab so you can continue in the other language.", "Si vous changez de langue pendant que vous remplissez le formulaire, votre navigateur conserve temporairement un brouillon dans cet onglet pour vous permettre de poursuivre dans l’autre langue.")}</p>
<h2>{self.t("Project photos and privacy questions", "Photos du chantier et questions de confidentialité")}</h2>
<p>{self.t("Attaching photos is optional. Choose photos that show the work area, and leave out identifiable people and confidential documents. For questions about your information or to request a correction, email", "L’ajout de photos est facultatif. Choisissez des photos de la zone de travail en évitant les personnes identifiables et les documents confidentiels. Pour toute question sur vos renseignements ou pour demander une correction, écrivez à")} {email}.</p></section>'''
        pairs = [
            (self.t("What the preview receives","Renseignements reçus dans l’aperçu"),self.t("Use sample details and photos when trying the form. A submission includes the name, contact method, location and scope you enter, together with any optional details and photos you choose to send. Avoid identifiable people and confidential site documents.","Utilisez des coordonnées et des photos fictives pour essayer le formulaire. La demande comprend le nom, le moyen de contact, le lieu et la description du projet ainsi que les précisions et photos que vous choisissez de joindre. Évitez les personnes identifiables et les documents confidentiels.")),
            (self.t("Where test requests go","Destination des demandes d’essai"),self.t("The local preview receiver saves each accepted test request and its attachments in a private temporary folder outside the website. Only someone with access to that folder on the preview computer can review it. No email is sent to a scaffold operator.","L’aperçu local enregistre les demandes acceptées et leurs pièces jointes dans un dossier temporaire privé, à l’extérieur du site. Seule une personne ayant accès à ce dossier sur l’ordinateur d’essai peut les consulter. Aucun courriel n’est envoyé à un exploitant.")),
            (self.t("Storage and drafts","Conservation et brouillons"),self.t("The receiver clears its temporary folder when the preview server shuts down normally. An interrupted shutdown can leave files for the preview operator to remove. While you complete the form, your browser can carry a draft between languages in the same tab. The preview uses no marketing or analytics scripts.","Le dossier temporaire est effacé à l’arrêt normal du serveur. Après une interruption imprévue, la personne responsable de l’aperçu peut devoir effacer les fichiers. Pendant la saisie, le navigateur peut conserver un brouillon lors d’un changement de langue dans le même onglet. L’aperçu n’utilise aucun outil de marketing ou d’analyse d’audience."))]
        return '<section class="frame reading">'+self.intro()+''.join(f'<h2>{h}</h2><p>{p}</p>' for h,p in pairs)+'</section>'

    def content(self):
        if self.key in OFFERINGS:
            return render_package(self)
        if self.key in CITY_PAGES:
            return render_city(self)
        if self.key in SERVICES:
            return self.detail()
        if self.key == "quote":
            return render_quote(self.lang, self.release_candidate)
        if self.key == "checklist":
            return render_checklist(self)
        if self.key == "worksheet":
            return render_quote_worksheet(self)
        if self.key == "safety":
            return render_safety_guide(self)
        if self.key == "services":
            resources = (
                self.link("catalogue", self.t("Compare access packages and equipment", "Comparer les forfaits d’accès et le matériel"), "textlink"),
                self.link("examples", self.t("Browse project examples", "Consulter les exemples de projets"), "textlink"),
                self.link("checklist", style="textlink"),
                self.link("safety", style="textlink"),
            )
            return '<section class="frame service-index">'+self.intro()+self.service_cards()+'<div class="service-resources">'+''.join(resources)+'</div></section>'+self.steps()+self.cta()
        if self.key == "about":
            return f'''{self.planning_intro()}<section class="frame reading"><h2>{self.t("What we coordinate","Ce que nous coordonnons")}</h2><p>{self.t("Scaffold Services is the point of contact for the rental, delivery, erection, dismantling and pickup of commercial scaffolding. Your contractor handles the glazing, painting, repair or maintenance work.","Scaffold Services coordonne la location, la livraison, le montage, le démontage et la reprise des échafaudages commerciaux. Votre entrepreneur effectue les travaux de vitrerie, de peinture, de réparation ou d’entretien.")}</p><p>{self.t("Share the work area, rental period and access constraints. We confirm crew availability and agree the scope with you in writing before scheduling.","Décrivez la zone de travail, la durée de location et les contraintes d’accès. Nous confirmons la disponibilité de l’équipe et convenons avec vous par écrit de la portée des travaux avant de fixer les dates.")}</p></section>{self.steps()}{self.cta()}'''
        if self.key == "404":
            return '<section class="frame reading">'+self.intro()+self.link("home",self.t("Back to home","Retour à l’accueil"),"button primary")+'</section>'
        if self.key in ("area", "ontario", "catalogue", "examples"):
            render = {"area": render_area, "ontario": render_ontario, "catalogue": render_catalogue, "examples": render_examples}
            return render[self.key](self)
        return {"home":self.home,"buyers":self.buyers,"privacy":self.privacy}[self.key]()

    def render(self):
        self.scenes.clear()
        content = self.content()
        if self.scenes:
            cover, alt = next(iter(self.scenes.items()))
            image, width, height = f"/assets/scenes/{cover}.webp", 1440, 960
        else:
            image, width, height, alt = asset_url(SOCIAL_CARD), 1200, 630, BRAND
        title = escape(self.title(self.key)) + " | " + BRAND
        desc = escape(self.pages[self.key][1][self.i],quote=True)
        canonical = DOMAIN+self.url(self.key)
        meta = ''
        crumb = ''
        if self.key != "404":
            meta = f'<link rel="canonical" href="{canonical}">'+''.join(f'<link rel="alternate" hreflang="{LANGUAGES[code]}" href="{DOMAIN}{path}">' for code,path in zip(LANGUAGES,ROUTES[self.key]))
            org = {"@type":"Organization","@id":DOMAIN+"/#organization","name":BRAND,"url":DOMAIN+"/",
                   "logo": DOMAIN + asset_url(ORGANIZATION_LOGO), "telephone": PHONE_E164,
                   "areaServed": {"@type": "Country", "name": SERVICE_COUNTRY}}
            graph = [org]
            if self.key != "home":
                parents = {"ontario": "area", "catalogue": "services", "checklist": "services", "worksheet": "buyers", "safety": "buyers", **dict.fromkeys(SERVICES, "services"), **dict.fromkeys(CITY_PAGES, "ontario")}
                parents.update(dict.fromkeys(OFFERINGS, "catalogue"))
                parts = [self.key]
                while parts[0] in parents:
                    parts.insert(0, parents[parts[0]])
                parts.insert(0, "home")
                labels = [self.t("Home","Accueil") if k=="home" else self.title(k) for k in parts]
                if self.key in CITY_PAGES:
                    labels[-2:] = ["Ontario", city_name(CITY_PAGES[self.key], self.lang)]
                items = [{"@type":"ListItem","position":n+1,"name":label,"item":DOMAIN+self.url(k)} for n,(label,k) in enumerate(zip(labels,parts))]
                graph.append({"@type":"BreadcrumbList","itemListElement":items})
                crumb = '<nav class="crumb frame" aria-label="'+self.t("Breadcrumb","Fil d’Ariane")+'">'+'<span aria-hidden="true">/</span>'.join(self.link(k,label) if k!=self.key else f'<span aria-current="page">{label}</span>' for k,label in zip(parts,labels))+'</nav>'
            if self.key in SERVICES or self.key in OFFERINGS:
                graph.append({"@type":"Service","name":self.title(self.key),"provider":{"@id":org["@id"]},"url":canonical})
            if self.key == "safety":
                graph.append(safety_article(self, org["@id"]))
            if self.key in CITY_PAGES:
                guide = CITY_PAGES[self.key]
                cities = [{"@type": "City", "name": name} for name in guide.get("municipalities", (city_name(guide, self.lang),))]
                graph.append({"@type":"WebPage","name":self.title(self.key),"url":canonical,
                              "inLanguage":LANGUAGES[self.lang],"about":cities if len(cities) > 1 else cities[0]})
            if self.key == "catalogue":
                graph.append({"@type": "ItemList", "name": self.title("catalogue"), "itemListElement": [
                    {"@type": "ListItem", "position": n, "name": item["name"][self.i], "url": DOMAIN + self.url(slug)}
                    for n, (slug, item) in enumerate(OFFERINGS.items(), start=1)
                ]})
            meta += '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@graph":graph},ensure_ascii=False)+'</script>'
        scoped_css = ""
        if self.key in CITY_PAGES:
            scoped_css = "cities.css"
        elif self.key == "home":
            scoped_css = "home-selector.css"
        elif self.key == "checklist":
            scoped_css = "checklist.css"
        elif self.key == "worksheet":
            scoped_css = "quote-worksheet.css"
        elif self.key == "safety":
            scoped_css = "safety-guide.css"
        elif self.key in (*SERVICES, "catalogue", "examples") or self.key in OFFERINGS:
            scoped_css = "offerings.css"
        if scoped_css:
            scoped_css = f'<link rel="stylesheet" href="{asset_url(scoped_css)}">'
        if self.key == "catalogue":
            scoped_css += f'<link rel="stylesheet" href="{asset_url("catalogue.css")}">'
        if self.key == "examples":
            scoped_css += f'<link rel="stylesheet" href="{asset_url("examples.css")}">'
        robots = "index,follow" if self.release_candidate and self.key not in SEARCH_EXCLUDED else "noindex,nofollow"
        referrer = "strict-origin-when-cross-origin" if self.release_candidate and self.key == "quote" else "no-referrer"
        body_class = ' class="panorama-home"' if self.key == "home" else ''
        home_script = f'<script src="{asset_url("panorama.js")}" defer></script>' if self.key == "home" else ''
        return f'''<!doctype html>
<html lang="{LANGUAGES[self.lang]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="{robots}"><meta name="referrer" content="{referrer}">
<title>{title}</title><meta name="description" content="{desc}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:locale" content="{LANGUAGES[self.lang].replace('-','_')}"><meta property="og:url" content="{canonical}">
<meta property="og:image" content="{DOMAIN}{image}"><meta property="og:image:width" content="{width}"><meta property="og:image:height" content="{height}"><meta property="og:image:alt" content="{escape(alt, quote=True)}">{meta}
<link rel="icon" href="/assets/brand/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{asset_url('site.css')}">{scoped_css}<link rel="preload" href="/assets/fonts/zalando-sans-expanded-900.woff2" as="font" type="font/woff2" crossorigin><script src="{asset_url('site.js')}" defer></script>{home_script}</head>
<body{body_class}>{self.header()}<main id="main" tabindex="-1">{crumb}{content}</main>{self.footer()}</body></html>'''


def add_sitemap_entry(sitemap, page):
    if page.key == "404" or (page.release_candidate and page.key in SEARCH_EXCLUDED):
        return
    entry = ET.SubElement(sitemap, "url")
    ET.SubElement(entry, "loc").text = DOMAIN + page.url(page.key)
    if page.release_candidate:
        for locale, path in zip(LANGUAGES.values(), ROUTES[page.key]):
            ET.SubElement(entry, "xhtml:link", rel="alternate", hreflang=locale, href=DOMAIN + path)
        for scene in page.scenes:
            photo = ET.SubElement(entry, "image:image")
            ET.SubElement(photo, "image:loc").text = f"{DOMAIN}/assets/scenes/{scene}.webp"


def build(release_candidate=False):
    output = CANDIDATE_OUT if release_candidate else OUT
    descriptions = scene_descriptions()
    used_scenes = set()
    with TemporaryDirectory(prefix="scaffold-build-",dir=ROOT) as tmp:
        stage = Path(tmp)
        shutil.copytree(ROOT / 'public', stage, dirs_exist_ok=True)
        versioned_assets = [*ASSETS.glob("*.css"), *ASSETS.glob("*.js"),
                            ASSETS / WORDMARK, ASSETS / FOOTER_LOGO, ASSETS / FOOTER_LETTERING,
                            ASSETS / ORGANIZATION_LOGO, ASSETS / SOCIAL_CARD]
        for source in versioned_assets:
            shutil.copy2(source, stage / asset_url(source.relative_to(ASSETS)).lstrip("/"))
        if not release_candidate:
            shutil.copytree(ROOT / 'design', stage / 'design')
        namespaces = {"xmlns": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        if release_candidate:
            namespaces["xmlns:image"] = "http://www.google.com/schemas/sitemap-image/1.1"
            namespaces["xmlns:xhtml"] = "http://www.w3.org/1999/xhtml"
        sitemap = ET.Element("urlset", namespaces)
        for key in ROUTES:
            for lang in LANGUAGES:
                page = Page(key,lang,release_candidate,descriptions)
                route = page.url(key)
                dest = stage / route.strip("/") / "index.html"
                dest.parent.mkdir(parents=True,exist_ok=True)
                dest.write_text(page.render(),encoding="utf-8")
                for scene in page.scenes:
                    if scene in used_scenes:
                        raise ValueError(f"The image {scene} is reused on {route}")
                    used_scenes.add(scene)
                    for filename in (f"{scene}.webp", f"{scene}-720.webp"):
                        if not (stage / "assets" / "scenes" / filename).is_file():
                            raise FileNotFoundError(f"Missing responsive image {filename} for {route}")
                add_sitemap_entry(sitemap, page)
        ET.ElementTree(sitemap).write(stage/"sitemap.xml",encoding="utf-8",xml_declaration=True)
        rules = f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n" if release_candidate else "User-agent: *\nDisallow: /\n"
        (stage/"robots.txt").write_text(rules,encoding="utf-8")
        if release_candidate:
            for config in (Path('.htaccess'), Path('fr/.htaccess')):
                shutil.copy2(ROOT / 'deploy' / 'whc' / config, stage / config)
        if output.exists():
            shutil.rmtree(output)
        stage.rename(output)
    print(f"Built {len(ROUTES)*len(LANGUAGES)} bilingual page paths in {output}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--release-candidate", action="store_true", help="Write public search settings to dist-release/ for pre-launch review.")
    build(parser.parse_args().release_candidate)
