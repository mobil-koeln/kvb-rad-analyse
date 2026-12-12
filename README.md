# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-12.%20Dezember%202026%2C%2007%3A42%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 12. Dezember 2026, 07:42 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.533-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.533"> <img src="https://img.shields.io/badge/Fahrten%20heute-7-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 7"></p>
<!-- /generated:lastrun -->

Ein offenes Datenprodukt zu den **KVB-Rädern in Köln**. Alle fünf Minuten liest eine Pipeline den
Live-Feed von nextbike, schreibt mit, **wo jedes Rad steht** und **wann es sich bewegt hat**, und erzeugt
diese Seite neu.

* **Wer fährt am meisten:** die meistgefahrenen Räder heute, diese Woche, diesen Monat und dieses Jahr.
* **Wo die Räder stehen:** je Stadtteil und Stadtbezirk, als Karte von Weiß (keine) bis Rot (die meisten).
* **Wann gefahren wird:** Fahrten pro Stunde, Ø Strecke und Ø Geschwindigkeit je Stunde.
* **Offene Historie:** alle Positionswechsel als CSV in [`data/`](data), frei weiterverwendbar.

## Auf einen Blick

<p align="center">
  <img src="docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.533 |
| … davon an einer Station | 656 |
| … davon frei im Stadtgebiet abgestellt | 1.877 |
| … davon außerhalb der Kölner Stadtgrenze | 84 |
| Fahrten heute | 7 |
| Bewegte Räder heute | 6 |
| Gefahrene Strecke heute (Luftlinie) | 5,0 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 712 m |
| Typische Fahrzeit heute (Median, geschätzt) | 4 min |
| Ø Geschwindigkeit heute (Luftlinie) | 13,2 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 13,2 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 7 |
| Abrufe des Live-Feeds | 3 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

Gezählt werden die Kilometer Luftlinie aller erkannten Fahrten eines Rades. Die Kalenderwoche beginnt am Montag.

<!-- generated:top -->
<table>
<tr>
<td valign="top">

