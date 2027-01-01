# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-1.%20Januar%202027%2C%2016%3A27%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 1. Januar 2027, 16:27 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.202-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.202"> <img src="https://img.shields.io/badge/Fahrten%20heute-3.336-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 3.336"></p>
<!-- /generated:lastrun -->

Ein offenes Datenprodukt zu den **KVB-Rädern in Köln**. Alle fünf Minuten liest eine Pipeline den
Live-Feed von nextbike, schreibt mit, **wo jedes Rad steht** und **wann es sich bewegt hat**, und erzeugt
diese Seite neu.

* **Wer fährt am meisten:** die meistgefahrenen Räder heute, diese Woche, diesen Monat und dieses Jahr.
* **Wo die Räder stehen:** je Stadtteil und Stadtbezirk, als Karte von Dunkelgrau (keine) bis Rot (die meisten).
* **Wann gefahren wird:** Fahrten pro Stunde, Ø Strecke und Ø Geschwindigkeit je Stunde.
* **Offene Historie:** alle Positionswechsel als CSV in [`data/`](data), frei weiterverwendbar.

<p align="center"><a href="https://to.messeb.com/contact"><img src="https://img.shields.io/badge/-messingfeld-0A66C2?style=flat-square&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0id2hpdGUiIGQ9Ik0yMC40NDcgMjAuNDUyaC0zLjU1NHYtNS41NjljMC0xLjMyOC0uMDI3LTMuMDM3LTEuODUyLTMuMDM3LTEuODUzIDAtMi4xMzYgMS40NDUtMi4xMzYgMi45Mzl2NS42NjdIOS4zNTFWOWgzLjQxNHYxLjU2MWguMDQ2Yy40NzctLjkgMS42MzctMS44NSAzLjM3LTEuODUgMy42MDEgMCA0LjI2NyAyLjM3IDQuMjY3IDUuNDU1djYuMjg2ek01LjMzNyA3LjQzM2EyLjA2MiAyLjA2MiAwIDEgMSAwLTQuMTI1IDIuMDYyIDIuMDYyIDAgMCAxIDAgNC4xMjV6TTcuMTE5IDIwLjQ1MkgzLjU1NVY5aDMuNTY0djExLjQ1MnpNMjIuMjI1IDBIMS43NzFDLjc5MiAwIDAgLjc3NCAwIDEuNzI5djIwLjU0MkMwIDIzLjIyNy43OTIgMjQgMS43NzEgMjRoMjAuNDUxQzIzLjIgMjQgMjQgMjMuMjI3IDI0IDIyLjI3MVYxLjcyOUMyNCAuNzc0IDIzLjIgMCAyMi4yMjIgMGguMDAzeiIvPjwvc3ZnPg==" alt="LinkedIn: messingfeld"></a></p>

