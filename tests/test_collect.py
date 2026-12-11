from datetime import datetime, timedelta, timezone

import pandas as pd

from kvb_rad import collect, store
from conftest import feed_xml

T0 = datetime(2026, 12, 11, 8, 0, tzinfo=timezone.utc)
A = (50.94130, 6.95810)
B = (50.95120, 6.91650)  # ~3,1 km von A


def test_haversine():
    d = collect.haversine_m(A[0], A[1], B[0], B[1])
    assert 3000 < d < 3400


def test_trip_jitter_and_missing(project):
    collect.run(T0, feed_xml([("1", *A, False), ("2", *A, False), ("3", *A, True)]))
    # Rad 1 fährt nach B, Rad 2 wackelt 30 m, Rad 3 ist unterwegs (fehlt im Feed)
    r = collect.run(T0 + timedelta(minutes=10), feed_xml([("1", *B, False), ("2", A[0] + 0.00027, A[1], False)]))
    assert r["moves"] == 1 and r["trips"] == 1
    moves = store.read_log("moves")
    assert moves.loc[0, "bike"] == "1"
    assert moves.loc[0, "t_start"] == "2026-12-11T08:00Z"
    assert moves.loc[0, "kind"] == "trip"
    state = store.load_state().set_index("bike")
    assert state.loc["2", "lat"] == A[0]  # Position bleibt bei Rauschen stehen
    assert state.loc["2", "since"] == "2026-12-11T08:00Z"
    assert state.loc["3", "last_seen"] == "2026-12-11T08:00Z"  # fehlendes Rad bleibt im Zustand
    # Rad 3 taucht 40 Minuten später an B auf: Fahrt ab dem letzten Sichtungszeitpunkt
    collect.run(T0 + timedelta(minutes=40), feed_xml([("1", *B, False), ("2", *A, False), ("3", *B, False)]))
    m3 = store.read_log("moves").query("bike == '3'").iloc[0]
    assert m3["t_start"] == "2026-12-11T08:00Z" and m3["t_end"] == "2026-12-11T08:40Z"


def test_relocations(project):
    bikes = [(str(i), *A, False) for i in range(5)]
    collect.run(T0, feed_xml(bikes))
    # drei Räder gemeinsam nach B (Transporter), eines viel zu schnell: 30 km in 10 Minuten
    moved = [(str(i), *B, False) for i in range(3)] + [("3", 51.2, 6.95, False), ("4", *A, False)]
    collect.run(T0 + timedelta(minutes=10), feed_xml(moved))
    kinds = store.read_log("moves").set_index("bike")["kind"]
    assert set(kinds) == {"relocation"}
    assert len(kinds) == 4


def test_logs_and_compression(project):
    collect.run(datetime(2026, 11, 30, 22, 0, tzinfo=timezone.utc), feed_xml([("1", *A, False)]))
    collect.run(datetime(2026, 11, 30, 23, 10, tzinfo=timezone.utc), feed_xml([("1", *B, False)]))  # 1. Dez. Berlin
    files = sorted(p.name for p in (project / "data" / "snapshots").iterdir())
    assert files == ["2026-11.csv.gz", "2026-12.csv"]
    snaps = store.read_log("snapshots")
    assert len(snaps) == 2
    st = store.read_log("stadtteile")
    assert st["ts"].nunique() == 2 and len(st) == 2 * 86
    assert isinstance(snaps, pd.DataFrame)
