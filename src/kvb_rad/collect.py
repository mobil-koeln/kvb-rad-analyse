"""Ein Abruf: Feed laden, Bewegungen erkennen, Logs und Zustand fortschreiben."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone

import numpy as np
import pandas as pd

from . import feed, geo, store
from .config import (
    FORGET_AFTER_DAYS, MAX_TRIP_HOURS, MAX_TRIP_KM, MAX_TRIP_KMH, MIN_MOVE_M,
    RELOCATION_GRID_DEG, RELOCATION_GROUP, TZ,
)


def haversine_m(lat1, lng1, lat2, lng2) -> np.ndarray:
    lat1, lng1, lat2, lng2 = (np.radians(np.asarray(x, dtype=float)) for x in (lat1, lng1, lat2, lng2))
    a = np.sin((lat2 - lat1) / 2) ** 2 + np.cos(lat1) * np.cos(lat2) * np.sin((lng2 - lng1) / 2) ** 2
    return 2 * 6_371_000 * np.arcsin(np.sqrt(a))


def classify(moves: pd.DataFrame) -> pd.Series:
    """'trip' für plausible Fahrten, sonst 'relocation' (Umsetzung, Werkstatt, Transporter)."""
    if moves.empty:
        return pd.Series([], dtype=str)
    hours = (store.parse_ts(moves["t_end"]) - store.parse_ts(moves["t_start"])).dt.total_seconds() / 3600
    hours = hours.clip(lower=1 / 60)
    km = moves["distance_m"] / 1000
    reloc = (km / hours > MAX_TRIP_KMH) | (km > MAX_TRIP_KM) | (hours > MAX_TRIP_HOURS)
    g = RELOCATION_GRID_DEG
    key = (
        (moves["from_lat"] / g).round().astype(int).astype(str) + ":" + (moves["from_lng"] / g).round().astype(int).astype(str)
        + ">" + (moves["to_lat"] / g).round().astype(int).astype(str) + ":" + (moves["to_lng"] / g).round().astype(int).astype(str)
    )
    reloc |= key.map(key.value_counts()) >= RELOCATION_GROUP
    return pd.Series(np.where(reloc, "relocation", "trip"), index=moves.index)


def detect(prev: pd.DataFrame, cur: pd.DataFrame, now_s: str) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Vergleicht den alten Zustand mit dem aktuellen Feed. Liefert (neuer Zustand, Bewegungen)."""
    cur = cur.copy()
    m = cur.merge(prev, on="bike", how="left", suffixes=("", "_prev"), indicator=True)
    known = m["_merge"] == "both"
    dist = np.zeros(len(m))
    if known.any():
        dist[known.to_numpy()] = haversine_m(
            m.loc[known, "lat_prev"], m.loc[known, "lng_prev"], m.loc[known, "lat"], m.loc[known, "lng"]
        )
    moved = known & (dist >= MIN_MOVE_M)
    stayed = known & ~moved

    moves = pd.DataFrame(
        {
            "t_start": m.loc[moved, "last_seen"],
            "t_end": now_s,
            "bike": m.loc[moved, "bike"],
            "bike_type": m.loc[moved, "bike_type"],
            "from_lat": m.loc[moved, "lat_prev"],
            "from_lng": m.loc[moved, "lng_prev"],
            "to_lat": m.loc[moved, "lat"],
            "to_lng": m.loc[moved, "lng"],
            "from_st": m.loc[moved, "stadtteil_prev"],
            "to_st": m.loc[moved, "stadtteil"],
            "distance_m": dist[moved.to_numpy()].round().astype(int),
        }
    )
    moves["kind"] = classify(moves) if not moves.empty else pd.Series(dtype=str)

    new = m[["bike", "bike_type", "lat", "lng", "place_uid", "place_name", "station", "stadtteil"]].copy()
    # Unbewegte Räder behalten ihre ursprüngliche Position, damit GPS-Rauschen sich nicht aufsummiert.
    for col in ["lat", "lng", "place_uid", "place_name", "station", "stadtteil"]:
        new[col] = m[f"{col}_prev"].where(stayed, m[col]).astype(cur[col].dtype)
    new["since"] = np.where(stayed, m["since"], now_s)
    new["last_seen"] = now_s

    missing = prev[~prev["bike"].isin(cur["bike"])]
    state = pd.concat([new, missing], ignore_index=True)
    return state[store.STATE_COLUMNS], moves[store.MOVE_COLUMNS]


def run(now: datetime | None = None, xml: bytes | None = None) -> dict:
    now = (now or datetime.now(timezone.utc)).replace(second=0, microsecond=0)
    now_s = store.fmt_ts(now)
    meta_feed, cur = feed.parse(xml if xml is not None else feed.fetch())
    cur["stadtteil"] = geo.assign(cur["lat"], cur["lng"])

    prev = store.load_state()
    state, moves = detect(prev, cur, now_s)

    cutoff = store.fmt_ts(now - timedelta(days=FORGET_AFTER_DAYS))
    state = state[state["last_seen"] >= cutoff]

    store.append("moves", moves, now)
    snap = pd.DataFrame(
        [
            {
                "ts": now_s,
                "bikes_visible": len(cur),
                "available": meta_feed["available_bikes"],
                "booked": meta_feed["booked_bikes"],
                "at_station": int(cur["station"].sum()),
                "free_floating": int((~cur["station"]).sum()),
                "outside_city": int((cur["stadtteil"] == "").sum()),
            }
        ]
    )
    store.append("snapshots", snap, now)

    meta = store.load_meta()
    hour = now.astimezone(TZ).strftime("%Y-%m-%dT%H")
    if meta.get("last_stadtteile_hour") != hour:
        counts = cur[cur["stadtteil"] != ""].groupby("stadtteil").size()
        props, _ = geo.load()
        counts = counts.reindex(props["nummer"], fill_value=0)
        rows = pd.DataFrame({"ts": now_s, "stadtteil": counts.index, "bikes": counts.to_numpy()})
        store.append("stadtteile", rows, now)
        meta["last_stadtteile_hour"] = hour

    store.save_state(state)
    store.compress_closed_months(now)
    meta["last_run"] = now_s
    store.save_meta(meta)

    trips = int((moves["kind"] == "trip").sum()) if not moves.empty else 0
    return {"ts": now_s, "bikes": len(cur), "moves": len(moves), "trips": trips}