## Auf einen Blick

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8da67ca6ce171e114edcdc381cfe3df749121dfb/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.202 |
| … davon an einer Station | 676 |
| … davon frei im Stadtgebiet abgestellt | 1.526 |
| … davon außerhalb der Kölner Stadtgrenze | 42 |
| Fahrten heute | 3.336 |
| Bewegte Räder heute | 1.236 |
| Gefahrene Strecke heute (Luftlinie) | 5.760,4 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.727 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,1 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,9 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 215.985 |
| Abrufe des Live-Feeds | 5.933 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8da67ca6ce171e114edcdc381cfe3df749121dfb/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Fr, 1. Januar)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224091` | 8 | 21,9 | 5,2 |
| 2 | `223464` | 12 | 21,1 | 3,5 |
| 3 | `221916` | 9 | 20,6 | 4,3 |
| 4 | `223082` | 12 | 20,5 | 3,9 |
| 5 | `224209` | 7 | 17,1 | 3,8 |
| 6 | `224713` | 9 | 16,5 | 3,9 |
| 7 | `223886` | 3 | 16,0 | 10,9 |
| 8 | `223097` | 9 | 15,9 | 3,2 |
| 9 | `222749` | 8 | 15,8 | 3,7 |
| 10 | `223498` | 4 | 15,6 | 5,6 |

</td>
<td valign="top">

<b>Diese Woche (KW 53)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223502` | 46 | 86,2 | 4,4 |
| 2 | `220056` | 47 | 83,1 | 4,4 |
| 3 | `223001` | 52 | 79,8 | 3,9 |
| 4 | `221899` | 38 | 79,4 | 4,9 |
| 5 | `220023` | 48 | 77,5 | 5,4 |
| 6 | `221487` | 48 | 76,9 | 4,3 |
| 7 | `222701` | 35 | 73,8 | 6,8 |
| 8 | `221633` | 41 | 70,9 | 5,0 |
| 9 | `221918` | 39 | 70,9 | 4,2 |
| 10 | `221261` | 51 | 70,8 | 4,8 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Januar 2027)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224091` | 8 | 21,9 | 5,2 |
| 2 | `223464` | 12 | 21,1 | 3,5 |
| 3 | `221916` | 9 | 20,6 | 4,3 |
| 4 | `223082` | 12 | 20,5 | 3,9 |
| 5 | `224209` | 7 | 17,1 | 3,8 |
| 6 | `224713` | 9 | 16,5 | 3,9 |
| 7 | `223886` | 3 | 16,0 | 10,9 |
| 8 | `223097` | 9 | 15,9 | 3,2 |
| 9 | `222749` | 8 | 15,8 | 3,7 |
| 10 | `223498` | 4 | 15,6 | 5,6 |

</td>
<td valign="top">

<b>Dieses Jahr (2027)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224091` | 8 | 21,9 | 5,2 |
| 2 | `223464` | 12 | 21,1 | 3,5 |
| 3 | `221916` | 9 | 20,6 | 4,3 |
| 4 | `223082` | 12 | 20,5 | 3,9 |
| 5 | `224209` | 7 | 17,1 | 3,8 |
| 6 | `224713` | 9 | 16,5 | 3,9 |
| 7 | `223886` | 3 | 16,0 | 10,9 |
| 8 | `223097` | 9 | 15,9 | 3,2 |
| 9 | `222749` | 8 | 15,8 | 3,7 |
| 10 | `223498` | 4 | 15,6 | 5,6 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8da67ca6ce171e114edcdc381cfe3df749121dfb/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8da67ca6ce171e114edcdc381cfe3df749121dfb/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8da67ca6ce171e114edcdc381cfe3df749121dfb/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 9 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 119 | 48,2 |
| 2 | Deutz | Innenstadt | 106 | 20,0 |
| 3 | Nippes | Nippes | 102 | 34,0 |
| 4 | Mülheim | Mülheim | 98 | 13,7 |
| 5 | Niehl | Nippes | 94 | 7,9 |
| 6 | Lindenthal | Lindenthal | 85 | 11,1 |
| 7 | Zollstock | Rodenkirchen | 81 | 16,1 |
| 8 | Poll | Porz | 75 | 14,5 |
| 9 | Neustadt/Nord | Innenstadt | 70 | 20,2 |
| 10 | Sülz | Lindenthal | 68 | 13,2 |
| 11 | Ossendorf | Ehrenfeld | 63 | 9,3 |
| 12 | Ehrenfeld | Ehrenfeld | 62 | 16,4 |
| 13 | Neustadt/Süd | Innenstadt | 59 | 20,6 |
| 14 | Kalk | Kalk | 55 | 18,9 |
| 15 | Neuehrenfeld | Ehrenfeld | 53 | 20,9 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 402 | 18,6 % | 24,5 |
| Nippes | 345 | 16,0 % | 10,9 |
| Lindenthal | 339 | 15,7 % | 8,1 |
| Mülheim | 275 | 12,7 % | 5,2 |
| Ehrenfeld | 244 | 11,3 % | 10,1 |
| Rodenkirchen | 216 | 10,0 % | 4,0 |
| Kalk | 178 | 8,2 % | 4,7 |
| Porz | 124 | 5,7 % | 1,6 |
| Chorweiler | 37 | 1,7 % | 0,5 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8da67ca6ce171e114edcdc381cfe3df749121dfb/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **03–04 Uhr** (471 Fahrten). Ø Strecke heute: **1.727 m** Luftlinie, Ø Geschwindigkeit: **8,1 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 20 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 185 | 230,8 | 1.395 | 1.781 | 7,3 | 7,2 |
| 01–02 Uhr | 230 | 157,1 | 1.791 | 1.922 | 7,4 | 7,4 |
| 02–03 Uhr | 407 | 107,9 | 1.946 | 2.085 | 7,8 | 6,9 |
| 03–04 Uhr | 471 | 76,4 | 2.046 | 2.033 | 7,9 | 7,2 |
| 04–05 Uhr | 389 | 61,4 | 1.953 | 1.848 | 8,8 | 7,2 |
| 05–06 Uhr | 193 | 75,3 | 1.766 | 1.646 | 8,8 | 6,9 |
| 06–07 Uhr | 139 | 144,2 | 1.931 | 1.491 | 8,0 | 6,7 |
| 07–08 Uhr | 84 | 346,9 | 1.726 | 1.576 | 8,8 | 8,0 |
| 08–09 Uhr | 78 | 428,4 | 1.870 | 1.619 | 9,1 | 7,3 |
| 09–10 Uhr | 51 | 454,9 | 1.332 | 1.575 | 8,5 | 7,5 |
| 10–11 Uhr | 113 | 432,1 | 1.499 | 1.540 | 7,4 | 7,2 |
| 11–12 Uhr | 159 | 546,5 | 1.654 | 1.501 | 7,8 | 6,7 |
| 12–13 Uhr | 243 | 634,8 | 1.509 | 1.471 | 8,2 | 6,9 |
| 13–14 Uhr | 248 | 721,0 | 1.406 | 1.480 | 8,0 | 6,5 |
| 14–15 Uhr | 136 | 696,8 | 1.310 | 1.528 | 9,2 | 6,6 |
| 15–16 Uhr | 158 | 756,9 | 1.451 | 1.553 | 9,7 | 6,5 |
| 16–17 Uhr | 52 | 816,9 | 996 | 1.586 | 9,5 | 6,5 |
| 17–18 Uhr | 0 | 849,2 | – | 1.636 | – | 6,5 |
| 18–19 Uhr | 0 | 793,6 | – | 1.591 | – | 6,6 |
| 19–20 Uhr | 0 | 679,2 | – | 1.549 | – | 6,3 |
| 20–21 Uhr | 0 | 544,5 | – | 1.582 | – | 6,6 |
| 21–22 Uhr | 0 | 438,8 | – | 1.588 | – | 6,9 |
| 22–23 Uhr | 0 | 377,6 | – | 1.652 | – | 7,0 |
| 23–24 Uhr | 0 | 304,3 | – | 1.688 | – | 6,8 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8da67ca6ce171e114edcdc381cfe3df749121dfb/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Altstadt/Nord ↔ Neustadt/Nord | 5845 | 1,1 |
| 2 | Altstadt/Süd ↔ Neustadt/Süd | 5034 | 1,1 |
| 3 | Lindenthal ↔ Sülz | 4963 | 1,2 |
| 4 | Lindenthal ↔ Neustadt/Süd | 4872 | 1,6 |
| 5 | Neustadt/Süd ↔ Sülz | 4664 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 4495 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 3984 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 3595 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 3295 | 1,7 |
| 10 | Ehrenfeld ↔ Lindenthal | 3019 | 2,1 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `29852` | Bickendorf | 20,4 Tage |
| 2 | `221059` | Anna-Lindh-Str. | 20,4 Tage |
| 3 | `220956` | Birkenweg (H) | 20,4 Tage |
| 4 | `220592` | Immendorf | 20,4 Tage |
| 5 | `220690` | Birkenweg (H) | 20,4 Tage |
| 6 | `224383` | Bhf Stümpen - KVB | 20,4 Tage |
| 7 | `224127` | Aldi Sürth | 20,4 Tage |
| 8 | `224300` | (H) Auguste-Kowalski-Str. | 20,4 Tage |
| 9 | `224261` | Worringen | 20,4 Tage |
| 10 | `221245` | Teufelsbergstraße/Kallbergstraße | 20,4 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8da67ca6ce171e114edcdc381cfe3df749121dfb/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Fr 1.1. | 3.336 | 5.760,4 | 42 | 2.210 | 201 |
| Do 31.12. | 7.840 | 11.439,8 | 101 | 2.217 | 290 |
| Mi 30.12. | 6.998 | 10.256,6 | 151 | 2.206 | 292 |
| Di 29.12. | 9.084 | 13.799,8 | 193 | 2.188 | 291 |
| Mo 28.12. | 7.789 | 11.748,0 | 184 | 2.181 | 291 |
| So 27.12. | 5.718 | 9.234,6 | 62 | 2.153 | 292 |
| Sa 26.12. | 4.436 | 7.226,3 | 32 | 2.201 | 292 |
| Fr 25.12. | 3.345 | 5.166,7 | 22 | 2.251 | 292 |
| Do 24.12. | 4.483 | 6.446,4 | 154 | 2.275 | 292 |
| Mi 23.12. | 9.661 | 14.622,2 | 142 | 2.231 | 291 |
| Di 22.12. | 14.543 | 23.376,5 | 169 | 2.216 | 292 |
| Mo 21.12. | 13.813 | 21.385,8 | 125 | 2.235 | 291 |
| So 20.12. | 10.583 | 18.294,2 | 120 | 2.271 | 293 |
| Sa 19.12. | 12.631 | 20.274,4 | 90 | 2.242 | 294 |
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
