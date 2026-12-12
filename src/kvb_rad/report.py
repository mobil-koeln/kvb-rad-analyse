"""Erzeugt Grafiken und füllt die generierten Blöcke der README."""

from __future__ import annotations

import math
import re
from datetime import datetime, timezone
from urllib.parse import quote

import numpy as np
import pandas as pd

from . import charts, stats
from .config import TZ, images_dir, root


def de(x: float, nd: int = 0) -> str:
    """Deutsche Zahlenschreibweise: 12.345,6"""
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "–"
    s = f"{x:,.{nd}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def when(ts) -> str:
    if ts is None:
        return "–"
    t = pd.Timestamp(ts).tz_convert(TZ)
    return f"{t.day}. {stats.MONATE[t.month - 1]} {t.year}, {t:%H:%M} Uhr"


def hours_text(h: float) -> str:
    if h < 1:
        return f"{de(h * 60)} min"
    if h < 48:
        return f"{de(h)} Std."
    return f"{de(h / 24, 1)} Tage"


def replace_block(text: str, name: str, body: str) -> str:
    pat = re.compile(rf"(<!-- generated:{name} -->).*?(<!-- /generated:{name} -->)", re.S)
    if not pat.search(text):
        raise KeyError(f"Block {name} fehlt in README.md")
    return pat.sub(lambda m: m.group(1) + "\n" + body.strip("\n") + "\n" + m.group(2), text)


def badge(label: str, message: str, color: str = "E2001A") -> str:
    def esc(s: str) -> str:
        return quote(s.replace("-", "--").replace("_", "__"), safe="")

    alt = f"{label}: {message}"
    return (f'<img src="https://img.shields.io/badge/{esc(label)}-{esc(message)}-{color}'
            f'?style=for-the-badge&labelColor=111111" alt="{alt}">')


def table(df: pd.DataFrame, headers: list[str], align: list[str]) -> str:
    sep = {"l": ":---", "r": "---:", "c": ":---:"}
    lines = ["| " + " | ".join(headers) + " |", "| " + " | ".join(sep[a] for a in align) + " |"]
    for row in df.itertuples(index=False):
        lines.append("| " + " | ".join(str(v) for v in row) + " |")
    return "\n".join(lines)


