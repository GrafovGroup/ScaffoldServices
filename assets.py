"""Generate content-versioned public URLs for the static site's styles and scripts."""
from hashlib import sha256
from pathlib import Path


ASSETS = Path(__file__).resolve().parent / "public" / "assets"


def asset_url(filename):
    version = sha256((ASSETS / filename).read_bytes()).hexdigest()[:16]
    return f"/assets/{filename}?v={version}"
