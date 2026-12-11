from kvb_rad import feed, geo
from conftest import feed_xml

DOM = (50.94130, 6.95810)  # Kölner Dom, Altstadt/Nord
EHRENFELD = (50.95120, 6.91650)


def test_parse_reads_bikes_and_meta():
    xml = feed_xml([("1", *DOM, True), ("2", *EHRENFELD, False), ("2", *DOM, False)], booked=7)
    meta, bikes = feed.parse(xml)
    assert meta["booked_bikes"] == 7
    assert list(bikes["bike"]) == ["1", "2"]  # doppelte Nummern fallen raus
    assert bikes.loc[0, "station"] and not bikes.loc[1, "station"]


def test_assign_stadtteil(project):
    props, _ = geo.load()
    assert len(props) == 86
    nr = geo.assign([DOM[0], EHRENFELD[0], 52.52], [DOM[1], EHRENFELD[1], 13.40])
    names = dict(zip(props["nummer"], props["name"]))
    assert names[nr[0]] == "Altstadt/Nord"
    assert names[nr[1]] == "Ehrenfeld"
    assert nr[2] == ""  # Berlin liegt nicht in Köln