def build(now: datetime | None = None) -> None:
    now = now or datetime.now(timezone.utc)
    if now.tzinfo is None:
        now = now.replace(tzinfo=TZ)
    img = images_dir()
    snaps = stats.snapshots()
    moves = stats.add_ride_time(stats.load_moves(), snaps)
    t = stats.trips(moves)
    vis = stats.visible_state()
    h = stats.headline(t, moves, snaps, now)
    pers = stats.periods(now)
    day0 = pers[0].start
    blocks: dict[str, str] = {}

    # --- Stand ---------------------------------------------------------------
    blocks["lastrun"] = (
        '<p align="center">'
        + badge("Stand", when(h["letzter_abruf"]))
        + " "
        + badge("Räder im Feed", de(h["raeder_sichtbar"]), "333333")
        + " "
        + badge("Fahrten heute", de(h["fahrten_heute"]), "333333")
        + "</p>"
    )

    seit = when(h["seit"]).split(",")[0] if h["seit"] is not None else "–"
    blocks["kennzahlen"] = table(
        pd.DataFrame(
            [
                ("Räder im Feed (abgestellt, nicht in Fahrt)", de(h["raeder_sichtbar"])),
                ("… davon an einer Station", de(h["an_station"])),
                ("… davon frei im Stadtgebiet abgestellt", de(h["frei"])),
                ("… davon außerhalb der Kölner Stadtgrenze", de(h["ausserhalb"])),
                ("Fahrten heute", de(h["fahrten_heute"])),
                ("Bewegte Räder heute", de(h["raeder_bewegt_heute"])),
                ("Gefahrene Strecke heute (Luftlinie)", f"{de(h['km_heute'], 1)} km"),
                ("Ø Strecke je Fahrt heute (Luftlinie)", f"{de(h['km_schnitt_heute'] * 1000)} m" if h["fahrten_heute"] else "–"),
                ("Typische Fahrzeit heute (Median, geschätzt)", f"{de(h['min_median_heute'])} min" if h["fahrten_heute"] else "–"),
                ("Ø Geschwindigkeit heute (Luftlinie)", f"{de(h['kmh_heute'], 1)} km/h"),
                ("Ø Geschwindigkeit letzte 7 Tage (Luftlinie)", f"{de(h['kmh_7tage'], 1)} km/h"),
                (f"Fahrten seit Beginn ({seit})", de(h["fahrten_gesamt"])),
                ("Abrufe des Live-Feeds", de(h["abrufe"])),
            ]
        ),
        ["Kennzahl", "Wert"],
        ["l", "r"],
    )

    # --- Wer fährt am meisten --------------------------------------------------
    cells = []
    for p in pers:
        top = stats.top_bikes(stats.in_period(t, p))
        if top.empty:
            body = "_Noch keine Fahrten erfasst._"
        else:
            top = top.assign(
                platz=range(1, len(top) + 1),
                bike=top["bike"].map(lambda b: f"`{b}`"),
                km=top["km"].map(lambda v: de(v, 1)),
                laengste_km=top["laengste_km"].map(lambda v: de(v, 1)),
            )[["platz", "bike", "fahrten", "km", "laengste_km"]]
            body = table(top, ["#", "Rad", "Fahrten", "km", "längste km"], ["r", "l", "r", "r", "r"])
        cells.append(f"<b>{p.label}</b>\n\n{body}\n")
    blocks["top"] = (
        "<table>\n<tr>\n<td valign=\"top\">\n\n" + cells[0] + "\n</td>\n<td valign=\"top\">\n\n" + cells[1]
        + "\n</td>\n</tr>\n<tr>\n<td valign=\"top\">\n\n" + cells[2] + "\n</td>\n<td valign=\"top\">\n\n"
        + cells[3] + "\n</td>\n</tr>\n</table>"
    )

    # --- Stadtteile -----------------------------------------------------------
    st = stats.stadtteil_table(vis)
    stand = when(h["letzter_abruf"])
    charts.choropleth(
        st.set_index("nummer")["raeder"], img / "karte-stadtteile.svg",
        "KVB-Räder je Stadtteil", f"Abgestellte Räder, Stand {stand} · Weiß = keine, Rot = die meisten",
        "Räder im Stadtteil",
    )
    charts.density(
        vis["lat"].astype(float), vis["lng"].astype(float), img / "karte-dichte.svg",
        "Wo die KVB-Räder stehen", f"Dichte der abgestellten Räder, Stand {stand} · Weiß = keine, Rot = die meisten",
    )
    top_st = st.sort_values("raeder", ascending=False).head(15)
    top_st = top_st.assign(
        platz=range(1, len(top_st) + 1),
        raeder=top_st["raeder"].map(de),
        je=top_st["je_km2"].map(lambda v: de(v, 1)),
    )[["platz", "name", "stadtbezirk", "raeder", "je"]]
    bz = stats.bezirk_table(st)
    bz = bz.assign(
        raeder=bz["raeder"].map(de), anteil=bz["anteil"].map(lambda v: f"{de(v * 100, 1)} %"),
        je=bz["je_km2"].map(lambda v: de(v, 1)),
    )[["stadtbezirk", "raeder", "anteil", "je"]]
    leer = int((st["raeder"] == 0).sum())
    blocks["stadtteile"] = (
        "**Die 15 Stadtteile mit den meisten Rädern**\n\n"
        + table(top_st, ["#", "Stadtteil", "Stadtbezirk", "Räder", "je km²"], ["r", "l", "l", "r", "r"])
        + f"\n\nIn {leer} von 86 Stadtteilen steht gerade kein einziges Rad.\n\n"
        + "**Nach Stadtbezirk**\n\n"
        + table(bz, ["Stadtbezirk", "Räder", "Anteil", "je km²"], ["l", "r", "r", "r"])
    )

    # --- Stunden --------------------------------------------------------------
    hr = stats.hourly(t, snaps, now)
    ref_days = int(hr["ref_tage"].max())
    avg_label = f"Ø der letzten {ref_days} Tage" if ref_days else "Ø (noch keine Vortage)"
    charts.hourly_bars(
        hr["heute_fahrten"], hr["schnitt_fahrten"], img / "fahrten-pro-stunde.svg",
        "Fahrten pro Stunde", f"Begonnene Fahrten je Stunde, {pers[0].label}", "Fahrten", "heute", avg_label,
    )
    charts.hourly_bars(
        hr["heute_km"] * 1000, hr["schnitt_km"] * 1000, img / "distanz-pro-stunde.svg",
        "Ø Strecke je Fahrt nach Stunde", f"Luftlinie zwischen Start- und Zielort in Metern, {pers[0].label}",
        "Meter", "heute", avg_label,
    )
    charts.hourly_bars(
        hr["heute_kmh"], hr["schnitt_kmh"], img / "geschwindigkeit-pro-stunde.svg",
        "Ø Geschwindigkeit nach Stunde", f"Luftlinie geteilt durch geschätzte Fahrzeit in km/h, {pers[0].label}",
        "km/h", "heute", avg_label,
    )
    ht = pd.DataFrame(
        {
            "stunde": [f"{i:02d}–{i + 1:02d} Uhr" for i in range(24)],
            "f": hr["heute_fahrten"].map(de).to_numpy(),
            "fs": hr["schnitt_fahrten"].map(lambda v: de(v, 1)).to_numpy(),
            "m": (hr["heute_km"] * 1000).map(de).to_numpy(),
            "ms": (hr["schnitt_km"] * 1000).map(de).to_numpy(),
            "v": hr["heute_kmh"].map(lambda v: de(v, 1)).to_numpy(),
            "vs": hr["schnitt_kmh"].map(lambda v: de(v, 1)).to_numpy(),
        }
    )
    peak = int(hr["heute_fahrten"].idxmax()) if hr["heute_fahrten"].sum() else None
    peak_txt = f"Meiste Fahrten heute: **{peak:02d}–{peak + 1:02d} Uhr** ({de(hr['heute_fahrten'].max())} Fahrten). " if peak is not None else ""
    all_mean = t[t["start"] >= day0]["km"].mean()
    blocks["stunden"] = (
        f"{peak_txt}Ø Strecke heute: **{de(all_mean * 1000) if not np.isnan(all_mean) else '–'} m** Luftlinie, "
        f"Ø Geschwindigkeit: **{de(h['kmh_heute'], 1)} km/h**.\n\n"
        "<details>\n<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>\n\n"
        + (f"„Vortage“ = Durchschnitt der letzten {ref_days} Tage.\n\n" if ref_days else "Noch keine Vortage erfasst.\n\n")
        + table(ht, ["Stunde", "Fahrten heute", "Fahrten Vortage", "Ø Meter heute", "Ø Meter Vortage",
                     "Ø km/h heute", "Ø km/h Vortage"],
                ["l", "r", "r", "r", "r", "r", "r"])
        + "\n\n</details>"
    )

    # --- Verbindungen, Aktivität, Standzeit ------------------------------------
    since30 = day0 - pd.Timedelta(days=29)
    starts = stats.starts_per_stadtteil(t, since30)
    charts.choropleth(
        starts, img / "karte-fahrten.svg", "Wo Fahrten beginnen",
        "Begonnene Fahrten je Stadtteil, letzte 30 Tage · Weiß = keine, Rot = die meisten",
        "Begonnene Fahrten",
    )
    con = stats.connections(t, since30)
    if con.empty:
        con_txt = "_Noch keine Fahrten zwischen Stadtteilen erfasst._"
    else:
        con = con.assign(platz=range(1, len(con) + 1), km=con["km"].map(lambda v: de(v, 1)))[["platz", "pair", "fahrten", "km"]]
        con_txt = table(con, ["#", "Verbindung", "Fahrten", "Ø km"], ["r", "l", "r", "r"])
    idle = stats.idle_bikes(vis, now)
    names = dict(zip(st["nummer"], st["name"]))
    if idle.empty:
        idle_txt = "_Noch keine Daten._"
    else:
        idle = idle.assign(
            platz=range(1, len(idle) + 1),
            bike=idle["bike"].map(lambda b: f"`{b}`"),
            ort=idle.apply(lambda r: r["place_name"] if r["station"] in (True, "True") else names.get(r["stadtteil"], "außerhalb Kölns"), axis=1),
            dauer=idle["stunden"].map(hours_text),
        )[["platz", "bike", "ort", "dauer"]]
        idle_txt = table(idle, ["#", "Rad", "Ort (Station oder Stadtteil)", "steht seit"], ["r", "l", "l", "r"])
    blocks["verbindungen"] = con_txt
    blocks["standzeit"] = idle_txt

    # --- Verlauf --------------------------------------------------------------
    d = stats.daily(t, moves, snaps)
    charts.daily_bars(d, img / "verlauf.svg", "Fahrten pro Tag", "Erkannte Fahrten je Kalendertag, höchstens die letzten 90 Tage")
    last = d.tail(14).iloc[::-1]
    if last.empty:
        blocks["verlauf"] = "_Noch keine Daten._"
    else:
        last = last.assign(
            datum=pd.to_datetime(last["datum"]).map(lambda x: f"{stats.WOCHENTAGE[x.weekday()]} {x.day}.{x.month}."),
            fahrten=last["fahrten"].map(de), km=last["km"].map(lambda v: de(v, 1)),
            umsetzungen=last["umsetzungen"].map(de), raeder=last["raeder"].map(de), abrufe=last["abrufe"].map(de),
        )[["datum", "fahrten", "km", "umsetzungen", "raeder", "abrufe"]]
        blocks["verlauf"] = table(last, ["Tag", "Fahrten", "km", "Umsetzungen", "Ø Räder im Feed", "Abrufe"], ["l", "r", "r", "r", "r", "r"])

    readme = root() / "README.md"
    text = readme.read_text(encoding="utf-8")
    for name, body in blocks.items():
        text = replace_block(text, name, body)
    readme.write_text(text, encoding="utf-8")