<b>Heute (Sa, 12. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222196` | 1 | 1,5 | 1,5 |
| 2 | `224346` | 1 | 1,4 | 1,4 |
| 3 | `221774` | 1 | 0,9 | 0,9 |
| 4 | `221499` | 1 | 0,5 | 0,5 |
| 5 | `224170` | 1 | 0,4 | 0,4 |
| 6 | `220145` | 2 | 0,4 | 0,2 |

</td>
<td valign="top">

<b>Diese Woche (KW 50)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222196` | 1 | 1,5 | 1,5 |
| 2 | `224346` | 1 | 1,4 | 1,4 |
| 3 | `221774` | 1 | 0,9 | 0,9 |
| 4 | `221499` | 1 | 0,5 | 0,5 |
| 5 | `224170` | 1 | 0,4 | 0,4 |
| 6 | `220145` | 2 | 0,4 | 0,2 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222196` | 1 | 1,5 | 1,5 |
| 2 | `224346` | 1 | 1,4 | 1,4 |
| 3 | `221774` | 1 | 0,9 | 0,9 |
| 4 | `221499` | 1 | 0,5 | 0,5 |
| 5 | `224170` | 1 | 0,4 | 0,4 |
| 6 | `220145` | 2 | 0,4 | 0,2 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222196` | 1 | 1,5 | 1,5 |
| 2 | `224346` | 1 | 1,4 | 1,4 |
| 3 | `221774` | 1 | 0,9 | 0,9 |
| 4 | `221499` | 1 | 0,5 | 0,5 |
| 5 | `224170` | 1 | 0,4 | 0,4 |
| 6 | `220145` | 2 | 0,4 | 0,2 |

</td>
</tr>
</table>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Weiß (keine) bis Rot (die meisten)"></td>
    <td width="50%"><img src="docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Weiß (keine) bis Rot (die meisten)"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Mülheim | Mülheim | 161 | 22,5 |
| 2 | Sülz | Lindenthal | 126 | 24,4 |
| 3 | Nippes | Nippes | 120 | 40,0 |
| 4 | Altstadt/Nord | Innenstadt | 118 | 47,8 |
| 5 | Zollstock | Rodenkirchen | 117 | 23,2 |
| 6 | Niehl | Nippes | 94 | 7,9 |
| 7 | Ehrenfeld | Ehrenfeld | 94 | 24,8 |
| 8 | Lindenthal | Lindenthal | 93 | 12,2 |
| 9 | Kalk | Kalk | 79 | 27,2 |
| 10 | Altstadt/Süd | Innenstadt | 79 | 34,1 |
| 11 | Neuehrenfeld | Ehrenfeld | 77 | 30,4 |
| 12 | Deutz | Innenstadt | 76 | 14,3 |
| 13 | Neustadt/Süd | Innenstadt | 64 | 22,4 |
| 14 | Bilderstöckchen | Nippes | 59 | 15,8 |
| 15 | Bickendorf | Ehrenfeld | 59 | 25,6 |

In 12 von 86 Stadtteilen steht gerade kein einziges Rad.

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Lindenthal | 406 | 16,6 % | 9,8 |
| Innenstadt | 385 | 15,7 % | 23,5 |
| Nippes | 375 | 15,3 % | 11,9 |
| Rodenkirchen | 313 | 12,8 % | 5,7 |
| Ehrenfeld | 311 | 12,7 % | 12,9 |
| Mülheim | 302 | 12,3 % | 5,7 |
| Kalk | 227 | 9,3 % | 6,0 |
| Porz | 80 | 3,3 % | 1,0 |
| Chorweiler | 50 | 2,0 % | 0,7 |
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<table>
  <tr>
    <td width="33%"><img src="docs/images/fahrten-pro-stunde.svg" width="100%"
       alt="Balkendiagramm: begonnene Fahrten je Stunde heute, mit dem Durchschnitt der Vortage als helle Marke"></td>
    <td width="33%"><img src="docs/images/distanz-pro-stunde.svg" width="100%"
       alt="Balkendiagramm: durchschnittliche Strecke einer Fahrt in Metern je Stunde heute, mit dem Durchschnitt der Vortage als helle Marke"></td>
    <td width="33%"><img src="docs/images/geschwindigkeit-pro-stunde.svg" width="100%"
       alt="Balkendiagramm: durchschnittliche Geschwindigkeit in km/h je Stunde heute, mit dem Durchschnitt der Vortage als helle Marke"></td>
  </tr>
</table>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **07–08 Uhr** (7 Fahrten). Ø Strecke heute: **712 m** Luftlinie, Ø Geschwindigkeit: **13,2 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

Noch keine Vortage erfasst.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 0 | – | – | – | – | – |
| 01–02 Uhr | 0 | – | – | – | – | – |
| 02–03 Uhr | 0 | – | – | – | – | – |
| 03–04 Uhr | 0 | – | – | – | – | – |
| 04–05 Uhr | 0 | – | – | – | – | – |
| 05–06 Uhr | 0 | – | – | – | – | – |
| 06–07 Uhr | 0 | – | – | – | – | – |
| 07–08 Uhr | 7 | – | 712 | – | 13,2 | – |
| 08–09 Uhr | 0 | – | – | – | – | – |
| 09–10 Uhr | 0 | – | – | – | – | – |
| 10–11 Uhr | 0 | – | – | – | – | – |
| 11–12 Uhr | 0 | – | – | – | – | – |
| 12–13 Uhr | 0 | – | – | – | – | – |
| 13–14 Uhr | 0 | – | – | – | – | – |
| 14–15 Uhr | 0 | – | – | – | – | – |
| 15–16 Uhr | 0 | – | – | – | – | – |
| 16–17 Uhr | 0 | – | – | – | – | – |
| 17–18 Uhr | 0 | – | – | – | – | – |
| 18–19 Uhr | 0 | – | – | – | – | – |
| 19–20 Uhr | 0 | – | – | – | – | – |
| 20–21 Uhr | 0 | – | – | – | – | – |
| 21–22 Uhr | 0 | – | – | – | – | – |
| 22–23 Uhr | 0 | – | – | – | – | – |
| 23–24 Uhr | 0 | – | – | – | – | – |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="docs/images/karte-fahrten.svg" width="400"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

**Häufigste Verbindungen zwischen zwei Stadtteilen** (letzte 30 Tage, beide Richtungen zusammen)

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Ehrenfeld ↔ Neuehrenfeld | 2 | 0,2 |
| 2 | Bickendorf ↔ Ossendorf | 1 | 0,9 |
| 3 | Lindenthal ↔ Neustadt/Süd | 1 | 1,4 |
| 4 | Nippes ↔ Weidenpesch | 1 | 1,5 |
<!-- /generated:verbindungen -->

**Am längsten unbewegt** (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `29852` | Bickendorf | 12 min |
| 2 | `223812` | Humboldt/Gremberg | 12 min |
| 3 | `223800` | Raderberg | 12 min |
| 4 | `223803` | Bilderstöckchen | 12 min |
| 5 | `223804` | Kalk | 12 min |
| 6 | `223805` | Zollstock | 12 min |
| 7 | `223806` | Zollstock | 12 min |
| 8 | `223808` | Mülheim | 12 min |
| 9 | `223810` | Mülheim | 12 min |
| 10 | `223813` | Humboldt/Gremberg | 12 min |
<!-- /generated:standzeit -->

## Verlauf

<p align="center">
  <img src="docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Sa 12.12. | 7 | 5,0 | 0 | 2.532 | 3 |
<!-- /generated:verlauf -->

## So entstehen die Zahlen

Der Feed zeigt nur **abgestellte** Räder. Ein Rad in Fahrt verschwindet aus dem Feed und taucht am Ziel
wieder auf. Die Pipeline vergleicht deshalb jeden Abruf mit der letzten bekannten Position jedes Rades:

* Steht ein Rad **mindestens 100 m** vom letzten Ort entfernt, zählt das als Bewegung. Kleinere Sprünge sind GPS-Rauschen.
* **Start** ist der letzte Abruf, in dem das Rad noch am alten Ort stand, **Ende** der erste Abruf am neuen Ort.
  Bei fünf Minuten Abstand sind Zeiten also auf etwa fünf Minuten genau.
* Die **Strecke** ist die Luftlinie zwischen Start und Ziel. Die echte Fahrstrecke ist länger.
* Die **Fahrzeit** wird geschätzt: Ausleihe und Rückgabe liegen jeweils in der Mitte zwischen zwei Abrufen.
  Die **Ø Geschwindigkeit** ist die Summe aller Strecken geteilt durch die Summe aller Fahrzeiten.
* Nicht jede Bewegung ist eine Fahrt. Als **Umsetzung** durch den Betreiber gilt sie, wenn das Rad
  schneller als 25 km/h, weiter als 20 km oder länger als 24 Stunden unterwegs war, oder wenn mindestens drei
  Räder im selben Abruf vom selben Ort zum selben Ort wechseln (Transporter). Umsetzungen fehlen in allen Fahrten-Statistiken.
* Eine Rundfahrt, die am Startort endet, und mehrere Fahrten zwischen zwei Abrufen bleiben unsichtbar.
  Die Zahl der Fahrten ist deshalb eine **Untergrenze**.
* Tage und Stunden zählen in **Berliner Zeit**.

Mehr dazu in [docs/methodik.md](docs/methodik.md), die Datenablage steht in [docs/daten.md](docs/daten.md).

## Selbst ausführen

Voraussetzung ist [uv](https://docs.astral.sh/uv/).

```sh
make setup     # Abhängigkeiten installieren (uv sync)
make collect   # einen Abruf machen und die Historie fortschreiben
make report    # Statistiken, Grafiken und diese README neu erzeugen
make update    # beides (wie die Pipeline)
make watch     # alle 5 Minuten abrufen, bis Strg+C
make test      # Tests
make geo       # Stadtteil-Grenzen neu vom Geoportal Köln laden
```

## Automatisierung

[`.github/workflows/collect.yml`](.github/workflows/collect.yml) läuft alle fünf Minuten: Feed abrufen,
Historie fortschreiben, Grafiken und README neu erzeugen, committen. Den Takt gibt eine Azure Logic App
vor, die den Workflow über die GitHub-API startet; GitHubs eigener Zeitplan bleibt als Reserve eingetragen.
Fällt ein Lauf aus, ist der Abstand bis zum nächsten Abruf größer. Über *Actions → Update KVB-Rad data → Run workflow*
lässt sich ein Lauf auch von Hand starten.

## Quellen und Lizenz

* **Positionen:** Live-Feed von nextbike für KVB-Rad Köln (`maps2.nextbike.net`, city=14), veröffentlicht über das
  [Open-Data-Angebot der KVB](https://kvb.koeln/service/open_data.html). Es gelten die dort genannten Nutzungsbedingungen.
* **Stadtteile:** [Geoportal der Stadt Köln](https://geoportal.stadt-koeln.de/), Dienst *Basiskarten/kgg*, Ebene *Stadtteil*.
* **Code:** MIT-Lizenz, siehe [LICENSE](LICENSE).

Dieses Projekt ist privat und steht in keiner Verbindung zur KVB, zu nextbike oder zur Stadt Köln.
