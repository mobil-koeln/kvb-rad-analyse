"""Ablage: Zustand (letzte Position je Rad) und monatliche, nur angehängte CSV-Logs.

data/current/bikes.csv     letzte bekannte Position je Rad (wird bei jedem Abruf neu geschrieben)
data/moves/YYYY-MM.csv     erkannte Bewegungen (Fahrten und Umsetzungen)
data/snapshots/YYYY-MM.csv eine Zeile je Abruf (Bestand, verfügbar, gebucht)
data/stadtteile/YYYY-MM.csv stündlich: Räder je Stadtteil
data/state/meta.json       letzter Abruf, letzte Veröffentlichung

Abgeschlossene Monate werden zu YYYY-MM.csv.gz komprimiert. Der laufende Monat bleibt
reines CSV, damit Git nur angehängte Zeilen speichern muss.
"""

from __future__ import annotations

import gzip
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

from .config import TS_FORMAT, TZ, data_dir

STATE_COLUMNS = [
    "bike", "bike_type", "lat", "lng", "place_uid", "place_name", "station",
    "stadtteil", "since", "last_seen",
]
MOVE_COLUMNS = [
    "t_start", "t_end", "bike", "bike_type", "from_lat", "from_lng", "to_lat", "to_lng",
    "from_st", "to_st", "distance_m", "kind",
]
SNAPSHOT_COLUMNS = ["ts", "bikes_visible", "available", "booked", "at_station", "free_floating", "outside_city"]
STADTTEIL_COLUMNS = ["ts", "stadtteil", "bikes"]

LOGS = {"moves": MOVE_COLUMNS, "snapshots": SNAPSHOT_COLUMNS, "stadtteile": STADTTEIL_COLUMNS}
DTYPES = {"bike": str, "bike_type": str, "place_uid": str, "stadtteil": str, "from_st": str, "to_st": str}


def fmt_ts(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).strftime(TS_FORMAT)


def parse_ts(s: pd.Series) -> pd.Series:
    return pd.to_datetime(s, format=TS_FORMAT, utc=True)


def state_path() -> Path:
    return data_dir() / "current" / "bikes.csv"


def meta_path() -> Path:
    return data_dir() / "state" / "meta.json"


def load_state() -> pd.DataFrame:
    p = state_path()
    if not p.exists():
        return pd.DataFrame(columns=STATE_COLUMNS)
    return pd.read_csv(p, dtype=DTYPES, keep_default_na=False)


def save_state(df: pd.DataFrame) -> None:
    p = state_path()
    p.parent.mkdir(parents=True, exist_ok=True)
    df = df[STATE_COLUMNS].sort_values("bike", key=lambda s: s.str.zfill(8))
    df.to_csv(p, index=False)


def load_meta() -> dict:
    p = meta_path()
    return json.loads(p.read_text()) if p.exists() else {}


def save_meta(meta: dict) -> None:
    p = meta_path()
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(meta, indent=2, sort_keys=True) + "\n")


def month_key(dt: datetime) -> str:
    return dt.astimezone(TZ).strftime("%Y-%m")


def append(log: str, rows: pd.DataFrame, now: datetime) -> None:
    if rows.empty:
        return
    p = data_dir() / log / f"{month_key(now)}.csv"
    p.parent.mkdir(parents=True, exist_ok=True)
    rows[LOGS[log]].to_csv(p, mode="a", header=not p.exists(), index=False)


def read_log(log: str) -> pd.DataFrame:
    d = data_dir() / log
    files = sorted(list(d.glob("*.csv.gz")) + list(d.glob("*.csv"))) if d.exists() else []
    if not files:
        return pd.DataFrame(columns=LOGS[log])
    return pd.concat(
        [pd.read_csv(f, dtype=DTYPES, keep_default_na=False) for f in files], ignore_index=True
    )


def compress_closed_months(now: datetime) -> list[Path]:
    current = month_key(now)
    done = []
    for log in LOGS:
        d = data_dir() / log
        if not d.exists():
            continue
        for f in d.glob("*.csv"):
            if f.stem < current:
                gz = f.with_suffix(".csv.gz")
                with f.open("rb") as src, gzip.GzipFile(gz, "wb", mtime=0) as dst:
                    shutil.copyfileobj(src, dst)
                f.unlink()
                done.append(gz)
    return done
