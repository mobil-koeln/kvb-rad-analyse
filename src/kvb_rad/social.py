"""Social-Preview-Bild für GitHub (1280 × 640 px)."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap, PowerNorm  # noqa: E402
from matplotlib.patches import PathPatch  # noqa: E402
from matplotlib.path import Path as MplPath  # noqa: E402

from . import geo, stats  # noqa: E402
from .charts import CARD, MUTED, PANEL, TEXT, TEXT2  # noqa: E402
from .config import ROT, root  # noqa: E402

W, H, PAD = 1280, 640, 95  # Pixel; oben und unten bleiben PAD Pixel frei
TOP, BOTTOM = 1 - PAD / H, PAD / H
LAT0 = 50.94
ROT_CMAP = LinearSegmentedColormap.from_list("grau_rot", [PANEL, ROT])  # wie die Karten in der README


def _geom_path(geom) -> MplPath:
    paths = []
    for p in getattr(geom, "geoms", [geom]):
        for ring in [p.exterior, *p.interiors]:
            paths.append(MplPath(np.asarray(ring.coords)[:, :2], closed=True))
    return MplPath.make_compound_path(*paths)


def build(path: Path | None = None) -> Path:
    path = path or root() / "docs" / "social.png"
    vis = stats.visible_state()
    fig = plt.figure(figsize=(W / 100, H / 100), dpi=100, facecolor=CARD)

    # Roter Balken links
    fig.add_axes([0, 0, 0.012, 1]).set_facecolor(ROT)
    for ax in fig.axes:
        ax.set_axis_off()
        ax.add_patch(plt.Rectangle((0, 0), 1, 1, color=ROT, transform=ax.transAxes))

    # Textblock kompakt und vertikal mittig: GitHub schneidet das Bild oben und unten ab.
    x, top = 0.06, 0.75
    fig.text(x, top, "KVB-Rad Analyse", fontsize=40, fontweight="bold", color=TEXT, va="top")
    fig.text(x, top - 0.105, "Köln", fontsize=40, fontweight="bold", color=ROT, va="top")
    body = [
        ("Wo stehen die Räder, welche fahren am meisten,", TEXT2, 0.0),
        ("wann und wie schnell wird gefahren?", TEXT2, 0.048),
        ("Offene Daten · alle 5 Minuten aktualisiert", MUTED, 0.115),
    ]
    for text, color, dy in body:
        fig.text(x, top - 0.26 - dy, text, fontsize=17, color=color, va="top")
    fig.text(x, 1 - top - 0.015, "github.com/mobil-koeln/kvb-rad-analyse", fontsize=13, color=MUTED, va="bottom")

    ax = fig.add_axes([0.56, BOTTOM, 0.42, TOP - BOTTOM])
    ax.set_axis_off()
    ax.set_aspect(1 / np.cos(np.radians(LAT0)))
    outline = geo.city_outline()
    minx, miny, maxx, maxy = outline.bounds
    clip = PathPatch(_geom_path(outline), facecolor="none", edgecolor="none")
    ax.add_patch(clip)
    hb = ax.hexbin(
        vis["lng"].astype(float), vis["lat"].astype(float), gridsize=(40, 26),
        extent=(minx, maxx, miny, maxy), cmap=ROT_CMAP, norm=PowerNorm(0.38),
        mincnt=0, linewidths=0.4, edgecolors=CARD,
    )
    hb.set_clip_path(clip)
    ax.add_patch(PathPatch(_geom_path(outline), facecolor="none", edgecolor=TEXT2, linewidth=1.4))
    ax.set_xlim(minx - 0.005, maxx + 0.005)
    ax.set_ylim(miny - 0.005, maxy + 0.005)

    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, format="png", dpi=100, facecolor=CARD)
    plt.close(fig)
    return path
