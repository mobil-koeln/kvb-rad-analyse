# Methodik

## Was der Feed zeigt

Der nextbike-Feed für Köln (`city=14`) listet alle **abgestellten** KVB-Räder: an Stationen und frei im
Stadtgebiet. Ein ausgeliehenes Rad fehlt im Feed, bis es wieder abgestellt ist. Fahrten selbst stehen
nicht im Feed, sie lassen sich nur aus Positionswechseln ableiten.

## Bewegungen erkennen

Jeder Abruf (alle zehn Minuten) wird mit der letzten bekannten Position jedes Rades verglichen
([`collect.py`](../src/kvb_rad/collect.py)):

1. Liegt die neue Position **mindestens 100 m** (Luftlinie) von der alten entfernt, entsteht eine Bewegung.
2. Bei weniger als 100 m bleibt die alte Position gespeichert. So summiert sich GPS-Rauschen nicht auf.
3. Fehlt ein Rad im Feed, bleibt seine letzte Position erhalten. Taucht es woanders wieder auf, beginnt
   die Bewegung beim letzten Abruf, in dem es noch am alten Ort stand.

## Fahrt oder Umsetzung?

Eine Bewegung gilt als **Umsetzung** (`relocation`), wenn mindestens eins zutrifft:

| Regel | Grund |
|---|---|
| mehr als 25 km/h im Schnitt | schneller als ein Leihrad, also Transporter |
| mehr als 20 km Luftlinie | untypisch für eine Leihfahrt |
| mehr als 24 Stunden zwischen den Sichtungen | Werkstatt oder Lager |
| mindestens 3 Räder im selben Abruf vom selben ~200-m-Feld ins selbe ~200-m-Feld | Sammeltransport |

Die Geschwindigkeit ist eine Untergrenze, denn die gemessene Dauer ist länger als die Fahrt. Alles
andere zählt als **Fahrt** (`trip`). Die Statistiken in der README verwenden nur Fahrten.

## Grenzen

* **Luftlinie:** Die echte Strecke ist länger, oft um 20 bis 40 Prozent.
* **Untergrenze:** Rundfahrten zurück zum Startort und mehrere Fahrten zwischen zwei Abrufen fehlen.
* **Zeitauflösung:** Start und Ende sind auf etwa einen Abrufabstand genau. GitHub startet geplante Läufe
  manchmal verspätet; dann werden die Lücken größer.
* **Zuordnung zur Stunde:** Eine Fahrt zählt zur Stunde ihres Starts (Berliner Zeit).
* **Durchschnitt je Stunde:** Er teilt die Fahrten einer Stunde durch die Zahl der Tage, an denen in
  dieser Stunde tatsächlich abgerufen wurde. Fehlende Abrufe verzerren den Schnitt so nicht nach unten.
* **Stadtgrenze:** Räder außerhalb Kölns (z. B. in Nachbarstädten) zählen im Feed mit, aber zu keinem Stadtteil.

## Grafiken

* Karten: Stadtteile bzw. Waben eingefärbt von Weiß (keine Räder) bis Kölner Rot (`#E2001A`, die meisten).
  Die Dichtekarte nutzt eine Wurzelskala, damit neben der Innenstadt auch die Außenbezirke unterscheidbar bleiben.
* Die Karten sind PNG mit reduzierter Farbpalette, die Diagramme SVG. So wächst das Repository durch die
  täglichen Commits nur langsam.
