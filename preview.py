#!/usr/bin/env python3
"""Loopback-only static preview and ephemeral quote receiver. No email is sent."""
import argparse
import contextlib
from collections import deque
from datetime import date, datetime, timezone
from email import policy
from email.parser import BytesParser
from hashlib import sha256
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import io
import json
import math
from pathlib import Path
import re
import shutil
import sqlite3
import subprocess
import tempfile
import threading
import time
from urllib.parse import urlsplit
import uuid
import warnings
from offerings import OFFERINGS
from quote_flow import START_WINDOWS

MAX_FILE = 5 * 1024 * 1024
MAX_FILES = 3
MAX_BODY = MAX_FILES * MAX_FILE + 128 * 1024
MAX_PIXELS = 52_000_000  # Includes typical 48 MP phone photos.
FIELDS = {"name": 120, "email": 254, "phone": 40, "company": 160, "location": 140,
          "scope": 4000, "access": 1500, "service": 12, "package": 60, "start_window": 20,
          "target_date": 10, "duration": 100,
          "height": 16, "height_unit": 2, "preferred_language": 2, "locale": 2,
          "request_id": 36, "website": 128}
MESSAGES = {
    "request": ("This request could not be read. Review the form and try again.", "Impossible de lire la demande. Vérifiez le formulaire et réessayez."),
    "required": ("Complete this field.", "Remplissez ce champ."),
    "contact": ("Enter an email address or a phone number.", "Indiquez votre courriel ou votre numéro de téléphone."),
    "email": ("Enter a complete email address.", "Indiquez une adresse courriel complète."),
    "phone": ("Enter a phone number with area code.", "Indiquez un numéro de téléphone avec indicatif régional."),
    "choice": ("Choose a listed option.", "Choisissez une option dans la liste."),
    "date": ("Enter a valid date.", "Indiquez une date valide."),
    "height": ("Enter a positive height in feet or metres.", "Indiquez une hauteur positive en pieds ou en mètres."),
    "text": ("Shorten this entry or remove unusual characters.", "Raccourcissez ce texte ou retirez les caractères inhabituels."),
    "format": ("Use a readable JPEG, PNG or HEIC photo. Export it as JPEG or continue without it.", "Utilisez une photo JPEG, PNG ou HEIC lisible. Exportez-la en JPEG ou continuez sans cette photo."),
    "size": ("Choose up to 3 photos, each 5 MiB or smaller. Resize a photo or continue without it.", "Choisissez jusqu’à 3 photos de 5 Mio chacune. Réduisez leur taille ou continuez sans photo."),
    "pixels": ("Choose a smaller version of this photo (up to 52 megapixels).", "Choisissez une version plus petite de la photo (jusqu’à 52 mégapixels)."),
    "busy": ("Please wait a moment and try again. Your fields are still here.", "Attendez un moment, puis réessayez. Vos renseignements sont encore dans le formulaire."),
    "unavailable": ("Delivery is unavailable. This request has not been accepted. Your fields are still here.", "L’envoi est indisponible. Votre demande n’a pas été acceptée. Vos renseignements sont encore dans le formulaire."),
    "conflict": ("This request was already received with different details. Start another request to send new information.", "Cette demande a déjà été reçue avec d’autres renseignements. Ouvrez un nouveau formulaire pour envoyer de nouveaux renseignements."),
}


def translate(key, locale):
    return MESSAGES[key][locale == "fr"]


class Problem(Exception):
    def __init__(self, key, status=422, fields=None):
        super().__init__(key)
        self.key = key
        self.status = status
        self.fields = fields or {}


