"""Abruf und Parsen des nextbike-Live-Feeds."""

from __future__ import annotations

import time
import xml.etree.ElementTree as ET

import pandas as pd
import requests

from .config import FEED_URL, USER_AGENT

BIKE_COLUMNS = ["bike", "bike_type", "lat", "lng", "place_uid", "place_name", "station"]


def fetch(url: str = FEED_URL, attempts: int = 4) -> bytes:
    last: Exception | None = None
    for i in range(attempts):
        try:
            r = requests.get(url, timeout=30, headers={"User-Agent": USER_AGENT})
            r.raise_for_status()
            return r.content
        except requests.RequestException as e:  # pragma: no cover - Netzwerk
            last = e
            time.sleep(5 * (i + 1))
    raise RuntimeError(f"Feed nicht erreichbar: {last}")


def parse(xml: bytes) -> tuple[dict, pd.DataFrame]:
    """Liefert Stadt-Metadaten und eine Zeile pro sichtbarem Rad."""
    root = ET.fromstring(xml)
    city = root.find(".//city")
    if city is None:
        raise ValueError("Kein <city>-Element im Feed")
    meta = {
        "booked_bikes": int(city.get("booked_bikes", 0)),
        "available_bikes": int(city.get("available_bikes", 0)),
        "set_point_bikes": int(city.get("set_point_bikes", 0)),
        "num_places": int(city.get("num_places", 0)),
    }
    rows = []
    for place in city.iter("place"):
        lat, lng = float(place.get("lat")), float(place.get("lng"))
        station = place.get("spot") == "1"
        for bike in place.iter("bike"):
            rows.append(
                (
                    bike.get("number"),
                    bike.get("bike_type", ""),
                    round(lat, 5),
                    round(lng, 5),
                    place.get("uid"),
                    place.get("name", ""),
                    station,
                )
            )
    df = pd.DataFrame(rows, columns=BIKE_COLUMNS).drop_duplicates("bike", keep="first")
    return meta, df.reset_index(drop=True)
