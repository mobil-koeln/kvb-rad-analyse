"""Konstanten und Pfade."""

from __future__ import annotations

import os
from pathlib import Path
from zoneinfo import ZoneInfo

FEED_URL = "https://maps2.nextbike.net/maps/nextbike-live.xml?city=14"
GEO_URL = (
    "https://geoportal.stadt-koeln.de/arcgis/rest/services/Basiskarten/kgg/MapServer/3/query"
    "?where=objectid+is+not+null&outFields=nummer,name,nr_stadtbezirk,stadtbezirk"
    "&returnGeometry=true&outSR=4326&f=geojson"
)
USER_AGENT = "kvb-rad-analyse (open data research)"

TZ = ZoneInfo("Europe/Berlin")
TS_FORMAT = "%Y-%m-%dT%H:%MZ"  # UTC, minutengenau

# Ab dieser Luftlinie zwischen zwei Abrufen gilt ein Rad als bewegt (GPS-Rauschen filtern).
MIN_MOVE_M = 100
# Plausibilitätsgrenzen für eine Fahrt; alles darüber gilt als Umsetzung durch den Betreiber.
MAX_TRIP_KMH = 25
MAX_TRIP_KM = 20
MAX_TRIP_HOURS = 24
# Mindestens so viele Räder, die im selben Abruf vom selben Ort zum selben Ort wechseln = Umsetzung.
RELOCATION_GROUP = 3
RELOCATION_GRID_DEG = 0.002  # ~200 m
# Räder, die so lange nicht mehr im Feed waren, fallen aus dem Zustand.
FORGET_AFTER_DAYS = 60

KOELN_ROT = "#E2001A"
GRAU = "#6B6B6B"


def root() -> Path:
    return Path(os.environ.get("KVB_RAD_ROOT", Path.cwd())).resolve()


def data_dir() -> Path:
    return root() / "data"


def images_dir() -> Path:
    return root() / "docs" / "images"
