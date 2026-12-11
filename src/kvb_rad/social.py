"""Social-Preview-Bild für GitHub (1280 × 640 px)."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import PathPatch
from matplotlib.colors import PowerNorm

from . import charts, geo, stats
from .config import ROT, root

INK = "#1A1A1A"
W, H, PAD = 1280, 640, 95  # Pixel; oben und unten bleiben PAD Pixel frei
TOP, BOTTOM = 1 - PAD / H, PAD / H
MUTED = "#6B6B6B"


def build(path: Path | None = None) -> Path:
    path = path or root() / "docs" / "social.png"
    vis = stats.visible_state()
    fig = plt.figure(figsize=(W / 100, H / 100), dpi=100, facecolor="white")

    # Roter Balken links
    fig.add_axes([0, 0, 0.012, 1]).set_facecolor(ROT)
    for ax in fig.axes:
        ax.set_axis_off()
        ax.add_patch(plt.Rectangle((0, 0), 1, 1, color=ROT, transform=ax.transAxes))

    fig.text(0.06, TOP, "KVB-Rad Analyse", fontsize=46, fontweight="bold", color=INK, va="top")
    fig.text(0.06, TOP - 0.13, "Köln", fontsize=46, fontweight="bold", color=ROT, va="top")
    lines = [
        "Wo stehen die Räder, welche fahren am meisten,",
        "wann und wie schnell wird gefahren?",
        "",
        "Offene Daten · alle 10 Minuten aktualisiert",
    ]
    for i, line in enumerate(lines):
        fig.text(0.06, TOP - 0.34 - i * 0.055, line, fontsize=19, color=INK if i < 2 else MUTED, va="top")
    fig.text(0.06, BOTTOM, "github.com/mobil-koeln/kvb-rad-analyse", fontsize=15, color=MUTED, va="bottom")

    ax = fig.add_axes([0.56, BOTTOM, 0.42, TOP - BOTTOM])
    ax.set_axis_off()
    ax.set_aspect(1 / np.cos(np.radians(charts.LAT0)))
    outline = geo.city_outline()
    minx, miny, maxx, maxy = outline.bounds
    clip = PathPatch(charts._geom_path(outline), facecolor="none", edgecolor="none")
    ax.add_patch(clip)
    hb = ax.hexbin(
        vis["lng"].astype(float), vis["lat"].astype(float), gridsize=(40, 26),
        extent=(minx, maxx, miny, maxy), cmap=charts.ROT_CMAP, norm=PowerNorm(0.5),
        mincnt=0, linewidths=0.3, edgecolors="#F2F2F2",
    )
    hb.set_clip_path(clip)
    ax.add_patch(PathPatch(charts._geom_path(outline), facecolor="none", edgecolor=INK, linewidth=1.6))
    ax.set_xlim(minx - 0.005, maxx + 0.005)
    ax.set_ylim(miny - 0.005, maxy + 0.005)

    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, format="png", dpi=100, facecolor="white")
    plt.close(fig)
    return path
