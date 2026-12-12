"""Erzeugt Grafiken und füllt die generierten Blöcke der README."""

from __future__ import annotations

import hashlib
import math
import re
from datetime import datetime, timezone
from urllib.parse import quote

import numpy as np
import pandas as pd

from . import charts, stats
from .charts import de
from .config import TZ, images_dir, root


def when(ts) -> str:
    if ts is None:
        return "–"
    t = pd.Timestamp(ts).tz_convert(TZ)
    return f"{t.day}. {stats.MONATE[t.month - 1]} {t.year}, {t:%H:%M} Uhr"


def short_when(ts) -> str:
    """Kurzer Stand für Kartenköpfe: 12. Dez 2026 · 07:37 Uhr"""
    if ts is None:
        return "noch kein Abruf"
    t = pd.Timestamp(ts).tz_convert(TZ)
    return f"{t.day}. {stats.MONATE[t.month - 1][:3]} {t.year} · {t:%H:%M} Uhr"


RAW_IMAGES = "https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/main/docs/images/"


def bust_cache(text: str, img_dir) -> str:
    """Verlinkt jedes Bild der README direkt auf raw.githubusercontent.com mit einem Hash des Inhalts (?v=…).

    Ein relativer Pfad (docs/images/x.svg?v=…) hilft nicht: GitHub leitet ihn auf raw.githubusercontent.com
    um und verwirft dabei die Query, der Browser cacht das Bild dann fünf Minuten unter derselben URL. Mit
    der direkten URL bleibt ?v= erhalten, und neuer Inhalt bekommt eine neue URL."""
    def repl(m: re.Match) -> str:
        f = img_dir / m.group(1)
        if not f.exists():
            return m.group(0)
        return f'src="{RAW_IMAGES}{m.group(1)}?v={hashlib.sha1(f.read_bytes()).hexdigest()[:10]}"'

    pat = r'src="(?:docs/images/|' + re.escape(RAW_IMAGES) + r')([\w.-]+\.(?:svg|png))(?:\?v=[0-9a-f]+)?"'
    return re.sub(pat, repl, text)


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

    stand_kurz = short_when(h["letzter_abruf"])
    charts.overview_card(
        img / "auf-einen-blick.svg",
        f"Stand {stand_kurz}",
        [
            (de(h["raeder_sichtbar"]), "Räder im Feed"),
            (de(h["fahrten_heute"]), "Fahrten heute"),
            (f"{de(h['km_heute'], 1 if h['km_heute'] < 100 else 0)} km", "Strecke heute (Luftlinie)"),
            (f"{de(h['kmh_heute'], 1)} km/h" if h["fahrten_heute"] else "– km/h", "Ø Tempo heute"),
        ],
        [
            (f"an Station {de(h['an_station'])}", h["an_station"], charts.ROT),
            (f"frei abgestellt {de(h['frei'])}", h["frei"], charts.TEXT2),
        ],
        (f"{de(h['raeder_bewegt_heute'])} Räder heute bewegt"
         + (f" · Ø {de(h['km_schnitt_heute'] * 1000)} m je Fahrt · typisch {de(h['min_median_heute'])} min"
            if h["fahrten_heute"] else "")),
        f"davon {de(h['ausserhalb'])} außerhalb der Stadtgrenze",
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
    short = {"heute": "Heute", "woche": "Diese Woche", "monat": "Dieser Monat", "jahr": "Dieses Jahr"}
    cols = []
    for p in pers:
        tp = stats.in_period(t, p)
        top5 = stats.top_bikes(tp, 5)
        sub = re.search(r"\((.*)\)", p.label)
        cols.append((short.get(p.key, p.label), sub.group(1) if sub else "", len(tp),
                     [(str(r.bike), float(r.km), int(r.fahrten)) for r in top5.itertuples()]))
    charts.top_bikes_card(img / "top-raeder.svg", cols, f"Stand {stand_kurz}")
    blocks["top"] = (
        "<details>\n<summary>Top 10 je Zeitraum als Tabellen</summary>\n\n" +
        "<table>\n<tr>\n<td valign=\"top\">\n\n" + cells[0] + "\n</td>\n<td valign=\"top\">\n\n" + cells[1]
        + "\n</td>\n</tr>\n<tr>\n<td valign=\"top\">\n\n" + cells[2] + "\n</td>\n<td valign=\"top\">\n\n"
        + cells[3] + "\n</td>\n</tr>\n</table>\n\n</details>"
    )

    # --- Stadtteile -----------------------------------------------------------
    st = stats.stadtteil_table(vis)
    stand = when(h["letzter_abruf"])
    uhr = pd.Timestamp(h["letzter_abruf"]).tz_convert(TZ).strftime("%H:%M Uhr") if h["letzter_abruf"] is not None else ""
    charts.choropleth(
        st.set_index("nummer")["raeder"], img / "karte-stadtteile.svg", "Räder je Stadtteil", uhr,
        de(int(st["raeder"].sum())), "Räder in Kölner Stadtteilen", "Räder je Stadtteil", "",
        "Die meisten Räder", layout="tall",
    )
    bz_rank = stats.bezirk_table(st)
    charts.density(
        vis["lat"].astype(float), vis["lng"].astype(float), img / "karte-dichte.svg", "Dichte der Räder", uhr,
        list(zip(bz_rank["stadtbezirk"], bz_rank["raeder"].astype(float))), layout="tall",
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
    leer = sorted(st.loc[st["raeder"] == 0, "name"])
    charts.empty_card(img / "stadtteile-ohne-rad.svg", leer, len(st), uhr)
    blocks["stadtteile"] = (
        '<p align="center">\n  <img src="docs/images/stadtteile-ohne-rad.svg" width="800"\n'
        f'       alt="Karte: {len(leer)} von {len(st)} Kölner Stadtteilen ohne ein einziges abgestelltes Rad, '
        'orange hervorgehoben, daneben ihre Namen">\n</p>\n\n'
        "<details>\n<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>\n\n"
        "**Die 15 Stadtteile mit den meisten Rädern**\n\n"
        + table(top_st, ["#", "Stadtteil", "Stadtbezirk", "Räder", "je km²"], ["r", "l", "l", "r", "r"])
        + "\n\n**Nach Stadtbezirk**\n\n"
        + table(bz, ["Stadtbezirk", "Räder", "Anteil", "je km²"], ["l", "r", "r", "r"])
        + "\n\n</details>"
    )

    # --- Stunden --------------------------------------------------------------
    hr = stats.hourly(t, snaps, now)
    ref_days = int(hr["ref_tage"].max())
    avg_label = f"Ø der letzten {ref_days} Tage" if ref_days else "Ø (noch keine Vortage)"
    avg_short = f"Ø {ref_days} {'Tag' if ref_days == 1 else 'Tage'}" if ref_days else "Ø Vortage (noch keine)"
    hf = hr["heute_fahrten"]
    peak_h = int(hf.idxmax()) if hf.sum() else None
    today_t = t[t["start"] >= day0]
    ref_t = t[(t["start"] < day0) & (t["start"] >= day0 - pd.Timedelta(days=28))]
    ref_m = ref_t["km"].mean() * 1000 if len(ref_t) else float("nan")
    ref_txt = f"Vortage ({avg_short.removeprefix('Ø ')})" if ref_days else "Vortage: noch keine"
    charts.hourly_stack(
        img / "wann-gefahren.svg",
        [
            dict(title="Fahrten", value=de(int(hf.sum())), label="Fahrten heute",
                 side=(f"meiste: {peak_h:02d}–{peak_h + 1:02d} Uhr" if peak_h is not None else "noch keine Fahrten heute"),
                 today=hf, avg=hr["schnitt_fahrten"]),
            dict(title="Strecke", value=f"{de(today_t['km'].mean() * 1000)} m" if len(today_t) else "– m",
                 label="Ø je Fahrt heute",
                 side=f"Ø {ref_txt}: {de(ref_m)} m" if not math.isnan(ref_m) else ref_txt,
                 today=hr["heute_km"] * 1000, avg=hr["schnitt_km"] * 1000),
            dict(title="Tempo", value=f"{de(h['kmh_heute'], 1)} km/h" if len(today_t) else "– km/h",
                 label="Ø heute",
                 side=f"Ø {ref_txt}: {de(stats.speed(ref_t), 1)} km/h" if len(ref_t) else ref_txt,
                 today=hr["heute_kmh"], avg=hr["schnitt_kmh"], nd=1),
        ],
        f"Stand {stand_kurz}", avg_short if ref_days else "Ø Vortage (noch keine)",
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
        starts, img / "karte-fahrten.svg", "Wo Fahrten beginnen", "letzte 30 Tage",
        de(int(starts.sum())), "begonnene Fahrten in Köln", "Fahrtbeginne je Stadtteil", "",
        "Die meisten Fahrtbeginne",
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
    charts.daily_card(d, img / "verlauf.svg", "Fahrten pro Tag", stand_kurz, stats.WOCHENTAGE)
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
    readme.write_text(bust_cache(text, img), encoding="utf-8")
