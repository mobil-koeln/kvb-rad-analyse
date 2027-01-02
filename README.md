# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-2.%20Januar%202027%2C%2018%3A34%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 2. Januar 2027, 18:34 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.039-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.039"> <img src="https://img.shields.io/badge/Fahrten%20heute-5.162-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 5.162"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/98b11799db789979cddf0318d79bae20994d7592/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.039 |
| … davon an einer Station | 663 |
| … davon frei im Stadtgebiet abgestellt | 1.376 |
| … davon außerhalb der Kölner Stadtgrenze | 39 |
| Fahrten heute | 5.162 |
| Bewegte Räder heute | 1.268 |
| Gefahrene Strecke heute (Luftlinie) | 7.713,8 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.494 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,6 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,9 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 222.464 |
| Abrufe des Live-Feeds | 6.250 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/98b11799db789979cddf0318d79bae20994d7592/docs/images/top-raeder.svg" width="800"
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
| 1 | `223161` | 13 | 24,8 | 3,6 |
| 2 | `221596` | 7 | 23,4 | 6,7 |
| 3 | `224455` | 13 | 23,0 | 3,4 |
| 4 | `221195` | 12 | 22,0 | 3,1 |
| 5 | `222116` | 11 | 20,8 | 4,5 |
| 6 | `220267` | 7 | 20,7 | 5,8 |
| 7 | `221602` | 11 | 20,5 | 3,9 |
| 8 | `224177` | 12 | 19,8 | 4,3 |
| 9 | `220951` | 11 | 19,7 | 5,9 |
| 10 | `224476` | 12 | 19,3 | 6,3 |

</td>
<td valign="top">

<b>Diese Woche (KW 53)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223502` | 52 | 100,2 | 5,2 |
| 2 | `223001` | 62 | 93,9 | 3,9 |
| 3 | `220056` | 55 | 93,9 | 4,4 |
| 4 | `220023` | 53 | 92,6 | 5,4 |
| 5 | `221487` | 59 | 90,5 | 4,3 |
| 6 | `221899` | 42 | 88,8 | 4,9 |
| 7 | `220359` | 52 | 88,2 | 4,4 |
| 8 | `225088` | 47 | 85,0 | 5,8 |
| 9 | `221633` | 49 | 84,0 | 5,0 |
| 10 | `223727` | 45 | 82,0 | 5,7 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Januar 2027)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224713` | 23 | 41,2 | 4,5 |
| 2 | `223966` | 19 | 39,9 | 5,8 |
| 3 | `223829` | 16 | 38,1 | 6,7 |
| 4 | `224064` | 19 | 36,9 | 4,7 |
| 5 | `220838` | 14 | 33,9 | 6,1 |
| 6 | `222284` | 19 | 33,3 | 5,2 |
| 7 | `224209` | 18 | 33,1 | 3,8 |
| 8 | `220975` | 13 | 32,8 | 6,1 |
| 9 | `223161` | 18 | 32,1 | 3,6 |
| 10 | `224407` | 20 | 32,1 | 3,8 |

</td>
<td valign="top">

