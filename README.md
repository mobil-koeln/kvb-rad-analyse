# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-2.%20Januar%202027%2C%2015%3A04%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 2. Januar 2027, 15:04 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.064-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.064"> <img src="https://img.shields.io/badge/Fahrten%20heute-2.997-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 2.997"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/48b78606a6922edda32e69a0a4110abdee2afb48/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.064 |
| … davon an einer Station | 685 |
| … davon frei im Stadtgebiet abgestellt | 1.379 |
| … davon außerhalb der Kölner Stadtgrenze | 41 |
| Fahrten heute | 2.997 |
| Bewegte Räder heute | 1.042 |
| Gefahrene Strecke heute (Luftlinie) | 4.535,4 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.513 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,1 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,9 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 220.299 |
| Abrufe des Live-Feeds | 6.207 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/48b78606a6922edda32e69a0a4110abdee2afb48/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Sa, 2. Januar)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221596` | 6 | 19,7 | 6,7 |
| 2 | `224476` | 11 | 18,1 | 6,3 |
| 3 | `223161` | 9 | 15,6 | 3,1 |
| 4 | `220341` | 8 | 15,6 | 4,4 |
| 5 | `220975` | 5 | 15,2 | 6,1 |
| 6 | `223321` | 7 | 15,2 | 7,2 |
| 7 | `223966` | 6 | 14,9 | 5,5 |
| 8 | `220141` | 6 | 14,9 | 4,7 |
| 9 | `221839` | 9 | 14,6 | 3,7 |
| 10 | `224455` | 8 | 14,4 | 3,4 |

</td>
<td valign="top">

<b>Diese Woche (KW 53)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223502` | 50 | 98,0 | 5,2 |
| 2 | `220056` | 54 | 93,1 | 4,4 |
| 3 | `221487` | 58 | 89,6 | 4,3 |
| 4 | `221899` | 41 | 86,4 | 4,9 |
| 5 | `223001` | 59 | 86,3 | 3,9 |
| 6 | `220023` | 50 | 84,4 | 5,4 |
| 7 | `223727` | 43 | 80,2 | 5,7 |
| 8 | `220359` | 49 | 78,6 | 4,4 |
| 9 | `225088` | 45 | 78,2 | 4,4 |
| 10 | `222701` | 36 | 76,0 | 6,8 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Januar 2027)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223966` | 17 | 37,3 | 5,8 |
| 2 | `224713` | 20 | 35,9 | 4,5 |
| 3 | `223829` | 13 | 33,6 | 6,7 |
| 4 | `220975` | 12 | 32,1 | 6,1 |
| 5 | `224064` | 16 | 30,8 | 4,7 |
| 6 | `222604` | 15 | 29,6 | 3,5 |
| 7 | `221916` | 14 | 28,1 | 4,3 |
| 8 | `224974` | 16 | 28,0 | 3,3 |
| 9 | `220974` | 12 | 27,8 | 4,7 |
| 10 | `223321` | 11 | 27,3 | 7,2 |

</td>
<td valign="top">

<b>Dieses Jahr (2027)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223966` | 17 | 37,3 | 5,8 |
| 2 | `224713` | 20 | 35,9 | 4,5 |
| 3 | `223829` | 13 | 33,6 | 6,7 |
| 4 | `220975` | 12 | 32,1 | 6,1 |
| 5 | `224064` | 16 | 30,8 | 4,7 |
| 6 | `222604` | 15 | 29,6 | 3,5 |
| 7 | `221916` | 14 | 28,1 | 4,3 |
| 8 | `224974` | 16 | 28,0 | 3,3 |
| 9 | `220974` | 12 | 27,8 | 4,7 |
| 10 | `223321` | 11 | 27,3 | 7,2 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/48b78606a6922edda32e69a0a4110abdee2afb48/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/48b78606a6922edda32e69a0a4110abdee2afb48/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/48b78606a6922edda32e69a0a4110abdee2afb48/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 11 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 180 | 72,9 |
| 2 | Mülheim | Mülheim | 104 | 14,5 |
| 3 | Deutz | Innenstadt | 101 | 19,1 |
| 4 | Poll | Porz | 80 | 15,5 |
| 5 | Niehl | Nippes | 79 | 6,6 |
| 6 | Neustadt/Nord | Innenstadt | 74 | 21,4 |
| 7 | Ossendorf | Ehrenfeld | 69 | 10,1 |
| 8 | Zollstock | Rodenkirchen | 66 | 13,1 |
| 9 | Nippes | Nippes | 64 | 21,3 |
| 10 | Ehrenfeld | Ehrenfeld | 61 | 16,1 |
| 11 | Altstadt/Süd | Innenstadt | 61 | 26,3 |
| 12 | Sülz | Lindenthal | 59 | 11,4 |
| 13 | Neustadt/Süd | Innenstadt | 52 | 18,2 |
| 14 | Kalk | Kalk | 52 | 17,9 |
| 15 | Lindenthal | Lindenthal | 50 | 6,5 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 468 | 23,1 % | 28,5 |
| Lindenthal | 277 | 13,7 % | 6,7 |
| Mülheim | 272 | 13,4 % | 5,2 |
| Nippes | 269 | 13,3 % | 8,5 |
| Ehrenfeld | 221 | 10,9 % | 9,2 |
| Rodenkirchen | 187 | 9,2 % | 3,4 |
| Kalk | 169 | 8,4 % | 4,5 |
| Porz | 123 | 6,1 % | 1,6 |
| Chorweiler | 37 | 1,8 % | 0,5 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/48b78606a6922edda32e69a0a4110abdee2afb48/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **13–14 Uhr** (546 Fahrten). Ø Strecke heute: **1.513 m** Luftlinie, Ø Geschwindigkeit: **8,1 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 21 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 69 | 228,5 | 1.637 | 1.765 | 9,6 | 7,2 |
| 01–02 Uhr | 47 | 160,8 | 1.229 | 1.913 | 8,5 | 7,4 |
| 02–03 Uhr | 20 | 122,9 | 1.561 | 2.061 | 7,2 | 6,9 |
| 03–04 Uhr | 36 | 96,2 | 1.682 | 2.038 | 7,8 | 7,2 |
| 04–05 Uhr | 24 | 77,8 | 1.495 | 1.874 | 7,5 | 7,6 |
| 05–06 Uhr | 36 | 81,2 | 1.399 | 1.660 | 8,6 | 7,1 |
| 06–07 Uhr | 40 | 143,9 | 1.671 | 1.513 | 9,3 | 6,8 |
| 07–08 Uhr | 71 | 334,3 | 1.270 | 1.578 | 7,7 | 8,0 |
| 08–09 Uhr | 136 | 411,7 | 1.496 | 1.621 | 8,6 | 7,3 |
| 09–10 Uhr | 260 | 435,7 | 1.615 | 1.574 | 8,2 | 7,5 |
| 10–11 Uhr | 360 | 416,9 | 1.609 | 1.539 | 8,7 | 7,1 |
| 11–12 Uhr | 442 | 528,0 | 1.543 | 1.503 | 7,9 | 6,8 |
| 12–13 Uhr | 462 | 616,2 | 1.559 | 1.471 | 7,5 | 6,8 |
| 13–14 Uhr | 546 | 698,4 | 1.490 | 1.479 | 7,7 | 6,6 |
| 14–15 Uhr | 448 | 670,0 | 1.365 | 1.526 | 8,3 | 6,6 |
| 15–16 Uhr | 0 | 728,4 | – | 1.552 | – | 6,5 |
| 16–17 Uhr | 0 | 788,5 | – | 1.583 | – | 6,5 |
| 17–18 Uhr | 0 | 819,0 | – | 1.635 | – | 6,5 |
| 18–19 Uhr | 0 | 767,2 | – | 1.587 | – | 6,6 |
| 19–20 Uhr | 0 | 657,2 | – | 1.547 | – | 6,3 |
| 20–21 Uhr | 0 | 524,9 | – | 1.579 | – | 6,6 |
| 21–22 Uhr | 0 | 423,3 | – | 1.583 | – | 6,9 |
| 22–23 Uhr | 0 | 365,4 | – | 1.648 | – | 7,0 |
| 23–24 Uhr | 0 | 294,6 | – | 1.685 | – | 6,7 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/48b78606a6922edda32e69a0a4110abdee2afb48/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Altstadt/Nord ↔ Neustadt/Nord | 5977 | 1,1 |
| 2 | Altstadt/Süd ↔ Neustadt/Süd | 5114 | 1,1 |
| 3 | Lindenthal ↔ Sülz | 5040 | 1,2 |
| 4 | Lindenthal ↔ Neustadt/Süd | 4942 | 1,6 |
| 5 | Neustadt/Süd ↔ Sülz | 4755 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 4578 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 4075 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 3657 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 3359 | 1,7 |
| 10 | Ehrenfeld ↔ Lindenthal | 3080 | 2,1 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `29852` | Bickendorf | 21,3 Tage |
| 2 | `224994` | Bhf Stümpen - KVB | 21,3 Tage |
| 3 | `225035` | (H) Humboldtstr | 21,3 Tage |
| 4 | `221505` | (H) Merkenich Mitte (R) | 21,3 Tage |
| 5 | `221382` | Anna-Lindh-Str. | 21,3 Tage |
| 6 | `223176` | Anna-Lindh-Str. | 21,3 Tage |
| 7 | `222983` | Teufelsbergstraße/Kallbergstraße | 21,3 Tage |
| 8 | `224261` | Worringen | 21,3 Tage |
| 9 | `221059` | Anna-Lindh-Str. | 21,3 Tage |
| 10 | `221245` | Teufelsbergstraße/Kallbergstraße | 21,3 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/48b78606a6922edda32e69a0a4110abdee2afb48/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Sa 2.1. | 2.997 | 4.535,4 | 19 | 2.152 | 183 |
| Fr 1.1. | 4.653 | 7.613,0 | 53 | 2.200 | 292 |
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
