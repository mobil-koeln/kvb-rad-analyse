"""Grafiken für die README als handgeschriebene SVG-Karten im dunklen Kartenstil.

Jede Grafik ist eine abgerundete dunkle Karte mit Kopfzeile, großen Kennzahlen und dem Diagramm bzw. der
Karte darunter. Die Dateien enthalten keine Zeitstempel oder Zufalls-IDs: Zwei Läufe unterscheiden sich nur in
Farben, Zahlen und Texten, das hält die Git-Deltas bei Commits alle fünf Minuten klein.
"""

from __future__ import annotations

import math
from pathlib import Path
from xml.sax.saxutils import escape

import numpy as np
import pandas as pd
from shapely.geometry import Point

from . import geo
from .config import ROT

# Kartenstil, abgestimmt auf die Karten in messeb/bvb-forecast; Akzent ist Rot statt Gelb.
CARD, BORDER, PANEL = "#161B22", "#30363D", "#2A3038"
TEXT, TEXT2, MUTED, FAINT = "#FFFFFF", "#C9D1D9", "#9AA4B2", "#6E7681"
AVG = "#AEB7C2"
ROT_DUNKEL = "#B3172B"
FONT = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
LAT0 = 50.94
KX = math.cos(math.radians(LAT0))  # Längengrade sind in Köln kürzer als Breitengrade

_BASE = np.array([0x2A, 0x30, 0x38])  # „keine“: dunkles Panel-Grau der Karten
LINE = "#4A525C"     # Grenzen der Stadtteile auf dunklem Grund
_RED = np.array([int(ROT[i:i + 2], 16) for i in (1, 3, 5)])


# --- Grundbausteine -------------------------------------------------------------------------------

def de(x: float | None, nd: int = 0) -> str:
    """Deutsche Zahlenschreibweise: 12.345,6"""
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "–"
    s = f"{x:,.{nd}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def ramp(t: float) -> str:
    """Dunkelgrau (0, keine) bis Rot (1, die meisten)."""
    t = min(max(float(t), 0.0), 1.0)
    r, g, b = np.rint(_BASE + (_RED - _BASE) * t).astype(int)
    return f"#{r:02X}{g:02X}{b:02X}"


def _text(x, y, s, size, fill, weight="normal", anchor="start", spacing=0.0, extra="") -> str:
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" letter-spacing="{spacing}"{extra}>{escape(str(s))}</text>')


def _open(w: int, h: int, label: str) -> list[str]:
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(label, {chr(34): "&quot;"})}">',
            f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14" fill="{CARD}" stroke="{BORDER}"/>']


def _header(out: list[str], w: int, title: str, meta: str) -> None:
    out.append(f'<rect x="24" y="21" width="4" height="17" rx="2" fill="{ROT}"/>')
    out.append(_text(36, 35, title.upper(), 13, TEXT, "700", spacing=1.4))
    if meta:
        out.append(_text(w - 24, 35, meta.upper(), 11.5, MUTED, "600", "end", 1.1))


def _hero(out: list[str], x: float, value: str, label: str, size: float = 32, anchor="start",
          color: str = TEXT, y: float = 84) -> None:
    out.append(_text(x, y, value, size, color, "800", anchor))
    out.append(_text(x, y + 20, label, 12, MUTED, anchor=anchor))


def _write(out: list[str], path: Path) -> None:
    out.append("</svg>")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(out) + "\n", encoding="utf-8")


def _nice(v: float) -> float:
    if not v or v <= 0 or math.isnan(v):
        return 1.0
    e = 10 ** math.floor(math.log10(v))
    for m in (1, 2, 2.5, 5, 10):
        if m * e >= v * 0.999:
            return m * e
    return 10 * e


def _bar(x: float, y: float, w: float, h: float, fill: str, r: float = 2.5) -> str:
    """Balken mit abgerundeter Oberkante, unten bündig an der Grundlinie."""
    if h <= 0:
        return ""
    r = min(r, h, w / 2)
    return (f'<path d="M{x:.1f},{y + h:.1f}V{y + r:.1f}Q{x:.1f},{y:.1f} {x + r:.1f},{y:.1f}'
            f'H{x + w - r:.1f}Q{x + w:.1f},{y:.1f} {x + w:.1f},{y + r:.1f}V{y + h:.1f}Z" fill="{fill}"/>')