<b>Dieses Jahr (2027)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224713` | 23 | 41,2 | 4,5 |
| 2 | `223966` | 19 | 39,9 | 5,8 |
| 3 | `223829` | 16 | 38,1 | 6,7 |
| 4 | `224064` | 19 | 36,9 | 4,7 |
| 5 | `220838` | 14 | 33,9 | 6,1 |
| 6 | `222284` | 19 | 33,3 | 5,2 |
| 7 | `224209` | 18 | 33,1 | 3,8 |
| 8 | `220975` | 13 | 32,8 | 6,1 |
| 9 | `223161` | 18 | 32,1 | 3,6 |
| 10 | `224407` | 20 | 32,1 | 3,8 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/98b11799db789979cddf0318d79bae20994d7592/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/98b11799db789979cddf0318d79bae20994d7592/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/98b11799db789979cddf0318d79bae20994d7592/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 11 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 149 | 60,4 |
| 2 | Mülheim | Mülheim | 96 | 13,4 |
| 3 | Deutz | Innenstadt | 95 | 17,9 |
| 4 | Nippes | Nippes | 81 | 27,0 |
| 5 | Poll | Porz | 77 | 14,9 |
| 6 | Sülz | Lindenthal | 76 | 14,7 |
| 7 | Niehl | Nippes | 75 | 6,3 |
| 8 | Ossendorf | Ehrenfeld | 71 | 10,4 |
| 9 | Altstadt/Süd | Innenstadt | 64 | 27,6 |
| 10 | Neustadt/Süd | Innenstadt | 64 | 22,4 |
| 11 | Ehrenfeld | Ehrenfeld | 62 | 16,4 |
| 12 | Neustadt/Nord | Innenstadt | 61 | 17,6 |
| 13 | Kalk | Kalk | 57 | 19,6 |
| 14 | Zollstock | Rodenkirchen | 53 | 10,5 |
| 15 | Lindenthal | Lindenthal | 45 | 5,9 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 433 | 21,6 % | 26,4 |
| Lindenthal | 290 | 14,5 % | 7,0 |
| Nippes | 281 | 14,1 % | 8,9 |
| Mülheim | 266 | 13,3 % | 5,0 |
| Ehrenfeld | 232 | 11,6 % | 9,6 |
| Rodenkirchen | 174 | 8,7 % | 3,2 |
| Kalk | 170 | 8,5 % | 4,5 |
| Porz | 118 | 5,9 % | 1,5 |
| Chorweiler | 36 | 1,8 % | 0,5 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/98b11799db789979cddf0318d79bae20994d7592/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **16–17 Uhr** (631 Fahrten). Ø Strecke heute: **1.494 m** Luftlinie, Ø Geschwindigkeit: **7,6 km/h**.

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
| 07–08 Uhr | 72 | 334,3 | 1.271 | 1.578 | 4,5 | 8,0 |
| 08–09 Uhr | 136 | 411,7 | 1.496 | 1.621 | 8,6 | 7,3 |
| 09–10 Uhr | 260 | 435,7 | 1.615 | 1.574 | 8,2 | 7,5 |
| 10–11 Uhr | 360 | 416,9 | 1.609 | 1.539 | 8,7 | 7,1 |
| 11–12 Uhr | 442 | 528,0 | 1.543 | 1.503 | 7,9 | 6,8 |
| 12–13 Uhr | 463 | 616,2 | 1.556 | 1.471 | 7,2 | 6,8 |
| 13–14 Uhr | 547 | 698,4 | 1.489 | 1.479 | 7,5 | 6,6 |
| 14–15 Uhr | 552 | 670,0 | 1.475 | 1.526 | 7,4 | 6,6 |
| 15–16 Uhr | 613 | 728,4 | 1.575 | 1.552 | 7,2 | 6,5 |
| 16–17 Uhr | 631 | 788,5 | 1.449 | 1.583 | 7,1 | 6,5 |
| 17–18 Uhr | 607 | 819,0 | 1.421 | 1.635 | 7,5 | 6,5 |
| 18–19 Uhr | 207 | 767,2 | 1.113 | 1.587 | 8,5 | 6,6 |
| 19–20 Uhr | 0 | 657,2 | – | 1.547 | – | 6,3 |
| 20–21 Uhr | 0 | 524,9 | – | 1.579 | – | 6,6 |
| 21–22 Uhr | 0 | 423,3 | – | 1.583 | – | 6,9 |
| 22–23 Uhr | 0 | 365,4 | – | 1.648 | – | 7,0 |
| 23–24 Uhr | 0 | 294,6 | – | 1.685 | – | 6,7 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/98b11799db789979cddf0318d79bae20994d7592/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Altstadt/Nord ↔ Neustadt/Nord | 6047 | 1,1 |
| 2 | Altstadt/Süd ↔ Neustadt/Süd | 5169 | 1,1 |
| 3 | Lindenthal ↔ Sülz | 5071 | 1,2 |
| 4 | Lindenthal ↔ Neustadt/Süd | 4972 | 1,6 |
| 5 | Neustadt/Süd ↔ Sülz | 4806 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 4611 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 4109 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 3686 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 3398 | 1,7 |
| 10 | Ehrenfeld ↔ Lindenthal | 3097 | 2,1 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `223980` | Anna-Lindh-Str. | 21,5 Tage |
| 2 | `29852` | Bickendorf | 21,5 Tage |
| 3 | `223579` | Bhf Stümpen - KVB | 21,5 Tage |
| 4 | `223602` | Bhf Stümpen - KVB | 21,5 Tage |
| 5 | `225035` | (H) Humboldtstr | 21,5 Tage |
| 6 | `221245` | Teufelsbergstraße/Kallbergstraße | 21,5 Tage |
| 7 | `224845` | Bhf Stümpen - KVB | 21,5 Tage |
| 8 | `220956` | Birkenweg (H) | 21,5 Tage |
| 9 | `221059` | Anna-Lindh-Str. | 21,5 Tage |
| 10 | `220705` | Bhf Stümpen - KVB | 21,5 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/98b11799db789979cddf0318d79bae20994d7592/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Sa 2.1. | 5.162 | 7.713,8 | 24 | 2.131 | 226 |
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
