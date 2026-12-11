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
    for img in ["karte-stadtteile.png", "karte-dichte.png", "karte-fahrten.png",
                "fahrten-pro-stunde.svg", "distanz-pro-stunde.svg", "verlauf.svg"]:
        assert (project / "docs" / "images" / img).stat().st_size > 1000


def test_periods_start_on_monday():
    p = stats.periods(datetime(2026, 12, 11, 12, tzinfo=timezone.utc))
    assert [x.key for x in p] == ["heute", "woche", "monat", "jahr"]
    assert p[1].start.weekday() == 0 and p[1].start.day == 7
    assert p[3].start.month == 1
