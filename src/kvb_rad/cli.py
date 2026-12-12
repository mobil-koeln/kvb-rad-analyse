"""Kommandozeile: uv run kvb-rad <befehl>."""

from __future__ import annotations

import argparse
import sys
from datetime import datetime


def cmd_geo(_):
    from . import geo

    print(f"{geo.download()} Stadtteile gespeichert: {geo.geo_path()}")


def cmd_collect(_):
    from . import collect

    r = collect.run()
    print(f"{r['ts']}: {r['bikes']} Räder sichtbar, {r['moves']} Bewegungen ({r['trips']} Fahrten)")


def cmd_report(args):
    from . import report

    now = datetime.fromisoformat(args.now) if args.now else None
    report.build(now=now)
    print("README.md und docs/images aktualisiert")


def cmd_social(_):
    from . import social

    print(f"Social-Preview gespeichert: {social.build()}")


def cmd_pin_images(args):
    from . import report
    from .config import root

    readme = root() / "README.md"
    readme.write_text(report.pin_images(readme.read_text(encoding="utf-8"), args.sha), encoding="utf-8")
    print(f"README-Bilder auf Commit {args.sha[:10]} gesetzt")


def cmd_run(args):
    cmd_collect(args)
    cmd_report(args)


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="kvb-rad", description="KVB-Rad Analyse")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("geo", help="Stadtteile vom Geoportal Köln laden").set_defaults(func=cmd_geo)
    sub.add_parser("collect", help="Live-Feed abrufen und Historie fortschreiben").set_defaults(func=cmd_collect)
    r = sub.add_parser("report", help="Statistiken, Grafiken und README erzeugen")
    r.add_argument("--now", help="Stichzeitpunkt (ISO, Standard: jetzt)")
    r.set_defaults(func=cmd_report)
    sub.add_parser("social", help="Social-Preview-Bild für GitHub erzeugen").set_defaults(func=cmd_social)
    pi = sub.add_parser("pin-images", help="README-Bilder auf einen Commit im Branch images verlinken")
    pi.add_argument("sha", help="Commit-SHA im Branch images")
    pi.set_defaults(func=cmd_pin_images)
    sub.add_parser("run", help="Abruf und Bericht").set_defaults(func=cmd_run, now=None)
    args = p.parse_args(argv)
    args.func(args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
