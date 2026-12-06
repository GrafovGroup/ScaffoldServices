"""Check the actual bilingual HTML output using only the Python standard library."""
import json
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
import re
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import parse_qs, urljoin, urlsplit
from xml.etree import ElementTree as ET

import build
from offerings import OFFERINGS
from site_data import DOMAIN, LANGUAGES, ROUTES, SERVICES


def webp_frame(path):
    """Read the dimensions and coded image payload, ignoring container metadata."""
    data = path.read_bytes()
    if data[:4] != b"RIFF" or data[8:12] != b"WEBP":
        raise ValueError(f"Invalid WebP header in {path}")
    index = 12
    while index + 8 <= len(data):
        kind = data[index:index + 4]
        length = int.from_bytes(data[index + 4:index + 8], "little")
        payload = data[index + 8:index + 8 + length]
        if len(payload) != length:
            raise ValueError(f"Truncated WebP chunk in {path}")
        if kind == b"VP8 " and len(payload) >= 10 and payload[3:6] == b"\x9d\x01\x2a":
            width = int.from_bytes(payload[6:8], "little") & 0x3fff
            height = int.from_bytes(payload[8:10], "little") & 0x3fff
            return width, height, sha256(payload).digest()
        if kind == b"VP8L" and len(payload) >= 5 and payload[0] == 0x2f:
            header = int.from_bytes(payload[1:5], "little")
            return (header & 0x3fff) + 1, ((header >> 14) & 0x3fff) + 1, sha256(payload).digest()
        index += 8 + length + (length % 2)
    raise ValueError(f"No still WebP image in {path}")


def city_slug(name):
    return name.lower().replace(".", "").replace(" ", "-")


def city_label(name, locale_index):
    return "Grand Sudbury" if locale_index == 1 and name == "Greater Sudbury" else name


def guide_path(slug, locale_index):
    localized_slug = "grand-sudbury" if locale_index == 1 and slug == "greater-sudbury" else slug
    return f"{ROUTES['ontario'][locale_index]}{localized_slug}/"


SINGLE_CITY_GUIDES = ("Toronto", "Mississauga", "Hamilton", "Ottawa", "Brampton",
                      "Vaughan", "Markham", "London", "Windsor", "Oakville", "Burlington",
                      "Richmond Hill", "Oshawa", "Barrie", "Kingston", "Guelph", "Cambridge",
                      "St. Catharines", "Niagara Falls", "Greater Sudbury", "Thunder Bay",
                      "Milton", "Pickering", "Ajax", "Whitby", "Brantford", "Peterborough",
                      "Newmarket", "Clarington", "Belleville", "Chatham-Kent", "Sarnia", "Sault Ste. Marie",
                      "Welland", "North Bay", "Cornwall", "Woodstock", "Quinte West", "Kawartha Lakes",
                      "Orillia", "Stratford", "Brockville", "Timmins")
GUIDE_CITIES = {city_slug(name): (name,) for name in SINGLE_CITY_GUIDES}
GUIDE_CITIES["kitchener-waterloo"] = ("Kitchener", "Waterloo")
MUNICIPALITIES = {name: slug for slug, names in GUIDE_CITIES.items() for name in names}
CITY_FRAGMENTS = {f"city={slug}" for slug in GUIDE_CITIES} | {
    f"city={city_slug(name)}" for name in MUNICIPALITIES
}
IMAGE_ORIGIN = re.compile(
    r"\b(?:illustrations?|illustrated|illustrée?s?)\b"
    r"|\b(?:AI|computer)[\s‐‑–-]+generated\b|\bgenerated (?:images?|photos?|visuals?)\b"
    r"|\b(?:images?|photos?|visuels?) (?:de synthèse|généré[es]*)\b"
    r"|\bgénéré[es]* (?:par|avec) (?:l[’']|une? )?(?:IA|intelligence artificielle)\b",
    re.IGNORECASE,
)


def visitor_text(element):
    if element.tag in {"script", "style", "template"} or "hidden" in element.attrib:
        return ""
    parts = [element.text or ""]
    for child in element:
        parts.extend((visitor_text(child), child.tail or ""))
    return " ".join(parts)


class Document(HTMLParser):
    """Turn our generated HTML into a searchable tree without an HTML dependency."""

    void = set("area base br col embed hr img input link meta param source track wbr".split())

    def __init__(self, source):
        super().__init__()
        self.tree = ET.TreeBuilder()
        self.feed(source)
        self.close()
        self.root = self.tree.close()

    def handle_starttag(self, tag, attrs):
        self.tree.start(tag, {key: value or "" for key, value in attrs})
        if tag in self.void:
            self.tree.end(tag)

    def handle_endtag(self, tag):
        if tag not in self.void:
            self.tree.end(tag)

    def handle_data(self, data):
        self.tree.data(data)


