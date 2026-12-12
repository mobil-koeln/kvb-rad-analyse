import re
from datetime import datetime, timedelta, timezone

from kvb_rad import collect, report, stats
from conftest import feed_xml

A = (50.94130, 6.95810)
B = (50.95120, 6.91650)


def test_de_format():
    assert report.de(12345.678, 1) == "12.345,7"
    assert report.de(float("nan")) == "–"


def test_report_fills_readme(project):
    t0 = datetime(2026, 12, 11, 7, 0, tzinfo=timezone.utc)
    collect.run(t0, feed_xml([("7", *A, False), ("8", *B, True)]))
    collect.run(t0 + timedelta(minutes=10), feed_xml([("7", *B, False), ("8", *B, True)]))
    collect.run(t0 + timedelta(minutes=20), feed_xml([("7", *A, False), ("8", *B, True)]))
    report.build(now=t0 + timedelta(minutes=30))
    text = (project / "README.md").read_text()
    assert "`7`" in text and "| 1 | `7` | 2 | 6,2 | 3,1 |" in text
    assert "Ehrenfeld ↔ Altstadt/Nord" in text or "Altstadt/Nord ↔ Ehrenfeld" in text
    for img in ["karte-stadtteile.svg", "karte-dichte.svg", "karte-fahrten.svg",
                "wann-gefahren.svg", "verlauf.svg", "top-raeder.svg", "stadtteile-ohne-rad.svg", "auf-einen-blick.svg"]:
        assert (project / "docs" / "images" / img).stat().st_size > 1000


def test_report_without_history(project):
    """Frisch zurückgesetzt: keine Logs, kein Zustand. Der Bericht darf nicht abbrechen."""
    report.build(now=datetime(2026, 12, 11, 7, 0, tzinfo=timezone.utc))
    assert "Noch keine Fahrten erfasst" in (project / "README.md").read_text()
    assert (project / "docs" / "images" / "verlauf.svg").exists()


def test_pin_images_to_commit():
    sha = "a" * 40
    text = ('<img src="docs/images/karte-dichte.svg">'
            f'<img src="{report.RAW}{"b" * 40}/docs/images/verlauf.svg">'
            f'<img src="docs/images/top-raeder.svg?v=0123456789">')
    out = report.pin_images(text, sha)
    assert out.count(f'{report.RAW}{sha}/docs/images/') == 3
    assert "?v=" not in out and "b" * 40 not in out
    assert report.pin_images(out, sha) == out


def test_periods_start_on_monday():
    p = stats.periods(datetime(2026, 12, 11, 12, tzinfo=timezone.utc))
    assert [x.key for x in p] == ["heute", "woche", "monat", "jahr"]
    assert p[1].start.weekday() == 0 and p[1].start.day == 7
    assert p[3].start.month == 1


def test_ride_time_estimate():
    import pandas as pd

    tz = "Europe/Berlin"
    polls = pd.date_range("2026-12-11 08:00", periods=7, freq="10min", tz=tz)
    snaps = pd.DataFrame({"time": polls, "ts": polls.astype(str)})
    moves = pd.DataFrame(
        {
            "start": [polls[0], polls[0]],
            "end": [polls[1], polls[3]],  # ein Intervall bzw. drei Intervalle
            "km": [1.0, 3.0],
        }
    )
    m = stats.add_ride_time(moves, snaps)
    assert abs(m.loc[0, "h"] * 60 - 10 / 3) < 1e-6  # W/3
    assert abs(m.loc[1, "h"] * 60 - 20) < 1e-6  # W - Δ
    assert abs(stats.speed(m) - 4.0 / (m["h"].sum())) < 1e-9
