# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-12.%20Dezember%202026%2C%2000%3A17%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 12. Dezember 2026, 00:17 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.466-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.466"> <img src="https://img.shields.io/badge/Fahrten%20heute-0-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 0"></p>
<!-- /generated:lastrun -->

Ein offenes Datenprodukt zu den **KVB-Rädern in Köln**. Alle zehn Minuten liest eine Pipeline den
Live-Feed von nextbike, schreibt mit, **wo jedes Rad steht** und **wann es sich bewegt hat**, und erzeugt
diese Seite neu.

* **Wer fährt am meisten:** die meistgefahrenen Räder heute, diese Woche, diesen Monat und dieses Jahr.
* **Wo die Räder stehen:** je Stadtteil und Stadtbezirk, als Karte von Weiß (keine) bis Rot (die meisten).
* **Wann gefahren wird:** Fahrten pro Stunde, Ø Strecke und Ø Geschwindigkeit je Stunde.
* **Offene Historie:** alle Positionswechsel als CSV in [`data/`](data), frei weiterverwendbar.

## Auf einen Blick

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.466 |
| … davon an einer Station | 665 |
| … davon frei im Stadtgebiet abgestellt | 1.801 |
| … davon außerhalb der Kölner Stadtgrenze | 81 |
| Fahrten heute | 0 |
| Bewegte Räder heute | 0 |
| Gefahrene Strecke heute (Luftlinie) | 0,0 km |
| Ø Strecke je Fahrt heute (Luftlinie) | – |
| Typische Fahrzeit heute (Median, geschätzt) | – |
| Ø Geschwindigkeit heute (Luftlinie) | – km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 4,1 km/h |
| Fahrten seit Beginn (11. Dezember 2026) | 2.176 |
| Abrufe des Live-Feeds | 14 |
<!-- /generated:kennzahlen -->

## Welche Räder fahren am meisten?

Gezählt werden die Kilometer Luftlinie aller erkannten Fahrten eines Rades. Die Kalenderwoche beginnt am Montag.

<!-- generated:top -->
<table>
<tr>
<td valign="top">

<b>Heute (Sa, 12. Dezember)</b>

_Noch keine Fahrten erfasst._

</td>
<td valign="top">