def validated_parts(content_type, body):
    # HTTP browser multipart bodies have ASCII headers and binary, unencoded files.
    if len(content_type) > 200 or not content_type.lower().startswith("multipart/form-data;") or any(c in content_type for c in "\r\n"):
        raise Problem("request", 415)
    try:
        mime = BytesParser(policy=policy.default).parsebytes(
            b"Content-Type: " + content_type.encode("ascii") + b"\r\nMIME-Version: 1.0\r\n\r\n" + body)
    except (ValueError, UnicodeError):
        raise Problem("request", 400)
    if not mime.is_multipart() or mime.defects:
        raise Problem("request", 400)
    values = {}
    photos = []
    for index, part in enumerate(mime.iter_parts()):
        if index >= len(FIELDS) + MAX_FILES or part.is_multipart() or part.defects or part.get_content_disposition() != "form-data" or part.get("Content-Transfer-Encoding"):
            raise Problem("request", 400)
        name = part.get_param("name", header="content-disposition")
        content = part.get_payload(decode=True)
        if name == "photos":
            if len(photos) >= MAX_FILES or not content or len(content) > MAX_FILE:
                raise Problem("size", 413, {"photos": "size"})
            photos.append(content)
        elif name in FIELDS and name not in values and part.get_filename() is None:
            if len(content) > FIELDS[name] * 4:
                raise Problem("text", 422, {name: "text"})
            try:
                value = content.decode("utf-8").strip()
            except UnicodeError:
                raise Problem("request", 400)
            if len(value) > FIELDS[name] or any(ord(c) < 32 and c not in "\t\r\n" for c in value):
                raise Problem("text", 422, {name: "text"})
            values[name] = value
        else:
            raise Problem("request", 400)
    fields = {name: values.get(name, "") for name in FIELDS}
    errors = {}
    for name in ("name", "location", "scope"):
        if not fields[name]:
            errors[name] = "required"
    if not fields["email"] and not fields["phone"]:
        errors.update(email="contact", phone="contact")
    if fields["email"] and not re.fullmatch(r"[^\s@]+@[^\s@.]+(?:\.[^\s@.]+)+", fields["email"]):
        errors["email"] = "email"
    if fields["phone"] and not (re.fullmatch(r"[+\d .()\-]+(?:\s*(?:x|ext\.?)\s*\d{1,8})?", fields["phone"], re.I)
                                and 7 <= len(re.findall(r"\d", fields["phone"])) <= 23):
        errors["phone"] = "phone"
    for key, choices in (("service", {"", "exterior", "interior"}), ("preferred_language", {"", "en", "fr"}),
                         ("start_window", START_WINDOWS), ("height_unit", {"", "ft", "m"}), ("locale", {"en", "fr"})):
        if fields[key] not in choices:
            errors[key] = "choice"
    if fields["package"]:
        item = OFFERINGS.get(fields["package"])
        if item is None or fields["service"] not in ("", item["service"]):
            errors["package"] = "choice"
        else:
            fields["service"] = item["service"]
    if fields["target_date"]:
        try:
            date.fromisoformat(fields["target_date"])
        except ValueError:
            errors["target_date"] = "date"
    if fields["height"]:
        try:
            value = float(fields["height"])
            if not math.isfinite(value) or not 0 < value <= 10_000 or not fields["height_unit"]:
                errors["height"] = "height"
        except ValueError:
            errors["height"] = "height"
    else:
        fields["height_unit"] = ""
    if fields.pop("website") or not re.fullmatch(r"[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}", fields["request_id"]):
        raise Problem("request", 400)
    if errors:
        raise Problem("request", 422, errors)
    return fields, photos


def checked_dimensions(width, height):
    if width < 1 or height < 1 or width * height > MAX_PIXELS or max(width, height) > 30_000:
        raise Problem("pixels", 422, {"photos": "pixels"})


