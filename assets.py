"""Generate content-versioned public URLs for the static site's assets."""
from hashlib import sha256
from pathlib import Path


ASSETS = Path(__file__).resolve().parent / "public" / "assets"


def asset_url(filename):
    source = ASSETS / filename
    version = sha256(source.read_bytes()).hexdigest()[:16]
    versioned = source.with_name(f"{source.stem}.{version}{source.suffix}")
    return f"/assets/{versioned.relative_to(ASSETS).as_posix()}"