<b>Diese Woche (KW 50)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220849` | 4 | 13,1 | 4,1 |
| 2 | `221958` | 2 | 11,7 | 8,4 |
| 3 | `224970` | 2 | 11,7 | 7,0 |
| 4 | `220374` | 3 | 11,5 | 5,8 |
| 5 | `225105` | 4 | 11,4 | 6,6 |
| 6 | `222764` | 4 | 11,1 | 4,1 |
| 7 | `224160` | 5 | 10,5 | 5,2 |
| 8 | `221418` | 2 | 10,5 | 7,9 |
| 9 | `223923` | 3 | 9,8 | 5,5 |
| 10 | `223541` | 2 | 9,8 | 8,4 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220849` | 4 | 13,1 | 4,1 |
| 2 | `221958` | 2 | 11,7 | 8,4 |
| 3 | `224970` | 2 | 11,7 | 7,0 |
| 4 | `220374` | 3 | 11,5 | 5,8 |
| 5 | `225105` | 4 | 11,4 | 6,6 |
| 6 | `222764` | 4 | 11,1 | 4,1 |
| 7 | `224160` | 5 | 10,5 | 5,2 |
| 8 | `221418` | 2 | 10,5 | 7,9 |
| 9 | `223923` | 3 | 9,8 | 5,5 |
| 10 | `223541` | 2 | 9,8 | 8,4 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220849` | 4 | 13,1 | 4,1 |
| 2 | `221958` | 2 | 11,7 | 8,4 |
| 3 | `224970` | 2 | 11,7 | 7,0 |
| 4 | `220374` | 3 | 11,5 | 5,8 |
| 5 | `225105` | 4 | 11,4 | 6,6 |
| 6 | `222764` | 4 | 11,1 | 4,1 |
| 7 | `224160` | 5 | 10,5 | 5,2 |
| 8 | `221418` | 2 | 10,5 | 7,9 |
| 9 | `223923` | 3 | 9,8 | 5,5 |
| 10 | `223541` | 2 | 9,8 | 8,4 |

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
  <tr>
    <td align="center"><sub>Räder je Stadtteil</sub></td>
    <td align="center"><sub>Dichte der Räder in Waben</sub></td>
  </tr>
</table>

<!-- generated:stadtteile -->
**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Mülheim | Mülheim | 157 | 21,9 |
| 2 | Altstadt/Nord | Innenstadt | 154 | 62,4 |
| 3 | Ehrenfeld | Ehrenfeld | 142 | 37,5 |
| 4 | Neustadt/Süd | Innenstadt | 121 | 42,3 |
| 5 | Sülz | Lindenthal | 111 | 21,5 |
| 6 | Altstadt/Süd | Innenstadt | 88 | 38,0 |
| 7 | Nippes | Nippes | 87 | 29,0 |
| 8 | Niehl | Nippes | 86 | 7,2 |
| 9 | Deutz | Innenstadt | 84 | 15,8 |
| 10 | Neustadt/Nord | Innenstadt | 84 | 24,3 |
| 11 | Kalk | Kalk | 83 | 28,5 |
| 12 | Zollstock | Rodenkirchen | 73 | 14,5 |
| 13 | Bickendorf | Ehrenfeld | 72 | 31,2 |
| 14 | Lindenthal | Lindenthal | 69 | 9,0 |
| 15 | Neuehrenfeld | Ehrenfeld | 60 | 23,7 |

In 13 von 86 Stadtteilen steht gerade kein einziges Rad.

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 531 | 22,3 % | 32,4 |
| Ehrenfeld | 346 | 14,5 % | 14,4 |
| Lindenthal | 326 | 13,7 % | 7,8 |
| Nippes | 317 | 13,3 % | 10,0 |
| Mülheim | 300 | 12,6 % | 5,7 |
| Rodenkirchen | 231 | 9,7 % | 4,2 |
| Kalk | 211 | 8,8 % | 5,6 |
| Porz | 75 | 3,1 % | 1,0 |
| Chorweiler | 48 | 2,0 % | 0,7 |
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<table>
  <tr>
    <td width="33%"><img src="docs/images/fahrten-pro-stunde.svg" width="100%"
       alt="Balkendiagramm: begonnene Fahrten je Stunde heute, mit dem Durchschnitt der Vortage als Linie"></td>
    <td width="33%"><img src="docs/images/distanz-pro-stunde.svg" width="100%"
       alt="Balkendiagramm: durchschnittliche Strecke einer Fahrt in Metern je Stunde heute, mit dem Durchschnitt der Vortage als Linie"></td>
    <td width="33%"><img src="docs/images/geschwindigkeit-pro-stunde.svg" width="100%"
       alt="Balkendiagramm: durchschnittliche Geschwindigkeit in km/h je Stunde heute, mit dem Durchschnitt der Vortage als Linie"></td>
  </tr>
  <tr>
    <td align="center"><sub>Fahrten pro Stunde</sub></td>
    <td align="center"><sub>Ø Strecke je Fahrt</sub></td>
    <td align="center"><sub>Ø Geschwindigkeit</sub></td>
  </tr>
</table>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Ø Strecke heute: **– m** Luftlinie, Ø Geschwindigkeit: **– km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 1 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 0 | – | – | – | – | – |
| 01–02 Uhr | 0 | – | – | – | – | – |
| 02–03 Uhr | 0 | – | – | – | – | – |
| 03–04 Uhr | 0 | – | – | – | – | – |
| 04–05 Uhr | 0 | – | – | – | – | – |
| 05–06 Uhr | 0 | – | – | – | – | – |
| 06–07 Uhr | 0 | – | – | – | – | – |
| 07–08 Uhr | 0 | – | – | – | – | – |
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
| 19–20 Uhr | 0 | 190,0 | – | 1.626 | – | 6,6 |
| 20–21 Uhr | 0 | 803,0 | – | 1.603 | – | 6,5 |
| 21–22 Uhr | 0 | 564,0 | – | 1.791 | – | 3,7 |
| 22–23 Uhr | 0 | 619,0 | – | 1.832 | – | 2,8 |
| 23–24 Uhr | 0 | – | – | – | – | – |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

**Häufigste Verbindungen zwischen zwei Stadtteilen** (letzte 30 Tage, beide Richtungen zusammen)

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Altstadt/Süd ↔ Neustadt/Süd | 70 | 1,1 |
| 2 | Neustadt/Süd ↔ Sülz | 66 | 1,6 |
| 3 | Ehrenfeld ↔ Neustadt/Nord | 66 | 1,9 |
| 4 | Ehrenfeld ↔ Neuehrenfeld | 49 | 1,1 |
| 5 | Ehrenfeld ↔ Neustadt/Süd | 43 | 2,6 |
| 6 | Altstadt/Nord ↔ Altstadt/Süd | 42 | 1,3 |
| 7 | Lindenthal ↔ Neustadt/Süd | 42 | 1,7 |
| 8 | Lindenthal ↔ Sülz | 38 | 1,4 |
| 9 | Neustadt/Nord ↔ Nippes | 37 | 1,5 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 33 | 1,7 |
<!-- /generated:verbindungen -->

**Am längsten unbewegt** (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225085` | Bergisch Gladbach S/Busbahnhof KVB | 5 Std. |
| 2 | `225083` | Butzweiler Hof | 5 Std. |
| 3 | `225082` | St Andreas (R) | 5 Std. |
| 4 | `225078` | Neustadt/Nord | 5 Std. |
| 5 | `225077` | Klettenberg | 5 Std. |
| 6 | `225075` | Bilderstöckchen | 5 Std. |
| 7 | `225073` | Riehl | 5 Std. |
| 8 | `225069` | Nippes | 5 Std. |
| 9 | `220036` | Riehl | 5 Std. |
| 10 | `220035` | Rösrather Str./Gröppersgasse | 5 Std. |
<!-- /generated:standzeit -->