def _grid(out: list[str], x0: float, x1: float, y0: float, y1: float, top: float, nd: int = 0) -> None:
    for frac in (0, 0.5, 1):
        y = y1 - (y1 - y0) * frac
        out.append(f'<line x1="{x0}" x2="{x1}" y1="{y:.1f}" y2="{y:.1f}" stroke="{PANEL}" stroke-width="1"/>')
        out.append(_text(x0 - 8, y + 4, de(top * frac, nd if frac else 0), 11, MUTED, anchor="end"))


def _empty(out: list[str], cx: float, cy: float, msg: str) -> None:
    out.append(_text(cx, cy, msg, 13, FAINT, "600", "middle"))


# --- Projektion und Pfade für Karten --------------------------------------------------------------

class _Proj:
    """Lineare Projektion lng/lat -> Pixel, passend in ein Rechteck (x0, y0, w, h)."""

    def __init__(self, bounds, x0: float, y0: float, w: float, h: float):
        minx, miny, maxx, maxy = bounds
        self.s = min(w / ((maxx - minx) * KX), h / (maxy - miny))
        self.minx, self.maxy = minx, maxy
        self.ox = x0 + (w - (maxx - minx) * KX * self.s) / 2
        self.oy = y0 + (h - (maxy - miny) * self.s) / 2

    def xy(self, lng, lat):
        return (self.ox + (np.asarray(lng) - self.minx) * KX * self.s,
                self.oy + (self.maxy - np.asarray(lat)) * self.s)

    def lnglat(self, x: float, y: float) -> tuple[float, float]:
        return self.minx + (x - self.ox) / (KX * self.s), self.maxy - (y - self.oy) / self.s

    def m_per_px(self) -> float:
        return 111_320 / self.s


def _ring(coords, proj: _Proj) -> str:
    a = np.asarray(coords)[:, :2]
    x, y = proj.xy(a[:, 0], a[:, 1])
    pts, last = [], None
    for p in zip(np.round(x, 1), np.round(y, 1)):
        if p != last:
            pts.append(f"{p[0]:g},{p[1]:g}")
            last = p
    return "M" + " ".join(pts) + "Z" if len(pts) > 2 else ""


def _path(geom, proj: _Proj, simplify: float = 0.00012) -> str:
    g = geom.simplify(simplify, preserve_topology=True)
    out = []
    for p in getattr(g, "geoms", [g]):
        out.append(_ring(p.exterior.coords, proj))
        out.extend(_ring(r.coords, proj) for r in p.interiors)
    return "".join(out)


def _bezirk_paths(proj: _Proj) -> list[str]:
    props, geoms = geo.load()
    return [_path(geo.dissolve([geoms[i] for i in props.index[props["nr_stadtbezirk"] == nr]]), proj)
            for nr in sorted(props["nr_stadtbezirk"].unique())]


def _legend_ramp(out: list[str], x: float, y: float, w: float, lo: str, hi: str, caption: str,
                 gamma: float = 1.0) -> None:
    stops = "".join(f'<stop offset="{t:.2f}" stop-color="{ramp(t ** (1 / gamma))}"/>'
                    for t in np.linspace(0, 1, 6))
    out.append(f'<defs><linearGradient id="rampe" x1="0" x2="1" y1="0" y2="0">{stops}</linearGradient></defs>')
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="10" rx="5" fill="url(#rampe)"/>')
    out.append(_text(x, y + 26, lo, 11.5, MUTED))
    out.append(_text(x + w, y + 26, hi, 11.5, MUTED, anchor="end"))
    out.append(_text(x + w / 2, y + 26, caption, 11.5, MUTED, anchor="middle"))


