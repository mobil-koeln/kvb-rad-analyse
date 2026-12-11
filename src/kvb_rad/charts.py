"""SVG-Grafiken für die README (matplotlib, deterministisch)."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap, Normalize, PowerNorm  # noqa: E402
from matplotlib.patches import PathPatch  # noqa: E402
from matplotlib.path import Path as MplPath  # noqa: E402

from . import geo  # noqa: E402
from .config import GRAU, KOELN_ROT  # noqa: E402

INK = "#1A1A1A"
MUTED = "#6B6B6B"
GRID = "#E6E6E6"
LAT0 = 50.94

KOELN_CMAP = LinearSegmentedColormap.from_list("koeln", ["#FFFFFF", "#F7C6CB", KOELN_ROT, "#8C0010"])
KOELN_CMAP_WR = LinearSegmentedColormap.from_list("koeln_wr", ["#FFFFFF", KOELN_ROT])

plt.rcParams.update(
    {
        "svg.hashsalt": "kvb-rad",
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "axes.edgecolor": GRID,
        "axes.labelcolor": MUTED,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "text.color": INK,
    }
)


def _save(fig, path: Path) -> None:
    """Diagramme als SVG; Karten als PNG mit reduzierter Palette, damit das Repo klein bleibt."""
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.suffix == ".png":
        import io

        from PIL import Image

        buf = io.BytesIO()
        fig.savefig(buf, format="png", dpi=160, bbox_inches="tight", facecolor="white")
        img = Image.open(buf).convert("RGB").quantize(colors=256, method=Image.Quantize.MAXCOVERAGE, dither=Image.Dither.NONE)
        img.save(path, format="PNG", optimize=True)
    else:
        fig.savefig(path, format="svg", bbox_inches="tight", metadata={"Date": None}, facecolor="white")
    plt.close(fig)


def _geom_path(geom) -> MplPath:
    polys = getattr(geom, "geoms", [geom])
    paths = []
    for p in polys:
        for ring in [p.exterior, *p.interiors]:
            paths.append(MplPath(np.asarray(ring.coords)[:, :2], closed=True))
    return MplPath.make_compound_path(*paths)


def _map_axes(title: str, subtitle: str):
    fig, ax = plt.subplots(figsize=(9, 9.6))
    ax.set_aspect(1 / np.cos(np.radians(LAT0)))
    ax.axis("off")
    fig.text(0.02, 0.985, title, fontsize=15, fontweight="bold", va="top")
    fig.text(0.02, 0.955, subtitle, fontsize=10, color=MUTED, va="top")
    return fig, ax


def _bezirk_outlines(ax) -> None:
    props, geoms = geo.load()
    for nr in props["nr_stadtbezirk"].unique():
        g = geo.dissolve([geoms[i] for i in props.index[props["nr_stadtbezirk"] == nr]])
        ax.add_patch(PathPatch(_geom_path(g), facecolor="none", edgecolor=INK, linewidth=1.1, zorder=4))


def choropleth(values: pd.Series, path: Path, title: str, subtitle: str, legend: str) -> None:
    """Stadtteile eingefärbt von Weiß (0) bis Kölner Rot (Maximum), mit Namen."""
    props, geoms = geo.load()
    v = values.reindex(props["nummer"]).fillna(0).to_numpy(dtype=float)
    vmax = max(v.max(), 1)
    norm = Normalize(0, vmax)
    fig, ax = _map_axes(title, subtitle)
    for g, val in zip(geoms, v):
        ax.add_patch(PathPatch(_geom_path(g), facecolor=KOELN_CMAP_WR(norm(val)), edgecolor="#9A9A9A", linewidth=0.4, zorder=2))
    _bezirk_outlines(ax)
    for (_, row), g, val in zip(props.iterrows(), geoms, v):
        pt = g.representative_point()
        dark = norm(val) > 0.6
        ax.text(pt.x, pt.y, row["name"].replace("-", "-\n", 1) if len(row["name"]) > 13 else row["name"],
                fontsize=5, ha="center", va="center", color="white" if dark else INK, zorder=5, linespacing=0.9)
    minx, miny, maxx, maxy = geo.city_outline().bounds
    ax.set_xlim(minx - 0.005, maxx + 0.005)
    ax.set_ylim(miny - 0.005, maxy + 0.005)
    sm = plt.cm.ScalarMappable(cmap=KOELN_CMAP_WR, norm=norm)
    cax = fig.add_axes([0.62, 0.10, 0.3, 0.015])
    cb = fig.colorbar(sm, cax=cax, orientation="horizontal")
    cb.outline.set_edgecolor(GRID)
    cb.set_label(legend, color=MUTED, fontsize=9)
    _save(fig, path)


def density(lat, lng, path: Path, title: str, subtitle: str) -> None:
    """Hexagon-Dichtekarte der aktuellen Positionen, auf das Stadtgebiet zugeschnitten."""
    props, geoms = geo.load()
    outline = geo.city_outline()
    minx, miny, maxx, maxy = outline.bounds
    fig, ax = _map_axes(title, subtitle)
    clip = PathPatch(_geom_path(outline), facecolor="none", edgecolor="none")
    ax.add_patch(clip)
    lng = np.asarray(lng, float)
    lat = np.asarray(lat, float)
    hb = ax.hexbin(
        lng, lat, gridsize=(46, 30), extent=(minx, maxx, miny, maxy), cmap=KOELN_CMAP_WR,
        mincnt=0, linewidths=0.2, edgecolors="#F2F2F2", zorder=1, norm=PowerNorm(0.5),
    )
    hb.set_clip_path(clip)
    for g in geoms:
        ax.add_patch(PathPatch(_geom_path(g), facecolor="none", edgecolor="#B0B0B0", linewidth=0.3, zorder=3))
    _bezirk_outlines(ax)
    ax.set_xlim(minx - 0.005, maxx + 0.005)
    ax.set_ylim(miny - 0.005, maxy + 0.005)
    cax = fig.add_axes([0.62, 0.10, 0.3, 0.015])
    cb = fig.colorbar(hb, cax=cax, orientation="horizontal")
    cb.outline.set_edgecolor(GRID)
    hex_km = (maxx - minx) * 111.32 * np.cos(np.radians(LAT0)) / 46
    cb.set_label(f"Räder je Wabe (ca. {round(hex_km * 1000, -2):.0f} m breit, Wurzelskala)", color=MUTED, fontsize=9)
    _save(fig, path)


def _bar_axes(title: str, subtitle: str, figsize=(9, 3.6)):
    fig, ax = plt.subplots(figsize=figsize)
    for s in ["top", "right", "left"]:
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#BDBDBD")
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)
    fig.text(0.0, 1.06, title, fontsize=13, fontweight="bold", transform=ax.transAxes)
    fig.text(0.0, 1.0, subtitle, fontsize=9, color=MUTED, transform=ax.transAxes)
    return fig, ax


def hourly_bars(today: pd.Series, avg: pd.Series, path: Path, title: str, subtitle: str,
                ylabel: str, today_label: str, avg_label: str, fmt: str = "{:.0f}") -> None:
    fig, ax = _bar_axes(title, subtitle)
    x = np.arange(24)
    ax.bar(x, today.fillna(0).to_numpy(), width=0.72, color=KOELN_ROT, label=today_label, zorder=2)
    if avg.notna().any():
        ax.step(np.r_[x - 0.5, 23.5], np.r_[avg.to_numpy(), avg.to_numpy()[-1]], where="post",
                color=INK, linewidth=1.6, label=avg_label, zorder=3)
    ax.set_xticks(x, [f"{h}" for h in x])
    ax.set_xlim(-0.6, 23.6)
    ax.set_xlabel("Stunde (Berliner Zeit)")
    ax.set_ylabel(ylabel)
    ax.legend(frameon=False, loc="upper left", fontsize=9, ncols=2, bbox_to_anchor=(0, 0.99))
    ax.set_ylim(0, max(np.nanmax(np.r_[today.fillna(0).to_numpy(), avg.fillna(0).to_numpy()]) * 1.25, 1))
    _save(fig, path)


def daily_bars(daily: pd.DataFrame, path: Path, title: str, subtitle: str) -> None:
    fig, ax = _bar_axes(title, subtitle)
    d = daily.tail(90)
    x = pd.to_datetime(d["datum"])
    ax.bar(x, d["fahrten"], width=0.75, color=KOELN_ROT, zorder=2)
    ax.set_ylabel("Fahrten pro Tag")
    if len(d) <= 14:
        ax.set_xticks(x, [t.strftime("%-d.%-m.") for t in x])
    else:
        import matplotlib.dates as mdates

        ax.xaxis.set_major_formatter(mdates.DateFormatter("%-d.%-m."))
    ax.set_ylim(0, max(d["fahrten"].max() * 1.15, 1))
    _save(fig, path)


__all__ = ["choropleth", "density", "hourly_bars", "daily_bars", "GRAU"]