def verified_image(data):
    # File extension and declared MIME type are supplied by the visitor.
    if data.startswith(b"\xff\xd8\xff"):
        suffix = "jpg"
    elif data.startswith(b"\x89PNG\r\n\x1a\n"):
        suffix = "png"
    elif len(data) > 16 and data[4:8] == b"ftyp" and any(
            brand in data[8:min(128, int.from_bytes(data[:4], "big"))] for brand in (b"heic", b"heix", b"hevc", b"hevx", b"mif1")):
        suffix = "heic"
    else:
        raise Problem("format", 422, {"photos": "format"})
    try:
        import PIL.Image as Image
        import PIL.ImageOps as ImageOps
    except ImportError:
        Image = None
    if Image is not None:
        try:
            with warnings.catch_warnings(), Image.open(io.BytesIO(data)) as image:
                warnings.simplefilter("error", Image.DecompressionBombWarning)
                if image.format not in {"JPEG", "PNG", "HEIF", "HEIC"}:
                    raise ValueError("format")
                checked_dimensions(*image.size)
                image = ImageOps.exif_transpose(image)
                image.thumbnail((2400, 2400))
                pixels = image.convert("RGB")
                pixels.info.clear()
                encoded = io.BytesIO()
                pixels.save(encoded, format="JPEG", quality=86)
                return encoded.getvalue()
        except (ValueError, OSError, Image.DecompressionBombWarning, Image.DecompressionBombError):
            if suffix != "heic":
                raise Problem("format", 422, {"photos": "format"})
            # Apple's decoder can read HEIC on machines where Pillow cannot.
    if not Path("/usr/bin/sips").is_file():
        raise Problem("format", 422, {"photos": "format"})
    with tempfile.TemporaryDirectory(prefix="ss-decode-") as directory:
        source = Path(directory, "upload." + suffix)
        output = Path(directory, "photo.jpg")
        source.write_bytes(data)
        def run(*args):
            return subprocess.run(["/usr/bin/sips", *args], capture_output=True, timeout=15, check=True)
        try:
            info = run("-g", "format", "-g", "pixelWidth", "-g", "pixelHeight", str(source)).stdout.decode("utf-8", errors="replace")
            dimensions = [int(re.search(key + r": (\d+)", info).group(1)) for key in ("pixelWidth", "pixelHeight")]
            actual = re.search(r"format: (\w+)", info).group(1).lower()
            if actual not in {"jpeg", "png", "heic", "heif"}:
                raise ValueError("format")
            checked_dimensions(*dimensions)
            resize = ["-Z", "2400"] if max(dimensions) > 2400 else []
            run("-s", "format", "jpeg", "-s", "formatOptions", "82", *resize, str(source), "--out", str(output))
            # Strip source metadata carried through ImageIO conversion.
            jpeg = output.read_bytes()
            if not jpeg.endswith(b"\xff\xd9"):
                raise ValueError("decode")
            offset = 2
            clean = bytearray(b"\xff\xd8")
            while offset < len(jpeg):
                marker = jpeg[offset:offset + 2]
                if marker == b"\xff\xda":
                    clean.extend(jpeg[offset:])
                    return bytes(clean)
                if marker[:1] != b"\xff" or len(marker) != 2:
                    break
                length = int.from_bytes(jpeg[offset + 2:offset + 4], "big")
                end = offset + 2 + length
                if length < 2 or end > len(jpeg):
                    break
                if marker[1] not in {*range(0xe0, 0xf0), 0xfe}:
                    clean.extend(jpeg[offset:end])
                offset = end
        except (OSError, ValueError, AttributeError, subprocess.SubprocessError):
            pass
    raise Problem("format", 422, {"photos": "format"})


class Receiver:
    def __init__(self, directory):
        self.path = Path(directory) / "receiver.sqlite3"
        with contextlib.closing(sqlite3.connect(self.path)) as db:
            db.executescript("""
            CREATE TABLE enquiries (
              request_id TEXT PRIMARY KEY, fingerprint TEXT NOT NULL, reference TEXT NOT NULL,
              accepted_utc TEXT NOT NULL, reply_to TEXT, details TEXT NOT NULL);
            CREATE TABLE attachments (reference TEXT NOT NULL, filename TEXT NOT NULL, jpeg BLOB NOT NULL);
            """)
        self.path.chmod(0o600)

    def accept(self, fields, photos):
        request_id = fields.pop("request_id")
        details = json.dumps(fields, ensure_ascii=False, sort_keys=True)
        digest = sha256(details.encode())
        for photo in photos:
            digest.update(sha256(photo).digest())
        fingerprint = digest.hexdigest()
        with contextlib.closing(sqlite3.connect(self.path)) as db, db:
            db.execute("BEGIN IMMEDIATE")
            found = db.execute("SELECT fingerprint, reference FROM enquiries WHERE request_id=?", (request_id,)).fetchone()
            if found:
                if found[0] != fingerprint:
                    raise Problem("conflict", 409)
                return found[1]
            count = db.execute("SELECT COUNT(*) FROM enquiries").fetchone()[0]
            if count >= 100 or self.path.stat().st_size >= 200 * 1024 * 1024:
                raise Problem("unavailable", 503)
            reference = "TEST-" + uuid.uuid4().hex[:12].upper()
            safe_photos = [verified_image(photo) for photo in photos]
            db.execute("INSERT INTO enquiries VALUES (?,?,?,?,?,?)",
                       (request_id, fingerprint, reference, datetime.now(timezone.utc).isoformat(), fields["email"] or None, details))
            for index, photo in enumerate(safe_photos, start=1):
                db.execute("INSERT INTO attachments VALUES (?,?,?)", (reference, "photo-%d.jpg" % index, photo))
            return reference