def _label(out: list[str], x: float, y: float, s: str) -> None:
    """Ortsname auf der Karte, mit dunkler Kontur lesbar auf Grau und auf Rot."""
    out.append(_text(x, y, s, 10.5, TEXT, "700", "middle",
                     extra=f' stroke="{CARD}" stroke-width="3" stroke-linejoin="round" paint-order="stroke"'))


# --- Karten ---------------------------------------------------------------------------------------

# Zwei Layouts: "wide" (Karte links, Panel rechts, 800 px) für eine Karte allein in voller Breite,
# "tall" (Karte oben, Rangliste darunter, 400 px) für zwei Karten nebeneinander. Bei "tall" wird die Karte in
# der README etwa 1:1 angezeigt, die Schrift bleibt lesbar.
LAYOUTS = {
    "wide": dict(w=800, h=520, box=(18, 58, 468, 444), x0=512, x1=776, hero_y=96, list_y=154, rows_y=178,
                 row_h=30, n=8, labels=5, divider=True),
    "tall": dict(w=400, h=712, box=(16, 122, 368, 322), x0=24, x1=376, hero_y=84, list_y=476, rows_y=502,
                 row_h=27, n=5, labels=3, divider=False),
}


def _panel(out: list[str], L: dict, hero_value: str, hero_label: str, list_title: str,
           ranking: list[tuple[str, float]], legend: tuple[str, str, str], gamma: float = 1.0) -> None:
    """Große Zahl, Rangliste mit Balken und Farblegende; rechts (wide) oder unter der Karte (tall)."""
    x0, x1, h = L["x0"], L["x1"], L["h"]
    if L["divider"]:
        out.append(f'<line x1="{x0 - 20}" x2="{x0 - 20}" y1="60" y2="{h - 24}" stroke="{PANEL}"/>')
    _hero(out, x0, hero_value, hero_label, 34 if L["divider"] else 32, y=L["hero_y"])
    out.append(_text(x0, L["list_y"], list_title.upper(), 11.5, MUTED, "700", spacing=1.1))
    ranking = ranking[:L["n"]]
    vmax = max([v for _, v in ranking] + [1e-9])
    for i, (name, v) in enumerate(ranking):
        y = L["rows_y"] + i * L["row_h"]
        out.append(_text(x0, y, name, 12.5, TEXT2))
        out.append(_text(x1, y, de(v), 12.5, TEXT, "700", "end"))
        out.append(f'<rect x="{x0}" y="{y + 6:.1f}" width="{x1 - x0}" height="5" rx="2.5" fill="{PANEL}"/>')
        w = (x1 - x0) * v / vmax
        if w > 0:
            out.append(f'<rect x="{x0}" y="{y + 6:.1f}" width="{max(w, 5):.1f}" height="5" rx="2.5" '
                       f'fill="{ramp(max((v / vmax) ** gamma, 0.25))}"/>')
    if not ranking:
        out.append(_text(x0, L["rows_y"] + 4, "Noch keine Daten", 12.5, FAINT, "600"))
    lo, hi, caption = legend
    out.append(_text(x0, h - 66, caption, 11.5, MUTED))
    _legend_ramp(out, x0, h - 56, x1 - x0, lo, hi, "", gamma)


