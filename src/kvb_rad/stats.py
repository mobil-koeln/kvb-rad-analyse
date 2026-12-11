"""Kennzahlen aus Zustand und Logs. Alle Tage und Stunden in Berliner Zeit."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta

import numpy as np
import pandas as pd

from . import geo, store
from .config import TZ

WOCHENTAGE = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]
MONATE = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August",
          "September", "Oktober", "November", "Dezember"]


@dataclass
class Period:
    key: str
    label: str
    start: pd.Timestamp
    end: pd.Timestamp


def periods(now: datetime) -> list[Period]:
    n = pd.Timestamp(now).tz_convert(TZ)
    day = n.normalize()
    week = day - pd.Timedelta(days=day.weekday())
    month = day.replace(day=1)
    year = day.replace(month=1, day=1)
    kw = n.isocalendar()[1]
    return [
        Period("heute", f"Heute ({WOCHENTAGE[day.weekday()]}, {day.day}. {MONATE[day.month - 1]})", day, n),
        Period("woche", f"Diese Woche (KW {kw})", week, n),
        Period("monat", f"Dieser Monat ({MONATE[day.month - 1]} {day.year})", month, n),
        Period("jahr", f"Dieses Jahr ({day.year})", year, n),
    ]


def load_moves() -> pd.DataFrame:
    m = store.read_log("moves")
    if m.empty:
        m["start"] = pd.Series(dtype="datetime64[ns, Europe/Berlin]")
        m["end"] = pd.Series(dtype="datetime64[ns, Europe/Berlin]")
        m["km"] = pd.Series(dtype=float)
        return m
    m["start"] = store.parse_ts(m["t_start"]).dt.tz_convert(TZ)
    m["end"] = store.parse_ts(m["t_end"]).dt.tz_convert(TZ)
    m["km"] = m["distance_m"].astype(float) / 1000
    return m


def add_ride_time(moves: pd.DataFrame, snaps: pd.DataFrame) -> pd.DataFrame:
    """Schätzt die Fahrzeit jeder Bewegung in Stunden (Spalte 'h') und daraus 'kmh'.

    Gemessen ist nur das Fenster W = t_end - t_start. Die Ausleihe lag irgendwo zwischen t_start und
    dem nächsten Abruf, die Rückgabe zwischen dem vorigen Abruf und t_end. Beide Zeitpunkte werden in
    die Mitte ihres Intervalls gelegt. Liegt alles in einem einzigen Intervall, ergäbe das 0; dann gilt
    W/3, der Erwartungswert für Start und Ende gleichverteilt im selben Intervall.
    """
    m = moves.copy()
    if m.empty:
        m["h"] = pd.Series(dtype=float)
        m["kmh"] = pd.Series(dtype=float)
        return m
    ts = m["start"].dt.tz_convert("UTC").dt.as_unit("ns").astype("int64").to_numpy()
    te = m["end"].dt.tz_convert("UTC").dt.as_unit("ns").astype("int64").to_numpy()
    polls = np.sort(snaps["time"].dt.tz_convert("UTC").dt.as_unit("ns").astype("int64").to_numpy()) if not snaps.empty else np.array([], dtype="int64")
    if len(polls):
        i = np.searchsorted(polls, ts, side="right")
        nxt = np.where(i < len(polls), polls[np.minimum(i, len(polls) - 1)], te)
        nxt = np.minimum(nxt, te)
        j = np.searchsorted(polls, te, side="left") - 1
        prv = np.where(j >= 0, polls[np.maximum(j, 0)], ts)
        prv = np.maximum(prv, ts)
    else:
        nxt, prv = te, ts
    est = (prv + te) / 2 - (ts + nxt) / 2
    ride_ns = np.maximum(est, (te - ts) / 3)
    m["h"] = ride_ns / 3.6e12
    m["kmh"] = m["km"] / m["h"].where(m["h"] > 0)
    return m


def speed(t: pd.DataFrame) -> float:
    """Ø Geschwindigkeit = Summe der Strecken / Summe der Fahrzeiten (robust gegen kurze Ausreißer)."""
    h = t["h"].sum() if "h" in t else 0
    return float(t["km"].sum() / h) if h > 0 else float("nan")


def trips(moves: pd.DataFrame) -> pd.DataFrame:
    return moves[moves["kind"] == "trip"]


def in_period(df: pd.DataFrame, p: Period) -> pd.DataFrame:
    return df[(df["start"] >= p.start) & (df["start"] <= p.end)]


def top_bikes(t: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    if t.empty:
        return pd.DataFrame(columns=["bike", "fahrten", "km", "laengste_km"])
    g = t.groupby("bike").agg(fahrten=("km", "size"), km=("km", "sum"), laengste_km=("km", "max"))
    return g.sort_values(["km", "fahrten"], ascending=False).head(n).reset_index()


def snapshots() -> pd.DataFrame:
    s = store.read_log("snapshots")
    s["time"] = store.parse_ts(s["ts"]).dt.tz_convert(TZ) if not s.empty else pd.Series(dtype="datetime64[ns, Europe/Berlin]")
    return s


def hourly(t: pd.DataFrame, snaps: pd.DataFrame, now: datetime, ref_days: int = 28) -> pd.DataFrame:
    """Je Stunde: Fahrten und Ø Distanz heute sowie Mittel der letzten ref_days Tage (ohne heute)."""
    day = pd.Timestamp(now).tz_convert(TZ).normalize()
    hours = pd.Index(range(24), name="stunde")
    today = t[t["start"] >= day]
    ref = t[(t["start"] < day) & (t["start"] >= day - pd.Timedelta(days=ref_days))]
    out = pd.DataFrame(index=hours)
    out["heute_fahrten"] = today.groupby(today["start"].dt.hour).size().reindex(hours, fill_value=0)
    out["heute_km"] = today.groupby(today["start"].dt.hour)["km"].mean().reindex(hours)
    out["heute_kmh"] = today.groupby(today["start"].dt.hour).apply(speed, include_groups=False).reindex(hours) if len(today) else np.nan
    # Durchschnitt nur über Tage, an denen in dieser Stunde tatsächlich gemessen wurde.
    s = snaps[(snaps["time"] < day) & (snaps["time"] >= day - pd.Timedelta(days=ref_days))]
    hd = pd.DataFrame({"h": s["time"].dt.hour, "d": s["time"].dt.date}).drop_duplicates()
    covered = hd.groupby("h").size().reindex(hours, fill_value=0)
    counts = ref.groupby(ref["start"].dt.hour).size().reindex(hours, fill_value=0)
    out["schnitt_fahrten"] = (counts / covered.replace(0, np.nan))
    out["schnitt_km"] = ref.groupby(ref["start"].dt.hour)["km"].mean().reindex(hours)
    out["schnitt_kmh"] = ref.groupby(ref["start"].dt.hour).apply(speed, include_groups=False).reindex(hours) if len(ref) else np.nan
    out["ref_tage"] = int(covered.max()) if len(covered) else 0
    return out


def visible_state() -> pd.DataFrame:
    st = store.load_state()
    last = store.load_meta().get("last_run")
    return st[st["last_seen"] == last] if last else st.iloc[0:0]


def stadtteil_table(st: pd.DataFrame) -> pd.DataFrame:
    props, geoms = geo.load()
    lat0 = np.radians(50.94)
    area = [g.area * 111.32 * 111.32 * np.cos(lat0) for g in geoms]
    t = props.copy()
    t["flaeche_km2"] = area
    t["raeder"] = st.groupby("stadtteil").size().reindex(t["nummer"], fill_value=0).to_numpy()
    t["je_km2"] = t["raeder"] / t["flaeche_km2"]
    return t


def bezirk_table(st_table: pd.DataFrame) -> pd.DataFrame:
    g = st_table.groupby(["nr_stadtbezirk", "stadtbezirk"]).agg(raeder=("raeder", "sum"), flaeche_km2=("flaeche_km2", "sum"))
    g["je_km2"] = g["raeder"] / g["flaeche_km2"]
    g = g.reset_index()
    g["anteil"] = g["raeder"] / max(g["raeder"].sum(), 1)
    return g.sort_values("raeder", ascending=False)


def idle_bikes(st: pd.DataFrame, now: datetime, n: int = 10) -> pd.DataFrame:
    if st.empty:
        return st.assign(stunden=[])
    since = store.parse_ts(st["since"])
    out = st.assign(stunden=(pd.Timestamp(now).tz_convert("UTC") - since).dt.total_seconds() / 3600)
    return out.sort_values("stunden", ascending=False).head(n)


def connections(t: pd.DataFrame, since: pd.Timestamp, n: int = 10) -> pd.DataFrame:
    t = t[(t["start"] >= since) & (t["from_st"] != "") & (t["to_st"] != "") & (t["from_st"] != t["to_st"])]
    if t.empty:
        return pd.DataFrame(columns=["von", "nach", "fahrten", "km"])
    props, _ = geo.load()
    names = dict(zip(props["nummer"], props["name"]))
    a = t["from_st"].map(names)
    b = t["to_st"].map(names)
    # Richtung zusammenfassen: Ehrenfeld <-> Neustadt-Nord zählt als eine Verbindung.
    pair = np.where(a < b, a + " ↔ " + b, b + " ↔ " + a)
    g = t.assign(pair=pair).groupby("pair").agg(fahrten=("km", "size"), km=("km", "mean"))
    return g.sort_values("fahrten", ascending=False).head(n).reset_index()


def starts_per_stadtteil(t: pd.DataFrame, since: pd.Timestamp) -> pd.Series:
    t = t[(t["start"] >= since) & (t["from_st"] != "")]
    return t.groupby("from_st").size()


def daily(t: pd.DataFrame, moves: pd.DataFrame, snaps: pd.DataFrame) -> pd.DataFrame:
    if snaps.empty:
        return pd.DataFrame(columns=["datum", "fahrten", "km", "umsetzungen", "raeder", "abrufe"])
    d = snaps.groupby(snaps["time"].dt.date).agg(raeder=("bikes_visible", "mean"), abrufe=("ts", "size"))
    d["fahrten"] = t.groupby(t["start"].dt.date).size().reindex(d.index, fill_value=0)
    d["km"] = t.groupby(t["start"].dt.date)["km"].sum().reindex(d.index, fill_value=0)
    r = moves[moves["kind"] == "relocation"]
    d["umsetzungen"] = r.groupby(r["end"].dt.date).size().reindex(d.index, fill_value=0)
    d.index.name = "datum"
    return d.reset_index()


def headline(t: pd.DataFrame, moves: pd.DataFrame, snaps: pd.DataFrame, now: datetime) -> dict:
    p = periods(now)[0]
    today = in_period(t, p)
    week = t[t["start"] >= p.start - pd.Timedelta(days=6)]
    last = snaps.iloc[-1] if not snaps.empty else None
    return {
        "raeder_sichtbar": int(last["bikes_visible"]) if last is not None else 0,
        "verfuegbar": int(last["available"]) if last is not None else 0,
        "an_station": int(last["at_station"]) if last is not None else 0,
        "frei": int(last["free_floating"]) if last is not None else 0,
        "ausserhalb": int(last["outside_city"]) if last is not None else 0,
        "fahrten_heute": len(today),
        "km_heute": float(today["km"].sum()),
        "km_schnitt_heute": float(today["km"].mean()) if len(today) else float("nan"),
        "raeder_bewegt_heute": int(today["bike"].nunique()),
        "kmh_heute": speed(today),
        "kmh_7tage": speed(week),
        "min_median_heute": float(today["h"].median() * 60) if len(today) else float("nan"),
        "fahrten_gesamt": len(t),
        "km_gesamt": float(t["km"].sum()),
        "seit": snaps["time"].min() if not snaps.empty else None,
        "abrufe": len(snaps),
        "letzter_abruf": snaps["time"].max() if not snaps.empty else None,
    }
