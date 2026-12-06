"""Run from the project root: python3 -m unittest discover -s tests -p test_quote.py"""
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from http.client import HTTPConnection
import json
from pathlib import Path
import sqlite3
import struct
import tempfile
import threading
import unittest
import uuid
import zlib

from preview import MAX_FILE, PreviewServer, Receiver
from quote_flow import render_quote


def png(colour=b"\x11\x44\x99"):
    def chunk(kind, value):
        return (struct.pack(">I", len(value)) + kind + value +
                struct.pack(">I", zlib.crc32(kind + value)))
    return (b"\x89PNG\r\n\x1a\n" +
            chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0)) +
            chunk(b"IDAT", zlib.compress(b"\x00" + colour)) + chunk(b"IEND", b""))


def multipart(values, photos):
    boundary = "ss-test-" + uuid.uuid4().hex
    blocks = []
    for name, value in values.items():
        blocks.append((f'Content-Disposition: form-data; name="{name}"\r\n\r\n').encode() + value.encode())
    for index, data in enumerate(photos):
        ext, media = ("jpg", "jpeg") if data.startswith(b"\xff\xd8") else ("heic", "heic") if data[4:8] == b"ftyp" else ("png", "png")
        header = f'Content-Disposition: form-data; name="photos"; filename="test-{index}.{ext}"\r\nContent-Type: image/{media}\r\n\r\n'
        blocks.append(header.encode() + data)
    body = b"".join(b"--" + boundary.encode() + b"\r\n" + part + b"\r\n" for part in blocks) + b"--" + boundary.encode() + b"--\r\n"
    return body, "multipart/form-data; boundary=" + boundary