def choropleth(values: pd.Series, path: Path, title: str, meta: str, hero_value: str, hero_label: str,
               legend: str, unit: str, list_title: str = "Die meisten", layout: str = "wide") -> None:
    """Stadtteile eingefärbt von Dunkelgrau (keine) bis Rot (die meisten), dazu die Rangliste."""
    L = LAYOUTS[layout]
    props, geoms = geo.load()
    v = values.reindex(props["nummer"]).fillna(0).to_numpy(dtype=float)
    vmax = max(v.max(), 1.0)
    proj = _Proj(geo.city_outline().bounds, *L["box"])
    out = _open(L["w"], L["h"], f"{title}: {hero_value} {hero_label}")
    _header(out, L["w"], title, meta)
    for g, val in zip(geoms, v):
        out.append(f'<path d="{_path(g, proj)}" fill="{ramp(val / vmax)}" stroke="{LINE}" '
                   f'stroke-width="0.6" stroke-linejoin="round"/>')
    for d in _bezirk_paths(proj):
        out.append(f'<path d="{d}" fill="none" stroke="{MUTED}" stroke-width="1.3" stroke-linejoin="round"/>')
    order = np.argsort(-v, kind="stable")
    placed: list[tuple[float, float, float]] = []  # x, y, halbe Breite
    for i in order[:L["labels"]]:
        if v[i] <= 0:
            continue
        name = props["name"].iloc[i]
        pt = geoms[i].representative_point()
        x, y = (float(c) for c in proj.xy(pt.x, pt.y))
        half = 3.2 * len(name) + 4
        # Namen, die einen schon gesetzten überdecken würden, weglassen (Innenstadt ist eng).
        if any(abs(x - px) < half + ph and abs(y - py) < 14 for px, py, ph in placed):
            continue
        placed.append((x, y, half))
        _label(out, x, y + 4, name)
    ranking = [(props["name"].iloc[i], v[i]) for i in order if v[i] > 0]
    _panel(out, L, hero_value, hero_label, list_title, ranking, ("0", f"{de(vmax)}{unit}", legend))
    _write(out, path)


def _hex_cells(x: np.ndarray, y: np.ndarray, r: float) -> pd.Series:
    """Zählt Punkte je spitzem Sechseck (axiale Koordinaten q, r; Würfelrundung)."""
    if not len(x):
        return pd.Series(dtype=int)
    fq = (math.sqrt(3) / 3 * x - y / 3) / r
    fr = (2 / 3 * y) / r
    fs = -fq - fr
    q, rr, s = np.rint(fq), np.rint(fr), np.rint(fs)
    dq, dr, ds = abs(q - fq), abs(rr - fr), abs(s - fs)
    fix_q = (dq > dr) & (dq > ds)
    fix_r = ~fix_q & (dr > ds)
    q = np.where(fix_q, -rr - s, q)
    rr = np.where(fix_r, -q - s, rr)
    idx = pd.MultiIndex.from_arrays([q.astype(int), rr.astype(int)], names=["q", "r"])
    return pd.Series(1, index=idx).groupby(level=[0, 1]).sum()


def density(lat, lng, path: Path, title: str, meta: str, bezirke: list[tuple[str, float]] | None = None,
            layout: str = "wide") -> None:
    """Waben-Dichtekarte der abgestellten Räder: Stadtgebiet weiß, volle Waben rot (Wurzelskala),
    daneben die Räder je Stadtbezirk."""
    L = LAYOUTS[layout]
    props, _ = geo.load()
    outline = geo.city_outline()
    proj = _Proj(outline.bounds, *L["box"])
    r_px = 5.6 * L["box"][2] / 468  # Wabe immer etwa 600 m breit
    lat = np.asarray(lat, float)
    lng = np.asarray(lng, float)
    inside = np.array([outline.intersects(Point(a, b)) for a, b in zip(lng, lat)], bool)
    x, y = proj.xy(lng[inside], lat[inside])
    cells = _hex_cells(np.asarray(x, float), np.asarray(y, float), r_px)
    cmax = int(cells.max()) if len(cells) else 0
    s3 = math.sqrt(3)

    def center(q: int, r: int) -> tuple[float, float]:
        return r_px * s3 * (q + r / 2), r_px * 1.5 * r

    out = _open(L["w"], L["h"], f"{title}: dichteste Wabe {cmax} Räder")
    _header(out, L["w"], title, meta)
    city = _path(outline, proj, 0.00008)
    out.append(f'<defs><clipPath id="stadt"><path d="{city}"/></clipPath></defs>')
    out.append(f'<path d="{city}" fill="{ramp(0)}"/>')
    out.append('<g clip-path="url(#stadt)">')
    corners = [(r_px * math.cos(math.radians(60 * k - 30)), r_px * math.sin(math.radians(60 * k - 30)))
               for k in range(6)]
    for (q, r), n in cells.sort_index().items():
        hx, hy = center(q, r)
        pts = " ".join(f"{hx + a:.1f},{hy + b:.1f}" for a, b in corners)
        out.append(f'<polygon points="{pts}" fill="{ramp(math.sqrt(n / cmax))}" stroke="{CARD}" stroke-width="0.5"/>')
    out.append("</g>")
    for d in _bezirk_paths(proj):
        out.append(f'<path d="{d}" fill="none" stroke="{MUTED}" stroke-width="1.1" stroke-opacity="0.9" '
                   f'stroke-linejoin="round"/>')
    out.append(f'<path d="{city}" fill="none" stroke="{TEXT2}" stroke-width="1"/>')
    name = ""
    if cmax:
        q, r = min(cells.index[cells == cmax])
        lng_h, lat_h = proj.lnglat(*center(q, r))
        st = geo.assign(np.array([lat_h]), np.array([lng_h]))[0]
        name = dict(zip(props["nummer"], props["name"])).get(st, "")
    hex_m = s3 * r_px * proj.m_per_px()
    _panel(out, L, de(cmax), "Räder in der dichtesten Wabe" + (f" ({name})" if name else ""),
           "Räder je Stadtbezirk", bezirke or [],
           ("0", f"{de(cmax)} Räder", f"Räder je Wabe (ca. {round(hex_m, -2):.0f} m, Wurzelskala)"), gamma=0.5)
    _write(out, path)


