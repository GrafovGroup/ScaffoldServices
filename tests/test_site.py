"""Check the actual bilingual HTML output using only the Python standard library."""
import json
from html.parser import HTMLParser
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import urljoin, urlsplit
from xml.etree import ElementTree as ET

import build
from site_data import DOMAIN, LANGUAGES, ROUTES, SERVICES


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
                        if url.path in self.pages:
                            if url.fragment:
                                other = self.pages[url.path][2]
                                self.assertIsNotNone(other.find(f".//*[@id='{url.fragment}']"))
                        else:
                            self.assertTrue((self.dist / url.path.lstrip("/")).is_file())

    def test_crossbrace_lockups_keep_the_vector_proportions_in_both_languages(self):
        marks = {"header": "crossbrace-reverse.svg", "footer": "crossbrace.svg"}
        for route, (_, locale_index, root) in self.pages.items():
            for landmark, filename in marks.items():
                with self.subTest(route=route, landmark=landmark):
                    link = root.find(f".//{landmark}//a[@class='wordmark']")
                    self.assertIsNotNone(link)
                    self.assertEqual(link.get("href"), ROUTES["home"][locale_index])
                    image = link.find("img")
                    self.assertIsNotNone(image)
                    self.assertEqual(image.get("alt"), "Scaffold Services")
                    self.assertEqual(image.get("src"), f"/assets/brand/{filename}")
                    drawing = ET.parse(self.dist / image.get("src").lstrip("/")).getroot()
                    _, _, width, height = map(float, drawing.get("viewBox").split())
                    self.assertAlmostEqual(int(image.get("width")) / int(image.get("height")),
                                           width / height)

    def test_sitemap_and_structured_data_reflect_public_pages(self):
        urls = ET.parse(self.dist / "sitemap.xml").findall(".//{*}loc")
        expected = {DOMAIN + route for route, (key, _, _) in self.pages.items() if key != "404"}
        self.assertCountEqual([node.text for node in urls], expected)
        self.assertIn("Disallow: /\n", (self.dist / "robots.txt").read_text())
        for route, (key, _, root) in self.pages.items():
            with self.subTest(route=route):
                data = root.find(".//script[@type='application/ld+json']")
                if key == "404":
                    self.assertIsNone(data)
                    continue
                graph = {entry["@type"]: entry for entry in json.loads(data.text)["@graph"]}
                self.assertEqual(graph["Organization"]["url"], DOMAIN + "/")
                self.assertEqual("Service" in graph, key in SERVICES)
                if key in SERVICES:
                    self.assertEqual(graph["Service"]["url"], DOMAIN + route)
                    self.assertEqual(graph["Service"]["name"], root.findtext(".//h1"))
                if key != "home":
                    items = graph["BreadcrumbList"]["itemListElement"]
                    self.assertEqual(items[-1]["item"], DOMAIN + route)
                    self.assertEqual([item["position"] for item in items], list(range(1, len(items) + 1)))
                    self.assertTrue(all(item["item"] in expected for item in items))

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
                for el in root.iter():
                    if el.tag in {"input", "select", "textarea"} and el.get("type") != "hidden":
                        self.assertIn(el.get("id"), labels)
                    for attr in ("aria-controls", "aria-describedby", "aria-labelledby"):
                        self.assertTrue(set(el.get(attr, "").split()).issubset(ids))
                    if el.tag == "img":
                        self.assertTrue(el.get("alt") and el.get("width") and el.get("height"))
                hrefs = {link.get("href") for link in root.findall(".//a")}
                required = ("home", "services", "buyers", "area", "quote", "about", "privacy")
                self.assertTrue({ROUTES[entry][index] for entry in required}.issubset(hrefs))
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