class PreviewServer(ThreadingHTTPServer):
    # Chromium can open several connections for page assets during navigation.
    request_queue_size = 64

    def __init__(self, port, root, receiver=None):
        self.root = Path(root).resolve()
        self.receiver = receiver
        self.slots = threading.BoundedSemaphore(2)
        self.recent = deque()
        self.lock = threading.Lock()
        super().__init__(("127.0.0.1", port), Handler)

    def allow_request(self):
        now = time.monotonic()
        with self.lock:
            while self.recent and self.recent[0] < now - 60:
                self.recent.popleft()
            if len(self.recent) >= 20:
                return False
            self.recent.append(now)
            return True


class Handler(SimpleHTTPRequestHandler):
    server_version = "ScaffoldPreview"
    timeout = 20

    def __init__(self, request, client_address, server):
        super().__init__(request, client_address, server, directory=str(server.root))

    def log_message(self, *args):
        # Request paths, query strings, filenames and client details are never logged.
        pass

    def end_headers(self):
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Robots-Tag", "noindex, nofollow, noarchive")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def list_directory(self, path):
        self.send_error(404)
        return None

    def send_head(self):
        requested = Path(self.translate_path(self.path)).resolve()
        if not requested.is_relative_to(self.server.root) or any(
                part.startswith(".") for part in requested.relative_to(self.server.root).parts):
            self.send_error(404)
            return None
        return super().send_head()

    def send_error(self, code, message=None, explain=None):
        if code == 404:
            french = urlsplit(self.path).path.startswith("/fr/")
            path = self.server.root / ("fr/404/index.html" if french else "404/index.html")
            if path.is_file():
                data = path.read_bytes()
                self.send_response(404)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                if self.command != "HEAD":
                    self.wfile.write(data)
                return
        super().send_error(code, message, explain)

    def json_response(self, status, result):
        data = json.dumps(result, ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_POST(self):
        french = self.headers.get("X-Quote-Locale", "").lower().startswith("fr")
        locale = "fr" if french else "en"
        if self.path != "/api/quote":
            self.send_error(404)
            return
        try:
            if self.server.receiver is None:
                raise Problem("unavailable", 503)
            # The receiver accepts only same-origin browser requests to the loopback service.
            host = self.headers.get("Host", "")
            if host not in {f"localhost:{self.server.server_port}", f"127.0.0.1:{self.server.server_port}"} or self.headers.get("Origin") != "http://" + host:
                raise Problem("request", 403)
            if not self.server.allow_request() or not self.server.slots.acquire(blocking=False):
                raise Problem("busy", 429)
            try:
                if self.headers.get("Transfer-Encoding") or len(self.headers.get_all("Content-Length", [])) != 1:
                    raise Problem("request", 411)
                size = int(self.headers["Content-Length"])
                if size <= 0 or size > MAX_BODY:
                    raise Problem("size", 413, {"photos": "size"})
                body = self.rfile.read(size)
                if len(body) != size:
                    raise Problem("request", 400)
                fields, photos = validated_parts(self.headers.get("Content-Type", ""), body)
                locale = fields["locale"]
                reference = self.server.receiver.accept(fields, photos)
            finally:
                self.server.slots.release()
            self.json_response(200, {"status": "preview_received", "reference": reference})
        except Problem as err:
            self.json_response(err.status, {"message": translate(err.key, locale),
                "fields": {k: translate(v, locale) for k, v in err.fields.items()}})
        except (ValueError, OSError, sqlite3.Error):
            self.json_response(503, {"message": translate("unavailable", locale)})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=4173)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent / "dist")
    parser.add_argument("--mode", choices=("preview", "production"), default="preview",
                        help="Production mode disables submission until an approved provider is integrated.")
    args = parser.parse_args()
    if not (args.root / "index.html").is_file():
        parser.error("Build the static site before starting the preview.")
    with tempfile.TemporaryDirectory(prefix="scaffold-quote-") as private_dir:
        receiver = Receiver(private_dir) if args.mode == "preview" else None
        with PreviewServer(args.port, args.root, receiver) as server:
            print(f"Preview http://127.0.0.1:{server.server_port}/", flush=True)
            if receiver:
                print(f"Private test receiver: {receiver.path} (cleared on normal shutdown)", flush=True)
            try:
                server.serve_forever()
            except KeyboardInterrupt:
                pass


if __name__ == "__main__":
    main()