# --- Diagramme ------------------------------------------------------------------------------------

HOUR_W = 800
_ROW_H, _ROW_Y0 = 132, 58


def hourly_stack(path: Path, rows: list[dict], meta: str, avg_label: str) -> None:
    """Fahrten, Strecke und Tempo je Stunde untereinander auf einer gemeinsamen Stundenachse.

    rows: dicts mit title, value, label, side (Vergleichswert der Vortage), today, avg (je 24 Werte), nd.
    Links je Zeile die Kennzahl, rechts die Balken; heute rot, Ø der Vortage als helle Marke."""
    h_total = _ROW_Y0 + _ROW_H * len(rows) + 62
    out = _open(HOUR_W, h_total, "Wann wird gefahren: " + ", ".join(f"{r['title']} {r['value']}" for r in rows))
    _header(out, HOUR_W, "Wann wird gefahren", meta)
    x0, x1 = 286, HOUR_W - 24
    step = (x1 - x0) / 24
    bw = step - 4
    for k, r in enumerate(rows):
        top_y = _ROW_Y0 + k * _ROW_H
        if k:
            out.append(f'<line x1="24" x2="{HOUR_W - 24}" y1="{top_y:.1f}" y2="{top_y:.1f}" stroke="{PANEL}"/>')
        out.append(_text(24, top_y + 32, r["title"].upper(), 12, MUTED, "700", spacing=1.1))
        out.append(_text(24, top_y + 72, r["value"], 30, TEXT, "800"))
        out.append(_text(24, top_y + 93, r["label"], 12, MUTED))
        out.append(_text(24, top_y + 114, r["side"], 12, TEXT2))

        today = pd.Series(r["today"]).reindex(range(24)).astype(float)
        avg = pd.Series(r["avg"]).reindex(range(24)).astype(float)
        y0, y1 = top_y + 22, top_y + _ROW_H - 16
        top = _nice(float(np.nanmax(np.r_[today.fillna(0).to_numpy(), avg.fillna(0).to_numpy(), 0.0])))
        _grid(out, x0, x1, y0, y1, top, r.get("nd", 0) if top < 10 else 0)
        for hh in range(24):
            bx = x0 + hh * step + 2
            val = today.iloc[hh]
            if not math.isnan(val) and val > 0:
                bh = (y1 - y0) * min(val / top, 1)
                out.append(_bar(bx, y1 - bh, bw, bh, ROT))
            a = avg.iloc[hh]
            if not math.isnan(a) and a > 0:
                ay = y1 - (y1 - y0) * min(a / top, 1)
                out.append(f'<line x1="{bx - 1:.1f}" x2="{bx + bw + 1:.1f}" y1="{ay:.1f}" y2="{ay:.1f}" '
                           f'stroke="{AVG}" stroke-width="2" stroke-linecap="round"/>')
        if not (today.fillna(0) > 0).any() and not (avg.fillna(0) > 0).any():
            _empty(out, (x0 + x1) / 2, (y0 + y1) / 2 + 4, "Noch keine Fahrten erfasst")

    axis_y = _ROW_Y0 + _ROW_H * len(rows) + 2
    for hh in range(0, 24, 3):
        out.append(_text(x0 + (hh + 0.5) * step, axis_y, f"{hh}", 11, MUTED, anchor="middle"))
    out.append(_text(x1, axis_y, "Uhr", 11, FAINT, anchor="end"))
    ly = h_total - 20
    out.append(f'<rect x="24" y="{ly - 9}" width="10" height="10" rx="2" fill="{ROT}"/>')
    out.append(_text(40, ly, "heute", 11.5, TEXT2))
    out.append(f'<line x1="92" x2="106" y1="{ly - 4}" y2="{ly - 4}" stroke="{AVG}" stroke-width="2" stroke-linecap="round"/>')
    out.append(_text(112, ly, avg_label, 11.5, TEXT2))
    out.append(_text(HOUR_W - 24, ly, "Strecke und Tempo: Luftlinie zwischen Start und Ziel", 11.5, FAINT, anchor="end"))
    _write(out, path)


