import shutil
from pathlib import Path

import pytest

from kvb_rad import geo

REPO = Path(__file__).resolve().parents[1]


@pytest.fixture
def project(tmp_path, monkeypatch):
    """Leeres Projektverzeichnis mit Stadtteil-Geometrie und README-Vorlage."""
    (tmp_path / "data" / "geo").mkdir(parents=True)
    shutil.copy(REPO / "data" / "geo" / "stadtteile.geojson", tmp_path / "data" / "geo")
    shutil.copy(REPO / "README.md", tmp_path / "README.md")
    monkeypatch.setenv("KVB_RAD_ROOT", str(tmp_path))
    geo.load.cache_clear()
    geo.city_outline.cache_clear()
    yield tmp_path
    geo.load.cache_clear()
    geo.city_outline.cache_clear()


def feed_xml(bikes, booked=5):
    """bikes: Liste von (nummer, lat, lng, station)."""
    places = []
    for i, (nr, lat, lng, station) in enumerate(bikes):
        places.append(
            f'<place uid="{1000 + i}" lat="{lat}" lng="{lng}" name="{"Station" if station else "BIKE " + nr}" '
            f'spot="{1 if station else 0}"><bike number="{nr}" bike_type="196" state="ok" /></place>'
        )
    return (
        '<?xml version="1.0" encoding="utf-8"?><markers><country name="KVB Rad">'
        f'<city uid="14" name="Köln" booked_bikes="{booked}" available_bikes="{len(bikes)}" '
        f'set_point_bikes="3000" num_places="{len(bikes)}">' + "".join(places) + "</city></country></markers>"
    ).encode()