class BilingualSite(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Build in isolation so running tests never replaces a preview being served.
        folder = tempfile.TemporaryDirectory(dir=build.ROOT)
        cls.addClassCleanup(folder.cleanup)
        cls.dist = Path(folder.name) / "dist"
        with patch.object(build, "OUT", cls.dist):
            build.build()
        cls.pages = {}
        for key, pair in ROUTES.items():
            for index, route in enumerate(pair):
                source = (cls.dist / route.strip("/") / "index.html").read_text(encoding="utf-8")
                cls.pages[route] = (key, index, Document(source).root)

    def test_canonicals_reciprocal_languages_and_distinct_metadata(self):
        titles, descriptions = set(), set()
        for route, (key, index, root) in self.pages.items():
            with self.subTest(route=route):
                language = ("en-CA", "fr-CA")[index]
                self.assertEqual(root.get("lang"), language)
                head = root.find("head")
                title = head.findtext("title")
                meta = {tag.get("name", tag.get("property")): tag.get("content")
                        for tag in head.findall("meta")}
                self.assertTrue(title and meta.get("description"))
                self.assertNotIn(title, titles)
                self.assertNotIn(meta["description"], descriptions)
                titles.add(title)
                descriptions.add(meta["description"])
                self.assertEqual(meta["og:title"], title)
                self.assertEqual(meta["og:description"], meta["description"])
                self.assertEqual(meta["og:locale"], language.replace("-", "_"))
                self.assertEqual(meta["og:url"], DOMAIN + route)
                image = urlsplit(meta["og:image"])
                self.assertEqual(image.netloc, urlsplit(DOMAIN).netloc)
                self.assertTrue((self.dist / image.path.lstrip("/")).is_file())
                self.assertIn("noindex", meta["robots"].split(","))
                switch = {a.get("hreflang"): a.get("href")
                          for a in root.findall(".//a[@data-locale-switch]")}
                expected = dict(zip(LANGUAGES.values(), ROUTES[key]))
                self.assertEqual(switch, expected)
                if key == "404":
                    continue
                self.assertEqual(head.find("link[@rel='canonical']").get("href"), DOMAIN + route)
                alternates = {link.get("hreflang"): link.get("href")
                              for link in head.findall("link[@rel='alternate']")}
                self.assertEqual(alternates, {locale: DOMAIN + path for locale, path in expected.items()})

    def test_links_assets_and_anchors_resolve(self):
        city_destinations = {path for key in ("quote", *OFFERINGS) for path in ROUTES[key]}
        for route, (_, _, root) in self.pages.items():
            for element in root.iter():
                targets = [element.get(attr) for attr in ("href", "src") if element.get(attr)]
                for candidate in element.get("srcset", "").split(","):
                    if candidate.strip():
                        targets.append(candidate.strip().split()[0])
                for target in targets:
                    with self.subTest(route=route, target=target):
                        url = urlsplit(urljoin(DOMAIN + route, target))
                        if url.netloc != urlsplit(DOMAIN).netloc or url.scheme != "https":
                            continue
                        if url.path in city_destinations and url.fragment.startswith("city="):
                            self.assertIn(url.fragment, CITY_FRAGMENTS)
                        elif url.path in ROUTES["kitchener-waterloo"] and url.fragment.startswith("city="):
                            self.assertIn(url.fragment, {"city=kitchener", "city=waterloo"})
                        elif url.path in self.pages:
                            if url.fragment:
                                other = self.pages[url.path][2]
                                self.assertIsNotNone(other.find(f".//*[@id='{url.fragment}']"))
                        else:
                            file = self.dist / url.path.lstrip("/")
                            self.assertTrue(file.is_file())
                            if file.suffix in {".css", ".js"}:
                                version = sha256(file.read_bytes()).hexdigest()[:16]
                                self.assertTrue(file.stem.endswith("." + version))
                                original = file.with_name(file.stem.rsplit(".", 1)[0] + file.suffix)
                                self.assertEqual(original.read_bytes(), file.read_bytes())

    def test_crossbrace_lockups_keep_the_vector_proportions_in_both_languages(self):
        for route, (key, locale_index, root) in self.pages.items():
            with self.subTest(route=route):
                nav = root.find(".//header//nav[@id='site-navigation']")
                self.assertIsNotNone(nav)
                self.assertEqual([link.get("href") for link in nav.findall("a")], [
                    "#services" if key == "home" else ROUTES["services"][locale_index],
                    ROUTES["examples"][locale_index], ROUTES["area"][locale_index],
                ])
            for landmark, asset in (("header", "brand/crossbrace-reverse.svg"), ("footer", "brand/crossbrace.svg")):
                with self.subTest(route=route, landmark=landmark):
                    home = ROUTES["home"][locale_index]
                    marks = root.findall(f".//{landmark}//a[@href='{home}']//img")
                    self.assertEqual(len(marks), 1)
                    image = marks[0]
                    self.assertEqual(image.get("src"), build.asset_url(asset))
                    self.assertEqual(image.get("alt"), "Scaffold Services")
                    drawing = ET.parse(self.dist / image.get("src").lstrip("/")).getroot()
                    _, _, width, height = map(float, drawing.get("viewBox").split())
                    self.assertAlmostEqual(int(image.get("width")) / int(image.get("height")),
                                           width / height)

    def assert_visitor_image_copy(self, root):
        body = root.find("body")
        text = [visitor_text(body), root.findtext("head/title")]
        for meta in root.findall("head/meta"):
            if meta.get("name", meta.get("property")) in ("description", "og:title", "og:description", "og:image:alt"):
                text.append(meta.get("content", ""))
        for el in body.iter():
            text.extend(el.get(attr, "") for attr in ("alt", "title", "aria-label"))
        for value in text:
            match = IMAGE_ORIGIN.search(" ".join(value.split()))
            if match:
                self.fail(f"Image-origin label in visitor copy: {match.group()}")

    def test_visitor_image_copy_and_contextual_links(self):
        generic_alt = re.compile(r"(?:image|photo|picture|photograph|photographie|scaffolding|échafaudage)s?", re.I)
        for route, (_, _, root) in self.pages.items():
            with self.subTest(route=route):
                self.assert_visitor_image_copy(root)
                for image in root.findall(".//main//img"):
                    label = image.get("alt", "").strip()
                    self.assertTrue(label)
                    self.assertIsNone(generic_alt.fullmatch(label))
                    self.assertFalse(label.lower().endswith((".jpg", ".png", ".webp", ".svg")))
                for link in root.findall(".//body//a[@href]"):
                    name = link.get("aria-label") or visitor_text(link).strip() or " ".join(
                        image.get("alt", "") for image in link.iter("img")
                    )
                    self.assertTrue(name.strip(), f"Link needs a descriptive name: {link.get('href')}")

    def test_panorama_homepage_links_and_image_priority(self):
        scopes = ("glazing-bay", "masonry-repointing", "atrium-lighting", "stairwell-painting")
        for index, route in enumerate(ROUTES["home"]):
            with self.subTest(route=route):
                root = self.pages[route][2]
                hero = root.find(".//main/section")
                self.assertEqual(hero.get("class"), "panorama-hero")
                self.assertEqual(root.findall(".//h1"), hero.findall(".//h1"))
                self.assertEqual(len(hero.findall(".//h1")), 1)
                first_image = hero.find("figure/img")
                self.assertEqual(first_image.get("sizes"), "100vw")
                self.assertEqual(first_image.get("loading"), "eager")
                self.assertEqual(root.findall(".//img[@fetchpriority='high']"), [first_image])
                self.assertEqual([a.get("href") for a in hero.findall(".//nav/a")],
                                 [ROUTES[key][index] for key in scopes])
                quote = ROUTES["quote"][index]
                self.assertEqual(hero.find(".//a[@class='button primary']").get("href"), quote)
                self.assertEqual(root.find(".//header//div[@class='utilities']/a").get("href"), quote)
                self.assertIsNone(root.find(".//nav[@id='site-navigation']//a[@href='%s']" % quote))
                services = root.find(".//section[@id='services']")
                self.assertEqual([a.get("href") for a in services.findall(".//a[@class='home-service']")],
                                 [ROUTES[key][index] for key in ("exterior", "interior")])

    def test_localized_editorial_images_are_exclusive_responsive_and_shareable(self):
        descriptions = build.scene_descriptions()
        scenes = set()
        frames = {}
        for route, (key, index, root) in self.pages.items():
            with self.subTest(route=route):
                images = root.findall(".//main//img")
                meta = {el.get("property"): el.get("content") for el in root.findall("head/meta[@property]")}
                if key in {"checklist", "worksheet", "safety", "quote", "privacy", "404"}:
                    self.assertFalse(images)
                    self.assertEqual(meta["og:image"], DOMAIN + build.asset_url("brand/social.png"))
                    continue
                self.assertTrue(images)
                self.assertEqual(meta["og:image"], DOMAIN + images[0].get("src"))
                self.assertEqual(meta["og:image:alt"], images[0].get("alt"))
                self.assertEqual((meta["og:image:width"], meta["og:image:height"]), ("1440", "960"))
                for image in images:
                    source = image.get("src")
                    scene = Path(source).stem
                    self.assertEqual(source, f"/assets/scenes/{scene}.webp")
                    self.assertTrue(scene.endswith(("-en", "-fr")[index]))
                    self.assertNotIn(scene, scenes, f"Scene reused on {route}")
                    scenes.add(scene)
                    self.assertEqual(image.get("alt"), descriptions[scene])
                    self.assertEqual((image.get("width"), image.get("height")), ("1440", "960"))
                    small = f"/assets/scenes/{scene}-720.webp"
                    self.assertEqual(image.get("srcset"), f"{small} 720w, {source} 1440w")
                    self.assertTrue(image.get("sizes"))
                    for src, width, height in ((small, 720, 480), (source, 1440, 960)):
                        actual_width, actual_height, digest = webp_frame(self.dist / src.lstrip("/"))
                        self.assertEqual((actual_width, actual_height), (width, height), src)
                        self.assertNotIn(digest, frames, f"{src} duplicates {frames.get(digest)}")
                        frames[digest] = src
        self.assertSetEqual(scenes, set(descriptions))

    def test_sitemap_and_structured_data_reflect_public_pages(self):
        urls = ET.parse(self.dist / "sitemap.xml").findall(".//{*}loc")
        expected = {DOMAIN + route for route, (key, _, _) in self.pages.items() if key != "404"}
        self.assertCountEqual([node.text for node in urls], expected)
        for parent in ROUTES["ontario"]:
            self.assertIn(f"{DOMAIN}{parent}kitchener-waterloo/", expected)
            self.assertTrue(all(f"{DOMAIN}{parent}{slug}/" not in expected for slug in ("kitchener", "waterloo")))
        self.assertIn("Disallow: /\n", (self.dist / "robots.txt").read_text())
        for route, (key, index, root) in self.pages.items():
            with self.subTest(route=route):
                data = root.find(".//script[@type='application/ld+json']")
                if key == "404":
                    self.assertIsNone(data)
                    continue
                graph = {entry["@type"]: entry for entry in json.loads(data.text)["@graph"]}
                self.assertEqual(graph["Organization"]["url"], DOMAIN + "/")
                offers_service = key in SERVICES or key in OFFERINGS
                self.assertEqual("Service" in graph, offers_service)
                if offers_service:
                    self.assertEqual(graph["Service"]["url"], DOMAIN + route)
                    self.assertEqual(graph["Service"]["name"], root.findtext(".//h1"))
                    self.assertEqual(graph["Service"]["provider"]["@id"], graph["Organization"]["@id"])
                if key in GUIDE_CITIES:
                    self.assertEqual(graph["WebPage"]["url"], DOMAIN + route)
                    cities = [{"@type": "City", "name": city_label(name, index)} for name in GUIDE_CITIES[key]]
                    if len(cities) == 1:
                        self.assertEqual(graph["WebPage"]["about"], cities[0])
                    else:
                        self.assertCountEqual(graph["WebPage"]["about"], cities)
                if key != "home":
                    items = graph["BreadcrumbList"]["itemListElement"]
                    self.assertEqual(items[-1]["item"], DOMAIN + route)
                    self.assertEqual([item["position"] for item in items], list(range(1, len(items) + 1)))
                    self.assertTrue(all(item["item"] in expected for item in items))

    def test_service_pages_and_quote_link_to_localized_printable_checklist(self):
        for key in ("services", *SERVICES, "catalogue", *OFFERINGS, "buyers", "quote"):
            for index, route in enumerate(ROUTES[key]):
                with self.subTest(route=route):
                    root = self.pages[route][2]
                    link = root.find(f".//main//a[@href='{ROUTES['checklist'][index]}']")
                    self.assertIsNotNone(link)
                    if key == "quote":
                        self.assertEqual(link.get("target"), "_blank")
                        self.assertIn("noopener", link.get("rel", "").split())

    def test_local_example_finder_links_match_city_scenarios(self):
        for index, path in enumerate(ROUTES["examples"]):
            finder = self.pages[path][2].find(".//section[@id='local-examples']")
            expected = {}
            for slug in GUIDE_CITIES:
                guide = guide_path(slug, index)
                for article in self.pages[guide][2].findall(".//main//article"):
                    quote = next(a.get("href") for a in article.findall(".//a") if "package=" in a.get("href"))
                    expected[f'{guide}#{article.get("id")}'] = quote
            actual = {}
            for row in finder.findall(".//li[@data-example-city]"):
                guide, quote = [a.get("href") for a in row.findall(".//a")]
                self.assertEqual(urlsplit(quote).fragment, "city=" + row.get("data-example-city"))
                self.assertNotIn(guide, actual)
                actual[guide] = quote
            self.assertEqual(actual, expected)

    def test_buyer_resources_and_quote_form_link_to_localized_worksheet(self):
        for index, worksheet in enumerate(ROUTES["worksheet"]):
            with self.subTest(worksheet=worksheet):
                guide = self.pages[ROUTES["buyers"][index]][2]
                resources = guide.find(".//section[@aria-labelledby='buyer-resources']")
                self.assertIsNotNone(resources.find(f".//a[@href='{worksheet}']"))
                quote = self.pages[ROUTES["quote"][index]][2]
                link = quote.find(f".//form[@id='quote-form']//a[@href='{worksheet}']")
                self.assertIsNotNone(link)
                self.assertEqual(link.get("target"), "_blank")
                self.assertIn("noopener", link.get("rel", "").split())
                sheet = self.pages[worksheet][2]
                table = sheet.find(".//main//table")
                supplier_headers = [header.text for header in table.findall("thead/tr/th[@scope='col']")][1:]
                expected_headers = ["Fournisseur A", "Fournisseur B"] if index else ["Supplier A", "Supplier B"]
                self.assertEqual(supplier_headers, expected_headers)
                rows = table.findall("tbody/tr")
                self.assertTrue(rows)
                for row in rows:
                    self.assertIsNotNone(row.find("th[@scope='row']"))
                    self.assertEqual(len(row.findall("td")), 2)

    def test_safety_guides_link_to_their_edition_and_cite_each_topic(self):
        for i, route in enumerate(ROUTES["safety"]):
            with self.subTest(route=route):
                guide = self.pages[route][2]
                pdf = guide.find(".//article//a[@download]")
                expected = ("/resources/scaffold-safety-ontario-canada.pdf",
                            "/resources/securite-echafaudages-ontario-canada.pdf")[i]
                self.assertEqual(pdf.get("href"), expected)
                self.assertTrue((self.dist / expected.lstrip("/")).read_bytes().startswith(b"%PDF-"))
                sources = guide.findall(".//ol[@class='guide-sources']/li/a")
                cited = guide.findall(".//span[@class='guide-cites']/a")
                self.assertTrue(cited)
                self.assertEqual({a.get("href") for a in sources}, {a.get("href") for a in cited})
                for parent in ("buyers", "services", "exterior", "interior", "checklist", "ontario"):
                    self.assertIsNotNone(self.pages[ROUTES[parent][i]][2].find(f".//main//a[@href='{route}']"))

    def test_footer_and_organization_publish_phone_only_contact_details(self):
        for route, (key, index, root) in self.pages.items():
            with self.subTest(route=route):
                footer = root.find(".//body/footer")
                origin = ("Proudly made in Canada", "Une marque fièrement créée au Canada")[index]
                self.assertEqual(footer.findtext(".//p[@class='footer-divider']"), origin)
                self.assertEqual(ET.tostring(root, encoding="unicode").casefold().count(origin.casefold()), 1)
                lettering = footer.find(".//img[@class='footer-lettering']")
                self.assertEqual(lettering.get("src"), build.asset_url("brand/crossbrace-footer-type.svg"))
                self.assertEqual(lettering.get("alt"), "")
                contact_quote = footer.find(".//div[@class='footer-contact']//li[last()]/a")
                self.assertEqual(contact_quote.get("href"), root.find(".//header//a[@class='nav-quote']").get("href"))
                copy = " ".join(visitor_text(footer).split())
                self.assertNotRegex(copy, r"(?i)High Intent Inc|mailing address|adresse postale|200 Green Lane|PMB # 222|L9N 0V2")
                phone_links = [link for link in footer.findall(".//a[@href]") if link.get("href").startswith("tel:")]
                self.assertEqual([link.get("href") for link in phone_links], ["tel:+18336969996"])
                self.assertEqual(" ".join(visitor_text(phone_links[0]).split()),
                                 ("Call", "Appelez le")[index] + " (833) 696 - 9996")
                if key != "404":
                    graph = json.loads(root.findtext(".//script[@type='application/ld+json']"))["@graph"]
                    org = next(node for node in graph if node["@type"] == "Organization")
                    self.assertEqual(org["telephone"], "+18336969996")
                    self.assertNotIn("address", org)
                    self.assertNotIn("parentOrganization", org)

    def test_catalogue_links_to_localized_package_pages_with_quote_context(self):
        for index, catalogue_route in enumerate(ROUTES["catalogue"]):
            catalogue = self.pages[catalogue_route][2]
            graph = json.loads(catalogue.findtext(".//script[@type='application/ld+json']"))["@graph"]
            listing = next(node for node in graph if node["@type"] == "ItemList")
            self.assertCountEqual(
                [item["url"] for item in listing["itemListElement"]],
                [DOMAIN + ROUTES[slug][index] for slug in OFFERINGS],
            )
            for slug, package in OFFERINGS.items():
                with self.subTest(catalogue=catalogue_route, package=slug):
                    route = ROUTES[slug][index]
                    self.assertTrue(route.startswith(catalogue_route))
                    self.assertIsNotNone(catalogue.find(f".//main//a[@href='{route}']"))
                    page = self.pages[route][2]
                    quote_links = [urlsplit(link.get("href")) for link in page.findall(".//main//a[@href]")]
                    self.assertIn(
                        {"service": [package["service"]], "package": [slug]},
                        [parse_qs(url.query) for url in quote_links if url.path == ROUTES["quote"][index]],
                    )

    def test_catalogue_categories_and_comparison_work_as_static_links(self):
        for index, route in enumerate(ROUTES["catalogue"]):
            with self.subTest(route=route):
                root = self.pages[route][2]
                groups = root.findall(".//*[@id='scope-results']/section")
                self.assertEqual({group.get("id") for group in groups}, {"exterior", "interior", "equipment"})
                for group in groups:
                    category = group.get("id")
                    self.assertIsNotNone(root.find(f".//nav/a[@href='#{category}']"))
                    expected = [slug for slug, offer in OFFERINGS.items()
                                if ("equipment" if offer.get("equipment") else offer["service"]) == category]
                    self.assertCountEqual([card.get("id") for card in group.findall(".//article")], expected)
                comparison = root.find(".//details[@id='compare-configurations']")
                self.assertIsNotNone(comparison)
                links = [urlsplit(a.get("href")) for a in comparison.findall(".//a[@href]")]
                configurations = [slug for slug, offer in OFFERINGS.items() if offer.get("equipment")]
                self.assertCountEqual([link.path for link in links if link.path != ROUTES["quote"][index]],
                                      [ROUTES[slug][index] for slug in configurations])
                self.assertCountEqual([parse_qs(link.query) for link in links if link.path == ROUTES["quote"][index]],
                                      [{"service": [OFFERINGS[slug]["service"]], "package": [slug]}
                                       for slug in configurations])

    def test_city_guides_cover_major_markets_in_both_languages(self):
        # Named centres of all 41 Statistics Canada CMAs, all provincial and
        # territorial capitals, and larger municipalities within those metros.
        markets = {
            "ON": ("Toronto", "Ottawa", "Kingston", "Belleville", "Quinte West", "Peterborough",
                   "Oshawa", "Hamilton", "St. Catharines", "Niagara Falls", "Kitchener", "Cambridge",
                   "Waterloo", "Brantford", "Guelph", "London", "Windsor", "Barrie", "Greater Sudbury",
                   "Thunder Bay", "Mississauga", "Brampton", "Markham", "Vaughan", "Oakville",
                   "Richmond Hill", "Burlington", "Whitby", "Milton", "Ajax", "Chatham-Kent",
                   "Clarington", "Pickering",),
            "QC": ("Montréal", "Quebec City", "Gatineau", "Saguenay", "Sherbrooke", "Trois-Rivières",
                   "Drummondville", "Laval", "Longueuil", "Lévis", "Terrebonne",
                   "Saint-Jean-sur-Richelieu",),
            "BC": ("Vancouver", "Victoria", "Kelowna", "Kamloops", "Chilliwack", "Nanaimo",
                   "Abbotsford", "Mission", "Surrey", "Burnaby", "Richmond", "Coquitlam",
                   "Langley Township", "Saanich", "Delta", "Maple Ridge",),
            "AB": ("Calgary", "Edmonton", "Red Deer", "Lethbridge", "Strathcona County",),
            "SK": ("Saskatoon", "Regina",),
            "MB": ("Winnipeg",),
            "NB": ("Moncton", "Fredericton", "Saint John",),
            "NS": ("Halifax", "Cape Breton",),
            "NL": ("St. John’s",),
            "PE": ("Charlottetown",),
            "YT": ("Whitehorse",),
            "NT": ("Yellowknife",),
            "NU": ("Iqaluit",),
        }
        french = {"Quebec City": "Québec", "Greater Sudbury": "Grand Sudbury", "St. John’s": "Saint-Jean de Terre-Neuve",
                  "Langley Township": "Canton de Langley", "Strathcona County": "Comté de Strathcona", "Cape Breton": "Cap-Breton"}
        for index in range(2):
            with self.subTest(locale=index):
                locations = set()
                for key in ("area", "ontario"):
                    main = self.pages[ROUTES[key][index]][2].find(".//main")
                    links = main.findall(".//a[@data-quote-city]")
                    for link in links:
                        self.assertEqual(link.get("href"), ROUTES["quote"][index])
                        self.assertTrue(link.text.strip())
                        city = link.get("data-quote-city")
                        locations.add(city)
                        self.assertFalse(city.endswith(", ON"), city)
                    # Both hubs link to each guide and keep the selected municipality.
                    for name, slug in MUNICIPALITIES.items():
                        label = city_label(name, index)
                        route = guide_path(slug, index)
                        if slug != city_slug(name):
                            route += f"#city={city_slug(name)}"
                        guide_links = main.findall(f".//a[@href='{route}']")
                        self.assertTrue(any(label in "".join(link.itertext()) for link in guide_links), route)
                        self.assertFalse(any(link.get("data-quote-city") == f"{label}, ON"
                                             for link in links), name)
                        locations.add(f"{label}, ON")
                    if key == "ontario":
                        self.assertFalse(links, "Every listed Ontario city should open its guide.")
                        city_links = main.findall(".//ul[@class='geo-cities']/li/a")
                        self.assertCountEqual([a.text for a in city_links],
                                              [city_label(name, index) for name in MUNICIPALITIES])
                    other = "area" if key == "ontario" else "ontario"
                    self.assertIsNotNone(main.find(f".//a[@href='{ROUTES[other][index]}']"))
                self.assertGreaterEqual(len(locations), 96)
                for code, names in markets.items():
                    for name in names:
                        label = french.get(name, name) if index else name
                        self.assertIn(f"{label}, {code}", locations)

    def test_ontario_city_pages_and_example_quote_links(self):
        example_sets = set()
        expected_backlinks = {}
        for slug, cities in GUIDE_CITIES.items():
            for index in range(2):
                route = guide_path(slug, index)
                with self.subTest(route=route):
                    root = self.pages[route][2]
                    for city in cities:
                        self.assertIn(city_label(city, index), root.findtext(".//h1"))
                        self.assertIn(city_label(city, index), root.findtext("head/title"))
                    main = root.find(".//main")
                    self.assertIsNotNone(main.find(f".//a[@href='{ROUTES['ontario'][index]}']"))
                    quote = ROUTES["quote"][index]
                    self.assertIsNotNone(root.find(f".//header//a[@href='{quote}#city={slug}']"))
                    example_fragments = set()
                    for link in root.findall(".//a[@href]"):
                        href = urlsplit(link.get("href"))
                        if href.path not in ROUTES["quote"]:
                            continue
                        self.assertEqual(href.path, quote)
                        if "package" in parse_qs(href.query):
                            example_fragments.add(href.fragment)
                        else:
                            self.assertEqual(href.fragment, f"city={slug}")
                    self.assertEqual(example_fragments, {f"city={city_slug(city)}" for city in cities})
                    examples = main.findall(".//article")
                    copy = tuple((example.findtext("h3"), example.findtext("p")) for example in examples)
                    self.assertGreaterEqual(len(copy), 2)
                    self.assertTrue(all(title and description for title, description in copy))
                    self.assertNotIn(copy, example_sets, "Each city and language needs its own examples.")
                    example_sets.add(copy)
                    for example in examples:
                        quote_urls = [urlsplit(a.get("href")) for a in example.findall(".//a[@href]")]
                        direct, = [href for href in quote_urls if href.path == quote]
                        params = parse_qs(direct.query, strict_parsing=True)
                        self.assertEqual(set(params), {"package", "service"})
                        package, = params["package"]
                        self.assertIn(package, OFFERINGS)
                        self.assertEqual(params["service"], [OFFERINGS[package]["service"]])
                        package_link, = [href for href in quote_urls if href.path == ROUTES[package][index]]
                        self.assertEqual(package_link.query, "")
                        self.assertEqual(package_link.fragment, direct.fragment)
                        anchor = example.get("id")
                        self.assertTrue(anchor, "Each city example needs a destination for package links.")
                        expected_backlinks.setdefault(package_link.path, []).append(f"{route}#{anchor}")
        for slug in OFFERINGS:
            for route in ROUTES[slug]:
                with self.subTest(package_page=route):
                    root = self.pages[route][2]
                    links = root.findall(".//section[@class='frame package-examples']//a[@href]")
                    self.assertCountEqual([a.get("href") for a in links], expected_backlinks.get(route, []))

    def test_release_candidate_sitemap_and_robots_match_the_public_content(self):
        # Exercise the release target alongside the default preview without
        # ever opening a listener or writing to the running preview's output.
        candidate = self.dist.parent / "release"
        with patch.object(build, "CANDIDATE_OUT", candidate):
            build.build(release_candidate=True)
        self.assertFalse((candidate / "design").exists())
        self.assertTrue((self.dist / "design" / "index.html").is_file())
        rules = (candidate / "robots.txt").read_text().splitlines()
        self.assertIn("Allow: /", rules)
        self.assertNotIn("Disallow: /", rules)
        self.assertIn(f"Sitemap: {DOMAIN}/sitemap.xml", rules)
        namespaces = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9",
                      "image": "http://www.google.com/schemas/sitemap-image/1.1",
                      "xhtml": "http://www.w3.org/1999/xhtml"}
        sitemap = ET.parse(candidate / "sitemap.xml")
        entries = {entry.findtext("s:loc", namespaces=namespaces): entry
                   for entry in sitemap.findall("s:url", namespaces)}
        self.assertEqual(len(entries), len(sitemap.getroot()))
        self.assertFalse(ET.parse(self.dist / "sitemap.xml").findall(".//image:image", namespaces))
        published = []
        for route, (key, _, _) in self.pages.items():
            with self.subTest(route=route):
                source = (candidate / route.strip("/") / "index.html").read_text(encoding="utf-8")
                root = Document(source).root
                self.assert_visitor_image_copy(root)
                head = root.find("head")
                directives = head.find("meta[@name='robots']").get("content").split(",")
                if key in {"quote", "privacy", "404"}:
                    self.assertIn("noindex", directives)
                else:
                    self.assertNotIn("noindex", directives)
                    self.assertNotIn("nofollow", directives)
                    self.assertEqual(head.find("link[@rel='canonical']").get("href"), DOMAIN + route)
                    published.append(DOMAIN + route)
                    entry = entries[DOMAIN + route]
                    images = [image.text for image in entry.findall("image:image/image:loc", namespaces)]
                    self.assertCountEqual(images, [DOMAIN + image.get("src") for image in root.findall(".//main//img")])
                    alternates = [(link.get("hreflang"), link.get("href")) for link in
                                  entry.findall("xhtml:link[@rel='alternate']", namespaces)]
                    self.assertCountEqual(alternates, [(link.get("hreflang"), link.get("href")) for link in
                                                       head.findall("link[@rel='alternate']")])
        self.assertCountEqual(list(entries), published)

    def test_landmarks_labels_and_working_entry_points(self):
        for route, (key, index, root) in self.pages.items():
            with self.subTest(route=route):
                main = root.findall(".//main")
                self.assertEqual(len(main), 1)
                self.assertEqual(len(main[0].findall(".//h1")), 1)
                levels = [int(el.tag[1]) for el in main[0].iter()
                          if el.tag in {"h1", "h2", "h3", "h4", "h5", "h6"}]
                self.assertEqual(levels[0], 1)
                self.assertTrue(all(next_level <= level + 1 for level, next_level in zip(levels, levels[1:])))
                self.assertIsNotNone(root.find(f".//a[@href='#{main[0].get('id')}']"))
                ids = [el.get("id") for el in root.iter() if el.get("id")]
                self.assertEqual(len(ids), len(set(ids)))
                labels = {label.get("for") for label in root.findall(".//label")
                          if "".join(label.itertext()).strip()}
                decorative_wordmark = root.find(".//footer//img[@class='footer-lettering']")
                for el in root.iter():
                    if el.tag in {"input", "select", "textarea"} and el.get("type") != "hidden":
                        self.assertIn(el.get("id"), labels)
                    for attr in ("aria-controls", "aria-describedby", "aria-labelledby"):
                        self.assertTrue(set(el.get(attr, "").split()).issubset(ids))
                    if el.tag == "img":
                        self.assertTrue(el.get("alt") or el is decorative_wordmark)
                        self.assertTrue(el.get("width") and el.get("height"))
                hrefs = {link.get("href") for link in root.findall(".//a")}
                required = ("home", "services", "buyers", "area", "quote", "about", "privacy")
                paths = {urlsplit(href).path for href in hrefs}
                self.assertTrue({ROUTES[entry][index] for entry in required}.issubset(paths))
                if key in ("home", "services"):
                    self.assertTrue({ROUTES[entry][index] for entry in SERVICES}.issubset(hrefs))
                if key in SERVICES:
                    self.assertIn(f"{ROUTES['quote'][index]}?service={key}", hrefs)
                if key == "area":
                    self.assertEqual(root.find(".//form").get("data-quote-path"), ROUTES["quote"][index])
                if key == "quote":
                    form = root.find(".//form")
                    self.assertEqual(form.get("action"), "/api/quote")
                    self.assertEqual(form.get("method").lower(), "post")
                    self.assertEqual(form.get("enctype"), "multipart/form-data")