DAY_W, DAY_H = 800, 304


def daily_card(daily: pd.DataFrame, path: Path, title: str, meta: str, weekdays: list[str]) -> None:
    """Erkannte Fahrten je Kalendertag, höchstens 90 Tage; der laufende Tag hell."""
    d = daily.tail(90).reset_index(drop=True)
    days = len(d)
    total = int(d["fahrten"].sum()) if days else 0
    out = _open(DAY_W, DAY_H, f"{title}: {de(total)} Fahrten an {days} Tagen")
    _header(out, DAY_W, title, meta)
    _hero(out, 24, de(total), f"Fahrten an {days} {'Tag' if days == 1 else 'Tagen'}")
    _hero(out, 260, de(total / days) if days else "–", "Ø Fahrten je Tag")
    if days:
        best = d.loc[d["fahrten"].idxmax()]
        bd = pd.Timestamp(best["datum"])
        _hero(out, DAY_W - 24, f"{weekdays[bd.weekday()]} {bd.day}.{bd.month}.",
              f"stärkster Tag · {de(best['fahrten'])} Fahrten", 22, "end", TEXT2)

    x0, x1, y0, y1 = 60, DAY_W - 24, 138, 246
    top = _nice(float(d["fahrten"].max()) if days else 0.0)
    _grid(out, x0, x1, y0, y1, top)
    if days:
        step = (x1 - x0) / max(days, 14)
        bw = max(step - 3, 1.5)
        every = max(1, math.ceil(days / 10))
        for i, row in d.iterrows():
            bx = x0 + i * step + (step - bw) / 2
            bh = (y1 - y0) * min(row["fahrten"] / top, 1)
            out.append(_bar(bx, y1 - bh, bw, bh, ROT if i == days - 1 else ROT_DUNKEL))
            if (days - 1 - i) % every == 0:
                t = pd.Timestamp(row["datum"])
                out.append(_text(bx + bw / 2, y1 + 17, f"{t.day}.{t.month}.", 11, MUTED, anchor="middle"))
    else:
        _empty(out, (x0 + x1) / 2, (y0 + y1) / 2 + 4, "Noch keine Daten")
    out.append(_text(24, DAY_H - 14, "Höchstens die letzten 90 Tage; der heutige Tag (hellrot) läuft noch.", 11.5, FAINT))
    _write(out, path)


AT_W, AT_H = 800, 236


