# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-11.%20Dezember%202026%2C%2022%3A26%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 11. Dezember 2026, 22:26 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.441-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.441"> <img src="https://img.shields.io/badge/Fahrten%20heute-1.520-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 1.520"></p>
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
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.441 |
| … davon an einer Station | 707 |
| … davon frei im Stadtgebiet abgestellt | 1.734 |
| … davon außerhalb der Kölner Stadtgrenze | 81 |
| Fahrten heute | 1.520 |
| Bewegte Räder heute | 980 |
| Gefahrene Strecke heute (Luftlinie) | 2.452,5 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.613 m |
| Typische Fahrzeit heute (Median, geschätzt) | 15 min |
| Ø Geschwindigkeit heute (Luftlinie) | 5,7 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 5,7 km/h |
| Fahrten seit Beginn (11. Dezember 2026) | 1.520 |
| Abrufe des Live-Feeds | 13 |
<!-- /generated:kennzahlen -->

## Welche Räder fahren am meisten?

Gezählt werden die Kilometer Luftlinie aller erkannten Fahrten eines Rades. Die Kalenderwoche beginnt am Montag.

<!-- generated:top -->
<table>
<tr>
<td valign="top">

<b>Heute (Fr, 11. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224970` | 2 | 11,7 | 7,0 |
| 2 | `220570` | 4 | 9,2 | 2,3 |
| 3 | `223839` | 1 | 9,0 | 9,0 |
| 4 | `223934` | 1 | 9,0 | 9,0 |
| 5 | `220849` | 3 | 9,0 | 4,1 |
| 6 | `222705` | 3 | 8,9 | 4,2 |
| 7 | `224589` | 3 | 8,8 | 4,0 |
| 8 | `220374` | 2 | 8,8 | 5,8 |
| 9 | `221425` | 3 | 8,6 | 4,0 |
| 10 | `222029` | 4 | 8,5 | 3,3 |

</td>
<td valign="top">

<b>Diese Woche (KW 50)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224970` | 2 | 11,7 | 7,0 |
| 2 | `220570` | 4 | 9,2 | 2,3 |
| 3 | `223839` | 1 | 9,0 | 9,0 |
| 4 | `223934` | 1 | 9,0 | 9,0 |
| 5 | `220849` | 3 | 9,0 | 4,1 |
| 6 | `222705` | 3 | 8,9 | 4,2 |
| 7 | `224589` | 3 | 8,8 | 4,0 |
| 8 | `220374` | 2 | 8,8 | 5,8 |
| 9 | `221425` | 3 | 8,6 | 4,0 |
| 10 | `222029` | 4 | 8,5 | 3,3 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224970` | 2 | 11,7 | 7,0 |
| 2 | `220570` | 4 | 9,2 | 2,3 |
| 3 | `223839` | 1 | 9,0 | 9,0 |
| 4 | `223934` | 1 | 9,0 | 9,0 |
| 5 | `220849` | 3 | 9,0 | 4,1 |
| 6 | `222705` | 3 | 8,9 | 4,2 |
| 7 | `224589` | 3 | 8,8 | 4,0 |
| 8 | `220374` | 2 | 8,8 | 5,8 |
| 9 | `221425` | 3 | 8,6 | 4,0 |
| 10 | `222029` | 4 | 8,5 | 3,3 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224970` | 2 | 11,7 | 7,0 |
| 2 | `220570` | 4 | 9,2 | 2,3 |
| 3 | `223839` | 1 | 9,0 | 9,0 |
| 4 | `223934` | 1 | 9,0 | 9,0 |
| 5 | `220849` | 3 | 9,0 | 4,1 |
| 6 | `222705` | 3 | 8,9 | 4,2 |
| 7 | `224589` | 3 | 8,8 | 4,0 |
| 8 | `220374` | 2 | 8,8 | 5,8 |
| 9 | `221425` | 3 | 8,6 | 4,0 |
| 10 | `222029` | 4 | 8,5 | 3,3 |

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
| 1 | Altstadt/Nord | Innenstadt | 189 | 76,6 |
| 2 | Ehrenfeld | Ehrenfeld | 159 | 42,0 |
| 3 | Mülheim | Mülheim | 158 | 22,1 |
| 4 | Neustadt/Süd | Innenstadt | 156 | 54,5 |
| 5 | Altstadt/Süd | Innenstadt | 108 | 46,6 |
| 6 | Neustadt/Nord | Innenstadt | 95 | 27,5 |
| 7 | Sülz | Lindenthal | 90 | 17,4 |
| 8 | Niehl | Nippes | 81 | 6,8 |
| 9 | Kalk | Kalk | 79 | 27,2 |
| 10 | Nippes | Nippes | 75 | 25,0 |
| 11 | Deutz | Innenstadt | 74 | 14,0 |
| 12 | Bickendorf | Ehrenfeld | 73 | 31,6 |
| 13 | Lindenthal | Lindenthal | 53 | 6,9 |
| 14 | Zollstock | Rodenkirchen | 53 | 10,5 |
| 15 | Bilderstöckchen | Nippes | 50 | 13,4 |

In 13 von 86 Stadtteilen steht gerade kein einziges Rad.

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 622 | 26,4 % | 37,9 |
| Ehrenfeld | 346 | 14,7 % | 14,4 |
| Nippes | 299 | 12,7 % | 9,5 |
| Mülheim | 296 | 12,5 % | 5,6 |
| Lindenthal | 276 | 11,7 % | 6,6 |
| Kalk | 204 | 8,6 % | 5,4 |
| Rodenkirchen | 195 | 8,3 % | 3,6 |
| Porz | 74 | 3,1 % | 0,9 |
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
Meiste Fahrten heute: **20–21 Uhr** (800 Fahrten). Ø Strecke heute: **1.613 m** Luftlinie, Ø Geschwindigkeit: **5,7 km/h**.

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
| 19–20 Uhr | 190 | – | 1.626 | – | 6,6 | – |
| 20–21 Uhr | 800 | – | 1.601 | – | 6,8 | – |
| 21–22 Uhr | 515 | – | 1.656 | – | 4,4 | – |
| 22–23 Uhr | 15 | – | 642 | – | 16,5 | – |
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
| 1 | Altstadt/Süd ↔ Neustadt/Süd | 54 | 1,1 |
| 2 | Ehrenfeld ↔ Neustadt/Nord | 53 | 1,9 |
| 3 | Neustadt/Süd ↔ Sülz | 47 | 1,6 |
| 4 | Ehrenfeld ↔ Neuehrenfeld | 36 | 1,1 |
| 5 | Lindenthal ↔ Neustadt/Süd | 36 | 1,6 |
| 6 | Altstadt/Nord ↔ Altstadt/Süd | 30 | 1,2 |
| 7 | Neustadt/Nord ↔ Neustadt/Süd | 29 | 1,6 |
| 8 | Neustadt/Nord ↔ Nippes | 28 | 1,3 |
| 9 | Ehrenfeld ↔ Neustadt/Süd | 28 | 2,5 |
| 10 | Altstadt/Nord ↔ Neustadt/Süd | 28 | 1,8 |
<!-- /generated:verbindungen -->

**Am längsten unbewegt** (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225108` | Deutz | 3 Std. |
| 2 | `29852` | Bickendorf | 3 Std. |
| 3 | `220000` | außerhalb Kölns | 3 Std. |
| 4 | `220001` | St Andreas (R) | 3 Std. |
| 5 | `220003` | Ehrenfeld | 3 Std. |
| 6 | `220004` | Klettenberg | 3 Std. |
| 7 | `220005` | Obenmarspforten | 3 Std. |
| 8 | `220006` | Zündorf Ranzeler Str. | 3 Std. |
| 9 | `225045` | Bickendorf | 3 Std. |
| 10 | `225046` | St Andreas (R) | 3 Std. |
<!-- /generated:standzeit -->

## Verlauf

<p align="center">
  <img src="docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Fr 11.12. | 1.520 | 2.452,5 | 19 | 2.403 | 13 |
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