## Verlauf

<p align="center">
  <img src="docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Sa 12.12. | 0 | 0,0 | 4 | 2.466 | 1 |
| Fr 11.12. | 2.176 | 3.740,3 | 19 | 2.403 | 13 |
<!-- /generated:verlauf -->

## So entstehen die Zahlen

Der Feed zeigt nur **abgestellte** Räder. Ein Rad in Fahrt verschwindet aus dem Feed und taucht am Ziel
wieder auf. Die Pipeline vergleicht deshalb jeden Abruf mit der letzten bekannten Position jedes Rades:

* Steht ein Rad **mindestens 100 m** vom letzten Ort entfernt, zählt das als Bewegung. Kleinere Sprünge sind GPS-Rauschen.
* **Start** ist der letzte Abruf, in dem das Rad noch am alten Ort stand, **Ende** der erste Abruf am neuen Ort.
  Bei zehn Minuten Abstand sind Zeiten also auf etwa zehn Minuten genau.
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
make watch     # alle 10 Minuten abrufen, bis Strg+C
make test      # Tests
make geo       # Stadtteil-Grenzen neu vom Geoportal Köln laden
```

## Automatisierung

[`.github/workflows/collect.yml`](.github/workflows/collect.yml) läuft alle zehn Minuten: Feed abrufen,
Historie fortschreiben, Grafiken und README neu erzeugen, committen. GitHub startet geplante Läufe
manchmal verspätet, dann sind die Abstände größer. Über *Actions → Update KVB-Rad data → Run workflow*
lässt sich ein Lauf auch von Hand starten.

## Quellen und Lizenz

* **Positionen:** Live-Feed von nextbike für KVB-Rad Köln (`maps2.nextbike.net`, city=14), veröffentlicht über das
  [Open-Data-Angebot der KVB](https://kvb.koeln/service/open_data.html). Es gelten die dort genannten Nutzungsbedingungen.
* **Stadtteile:** [Geoportal der Stadt Köln](https://geoportal.stadt-koeln.de/), Dienst *Basiskarten/kgg*, Ebene *Stadtteil*.
* **Code:** MIT-Lizenz, siehe [LICENSE](LICENSE).

Dieses Projekt ist privat und steht in keiner Verbindung zur KVB, zu nextbike oder zur Stadt Köln.