def overview_card(path: Path, stand: str, cols: list[tuple[str, str]], strip: list[tuple[str, float, str]],
                  footer_left: str, footer_right: str) -> None:
    """„Auf einen Blick“: vier große Kennzahlen und ein Streifen mit der Aufteilung der Räder."""
    out = _open(AT_W, AT_H, "KVB-Rad Köln auf einen Blick: " + ", ".join(f"{lab} {val}" for val, lab in cols))
    _header(out, AT_W, "KVB-Rad · Köln", stand)
    cw = (AT_W - 48) / len(cols)
    for i, (value, label) in enumerate(cols):
        x = 24 + i * cw
        if i == len(cols) - 1:
            x += 28  # die Strecke davor braucht mehr Platz („24.106 km“), das Tempo weniger
        _hero(out, x, value, label, 34, y=90)
        if i:
            lx = x - 18
            out.append(f'<line x1="{lx:.1f}" x2="{lx:.1f}" y1="60" y2="114" stroke="{PANEL}"/>')
    bx, by, bwid, bh, gap = 24, 138, AT_W - 48, 30, 3
    total = sum(s[1] for s in strip)
    out.append(f'<clipPath id="streifen"><rect x="{bx}" y="{by}" width="{bwid}" height="{bh}" rx="7"/></clipPath>')
    if total > 0:
        out.append('<g clip-path="url(#streifen)">')
        usable, x, labels = bwid - gap * (len(strip) - 1), bx, []
        for label, val, color in strip:
            w = usable * val / total
            out.append(f'<rect x="{x:.1f}" y="{by}" width="{w:.1f}" height="{bh}" fill="{color}"/>')
            if w >= 7 * len(label):
                ink = CARD if color == TEXT2 else TEXT
                labels.append(_text(x + w / 2, by + 20, label, 12.5, ink, "700", "middle"))
            x += w + gap
        out.append("</g>")
        out.extend(labels)
    else:
        out.append(f'<rect x="{bx}" y="{by}" width="{bwid}" height="{bh}" rx="7" fill="{PANEL}"/>')
    out.append(_text(24, AT_H - 24, footer_left, 12, TEXT2))
    out.append(_text(AT_W - 24, AT_H - 24, footer_right, 12, MUTED, anchor="end"))
    _write(out, path)


ORANGE = "#FF8A1F"


def empty_card(path: Path, empty: list[str], total: int, meta: str) -> None:
    """Stadtteile ohne ein einziges abgestelltes Rad: links die Karte (leere Stadtteile orange),
    rechts die Namen in einer Spalte."""
    props, geoms = geo.load()
    names = list(props["name"])
    empty_set = set(empty)
    max_rows = 24
    shown = sorted(empty)[:max_rows] if len(empty) > max_rows else sorted(empty)
    w = 800
    h = max(520, 190 + 24 * (len(shown) + (1 if len(empty) > len(shown) else 0)) + 40)
    box = (18, 58, 468, h - 82)
    proj = _Proj(geo.city_outline().bounds, *box)
    out = _open(w, h, f"{len(empty)} von {total} Stadtteilen ohne Rad: " + ", ".join(sorted(empty)))
    _header(out, w, "Stadtteile ohne Rad", meta)
    for name, g in zip(names, geoms):
        fill = ORANGE if name in empty_set else PANEL
        out.append(f'<path d="{_path(g, proj)}" fill="{fill}" stroke="{CARD}" stroke-width="0.8" stroke-linejoin="round"/>')
    for d in _bezirk_paths(proj):
        out.append(f'<path d="{d}" fill="none" stroke="{MUTED}" stroke-width="1" stroke-opacity="0.6" stroke-linejoin="round"/>')
    out.append(f'<rect x="24" y="{h - 34}" width="10" height="10" rx="2" fill="{ORANGE}"/>')
    out.append(_text(40, h - 25, "ohne Rad", 11.5, TEXT2))
    out.append(f'<rect x="112" y="{h - 34}" width="10" height="10" rx="2" fill="{PANEL}" stroke="{MUTED}" stroke-width="0.6"/>')
    out.append(_text(128, h - 25, "mit mindestens einem Rad", 11.5, TEXT2))

    x0 = 512
    out.append(f'<line x1="{x0 - 20}" x2="{x0 - 20}" y1="60" y2="{h - 24}" stroke="{PANEL}"/>')
    out.append(f'<text x="{x0}" y="96" font-family="{FONT}" font-weight="800">'
               f'<tspan font-size="34" fill="{ORANGE if empty else TEXT}">{len(empty)}</tspan>'
               f'<tspan font-size="18" fill="{TEXT2}" dx="8">von {total}</tspan></text>')
    out.append(_text(x0, 116, "Stadtteilen ohne ein einziges Rad", 12, MUTED))
    out.append(_text(x0, 154, "OHNE RAD", 11.5, MUTED, "700", spacing=1.1))
    for i, name in enumerate(shown):
        y = 180 + i * 24
        out.append(f'<circle cx="{x0 + 4}" cy="{y - 4}" r="3.5" fill="{ORANGE}"/>')
        out.append(_text(x0 + 16, y, name, 12.5, TEXT2))
    if len(empty) > len(shown):
        out.append(_text(x0 + 16, 180 + len(shown) * 24, f"und {len(empty) - len(shown)} weitere", 12.5, MUTED))
    if not empty:
        out.append(_text(x0, 180, "In jedem Stadtteil steht ein Rad.", 12.5, TEXT2))
    _write(out, path)