class QuoteJourney(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        directory = Path(self.temp.name)
        root = directory / "dist"
        root.mkdir()
        (root / "index.html").write_text("Preview")
        for locale in ("en", "fr"):
            subdirectory = root / ("fr/404" if locale == "fr" else "404")
            subdirectory.mkdir(parents=True)
            (subdirectory / "index.html").write_text(locale + " test 404")
        self.receiver = Receiver(directory)
        self.server = PreviewServer(0, root, self.receiver)
        thread = threading.Thread(target=self.server.serve_forever, kwargs={"poll_interval": 0.03}, daemon=True)
        thread.start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)
        self.values = {"locale": "en", "name": "Example Glazier", "email": "test@example.invalid",
                       "location": "Test City", "service": "exterior", "duration": "2 days",
                       "scope": "Test access to upper storefront windows.", "access": "Keep shop entrance open.",
                       "request_id": str(uuid.uuid4())}

    def post(self, values, photos=(), origin=None):
        body, content_type = multipart(values, photos)
        port = self.server.server_port
        with closing(HTTPConnection("127.0.0.1", port, timeout=15)) as conn:
            conn.request("POST", "/api/quote", body=body, headers={
                "Content-Type": content_type, "X-Quote-Locale": values.get("locale", "en"),
                "Origin": origin or f"http://127.0.0.1:{port}"})
            response = conn.getresponse()
            return response.status, json.loads(response.read())

    def rows(self, query):
        with closing(sqlite3.connect(self.receiver.path)) as db:
            return db.execute(query).fetchall()

    def test_storefront_two_photos_and_concurrent_retry(self):
        photos = [png(), png(b"\x99\x55\x11")]
        with ThreadPoolExecutor(max_workers=2) as pool:
            responses = list(pool.map(lambda _: self.post(self.values, photos), range(2)))
        self.assertEqual([r[0] for r in responses], [200, 200])
        self.assertEqual(responses[0][1], responses[1][1])
        stored = self.rows("SELECT details, reply_to FROM enquiries")
        self.assertEqual(len(stored), 1)
        details = json.loads(stored[0][0])
        self.assertEqual(stored[0][1], self.values["email"])
        self.assertEqual([details[k] for k in ("service", "duration", "access")], [self.values[k] for k in ("service", "duration", "access")])
        attachments = self.rows("SELECT filename, jpeg FROM attachments ORDER BY filename")
        self.assertEqual([f for f, _ in attachments], ["photo-1.jpg", "photo-2.jpg"])
        for _, data in attachments:
            self.assertTrue(data.startswith(b"\xff\xd8") and data.endswith(b"\xff\xd9"))
        self.assertEqual(self.receiver.path.stat().st_mode & 0o777, 0o600)
        self.assertEqual(self.post(dict(self.values, scope="Changed details"), photos)[0], 409)

    def test_phone_photos_are_decoded_to_private_jpegs(self):
        fixtures = Path(__file__).parent / "fixtures"
        for extension in ("jpg", "heic"):
            with self.subTest(format=extension):
                values = dict(self.values, request_id=str(uuid.uuid4()))
                status, response = self.post(values, [(fixtures / ("sample." + extension)).read_bytes()])
                self.assertEqual(status, 200, response)
        rows = self.rows("SELECT jpeg FROM attachments")
        self.assertEqual(len(rows), 2)
        for (jpeg,) in rows:
            self.assertTrue(jpeg.startswith(b"\xff\xd8") and jpeg.endswith(b"\xff\xd9"))
            self.assertNotIn(b"Exif\x00\x00", jpeg)

    def test_french_phone_only_unknown_dimensions(self):
        values = dict(self.values, locale="fr", name="Gestionnaire exemple", email="", phone="514 555-0100",
                      service="interior", scope="Accès au plafond de l’atrium", duration="", target_date="", height="")
        status, response = self.post(values)
        self.assertEqual((status, response["status"]), (200, "preview_received"))
        [(content, reply)] = self.rows("SELECT details, reply_to FROM enquiries")
        self.assertIsNone(reply)
        details = json.loads(content)
        self.assertEqual(details["scope"], values["scope"])
        self.assertEqual(details["package"], "")
        self.assertEqual(self.rows("SELECT COUNT(*) FROM attachments")[0][0], 0)
        self.assertIn("Demande d’essai reçue", render_quote("fr"))
        self.assertIn("What needs to stay open while the work is underway?", render_quote("en"))

    def test_approximate_start_window_can_be_sent_without_a_date(self):
        status, error = self.post(dict(self.values, start_window="unknown-window"))
        self.assertEqual(status, 422)
        self.assertIn("start_window", error["fields"])
        self.assertEqual(self.post(dict(self.values, start_window="next-month"))[0], 200)
        [(content,)] = self.rows("SELECT details FROM enquiries")
        details = json.loads(content)
        self.assertEqual((details["start_window"], details["target_date"]), ("next-month", ""))

    def test_package_is_validated_against_its_service(self):
        for package, service in (("unknown-package", "interior"), ("interior-tower", "exterior")):
            with self.subTest(package=package, service=service):
                values = dict(self.values, locale="fr", package=package, service=service)
                status, response = self.post(values)
                self.assertEqual(status, 422)
                self.assertIn("package", response["fields"])
        self.assertEqual(self.rows("SELECT COUNT(*) FROM enquiries")[0][0], 0)

        values = dict(self.values, package="interior-tower", service="", location="Hamilton, ON")
        self.assertEqual(self.post(values)[0], 200)
        [(content,)] = self.rows("SELECT details FROM enquiries")
        details = json.loads(content)
        self.assertEqual((details["package"], details["service"], details["location"]),
                         ("interior-tower", "interior", "Hamilton, ON"))

    def test_oversize_and_delivery_failure_retry(self):
        values = dict(self.values, locale="fr")
        status, response = self.post(values, [b"A" * (MAX_FILE + 1)])
        self.assertEqual(status, 413)
        self.assertIn("5 Mio", response["fields"]["photos"])
        self.server.receiver = None
        status, response = self.post(values)
        self.assertEqual(status, 503)
        self.assertIn("n’a pas été acceptée", response["message"])
        self.assertEqual(self.rows("SELECT COUNT(*) FROM enquiries")[0][0], 0)
        self.server.receiver = self.receiver
        self.assertEqual(self.post(values)[0], 200)
        self.assertEqual(self.rows("SELECT COUNT(*) FROM enquiries")[0][0], 1)

    def test_validation_private_access_and_localized_missing_page(self):
        self.assertEqual(self.post(self.values, [b"Not a photo"])[0], 422)
        self.assertEqual(self.post(dict(self.values, service="walkway"))[0], 422)
        self.assertEqual(self.post(dict(self.values, email="", phone=""))[0], 422)
        self.assertEqual(self.post(self.values, origin="https://example.invalid")[0], 403)
        self.assertEqual(self.rows("SELECT COUNT(*) FROM enquiries")[0][0], 0)
        with closing(HTTPConnection("127.0.0.1", self.server.server_port)) as conn:
            conn.request("GET", "/fr/receiver.sqlite3")
            response = conn.getresponse()
            self.assertEqual(response.status, 404)
            self.assertEqual(response.read(), b"fr test 404")
            self.assertIn("noindex", response.getheader("X-Robots-Tag"))


if __name__ == "__main__":
    unittest.main()
