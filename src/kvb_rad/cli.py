"""Kommandozeile: uv run kvb-rad <befehl>."""

from __future__ import annotations

import argparse
import sys
from datetime import datetime, time, timedelta, timezone

from . import store
from .config import TZ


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
    meta = store.load_meta()
    if args.mark_published:
        meta["last_published"] = datetime.now(TZ).date().isoformat()
        store.save_meta(meta)
    print("README.md und docs/images aktualisiert")


def cmd_should_publish(args):
    """Druckt 'true', wenn der tägliche Bericht fällig ist (ab 23:40 Berliner Zeit, einmal am Tag)."""
    now = datetime.now(TZ)
    last = store.load_meta().get("last_published", "")
    today = now.date().isoformat()
    yesterday = (now.date() - timedelta(days=1)).isoformat()
    due = (last != today and now.time() >= time(23, 40)) or last < yesterday
    print("true" if due else "false")


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="kvb-rad", description="KVB-Rad Analyse")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("geo", help="Stadtteile vom Geoportal Köln laden").set_defaults(func=cmd_geo)
    sub.add_parser("collect", help="Live-Feed abrufen und Historie fortschreiben").set_defaults(func=cmd_collect)
    r = sub.add_parser("report", help="Statistiken, Grafiken und README erzeugen")
    r.add_argument("--now", help="Stichzeitpunkt (ISO, Standard: jetzt)")
    r.add_argument("--mark-published", action="store_true", help="Veröffentlichung in meta.json vermerken")
    r.set_defaults(func=cmd_report)
    sub.add_parser("should-publish", help="Ist der Tagesbericht fällig?").set_defaults(func=cmd_should_publish)
    args = p.parse_args(argv)
    args.func(args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