TOP_W, TOP_H = 800, 372


def top_bikes_card(path: Path, columns: list[tuple[str, str, int, list[tuple[str, float, int]]]], meta: str) -> None:
    """Meistgefahrene Räder: je Zeitraum (Spalte) die Fahrten insgesamt und die fünf Räder mit den meisten
    Kilometern Luftlinie. columns: (Titel, Untertitel, Fahrten, [(Rad, km, Fahrten), …])."""
    out = _open(TOP_W, TOP_H, "Meistgefahrene Räder: " + "; ".join(
        f"{t}: {rows[0][0]} mit {de(rows[0][1], 1)} km" if rows else f"{t}: keine Fahrten" for t, _, _, rows in columns))
    _header(out, TOP_W, "Meistgefahrene Räder", meta)
    gap = 28
    cw = (TOP_W - 48 - gap * (len(columns) - 1)) / len(columns)
    for c, (title, sub, trips, rows) in enumerate(columns):
        x0 = 24 + c * (cw + gap)
        x1 = x0 + cw
        if c:
            out.append(f'<line x1="{x0 - gap / 2:.1f}" x2="{x0 - gap / 2:.1f}" y1="62" y2="{TOP_H - 24}" stroke="{PANEL}"/>')
        out.append(_text(x0, 70, title.upper(), 12, TEXT, "700", spacing=1.1))
        out.append(_text(x0, 88, sub, 11.5, MUTED))
        out.append(_text(x0, 130, de(trips), 30, TEXT, "800"))
        out.append(_text(x0, 150, "Fahrten", 12, MUTED))
        vmax = max([km for _, km, _ in rows] + [1e-9])
        for i, (bike, km, n) in enumerate(rows[:5]):
            y = 186 + i * 31
            out.append(_text(x0, y, f"{i + 1}", 12, FAINT, "700"))
            out.append(_text(x0 + 16, y, bike, 12.5, TEXT2, "600"))
            out.append(_text(x1, y, f"{de(km, 1)} km", 12.5, TEXT, "700", "end"))
            out.append(f'<rect x="{x0}" y="{y + 7}" width="{cw:.1f}" height="5" rx="2.5" fill="{PANEL}"/>')
            out.append(f'<rect x="{x0}" y="{y + 7}" width="{max(cw * km / vmax, 5):.1f}" height="5" rx="2.5" '
                       f'fill="{ramp(max(km / vmax, 0.3))}"/>')
        if not rows:
            out.append(_text(x0, 190, "Noch keine Fahrten", 12.5, FAINT, "600"))
    out.append(_text(24, TOP_H - 16, "Kilometer Luftlinie aller erkannten Fahrten eines Rades; die Woche beginnt am Montag.",
                     11.5, FAINT))
    _write(out, path)


__all__ = ["choropleth", "density", "hourly_stack", "daily_card", "overview_card", "de", "ramp", "TEXT2", "ROT"]
