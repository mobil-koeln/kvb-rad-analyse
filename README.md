# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-25.%20Dezember%202026%2C%2023%3A39%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 25. Dezember 2026, 23:39 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.230-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.230"> <img src="https://img.shields.io/badge/Fahrten%20heute-3.261-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 3.261"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/6e71d3abcdffc371248a4edddc0d1927c173568e/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.230 |
| … davon an einer Station | 717 |
| … davon frei im Stadtgebiet abgestellt | 1.513 |
| … davon außerhalb der Kölner Stadtgrenze | 43 |
| Fahrten heute | 3.261 |
| Bewegte Räder heute | 1.128 |
| Gefahrene Strecke heute (Luftlinie) | 5.003,5 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.534 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,3 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,7 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 170.700 |
| Abrufe des Live-Feeds | 3.980 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/6e71d3abcdffc371248a4edddc0d1927c173568e/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Fr, 25. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224998` | 11 | 23,6 | 4,9 |
| 2 | `224768` | 10 | 22,0 | 5,4 |
| 3 | `221851` | 8 | 20,3 | 4,2 |
| 4 | `223467` | 9 | 18,4 | 3,6 |
| 5 | `221159` | 5 | 18,1 | 8,3 |
| 6 | `222227` | 9 | 17,1 | 3,5 |
| 7 | `220987` | 16 | 17,1 | 2,1 |
| 8 | `220291` | 6 | 16,6 | 4,5 |
| 9 | `222094` | 7 | 16,5 | 4,3 |
| 10 | `220662` | 8 | 16,4 | 4,8 |

</td>
<td valign="top">

<b>Diese Woche (KW 52)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221479` | 52 | 104,1 | 5,5 |
| 2 | `224411` | 65 | 96,1 | 5,4 |
| 3 | `224084` | 47 | 94,5 | 4,8 |
| 4 | `224584` | 52 | 94,2 | 5,8 |
| 5 | `222227` | 42 | 93,8 | 7,0 |
| 6 | `220971` | 53 | 87,9 | 4,4 |
| 7 | `223946` | 56 | 87,6 | 7,0 |
| 8 | `223638` | 50 | 86,4 | 6,0 |
| 9 | `221851` | 52 | 85,7 | 4,2 |
| 10 | `222660` | 46 | 85,4 | 5,5 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221479` | 149 | 260,6 | 5,5 |
| 2 | `225082` | 143 | 254,0 | 7,0 |
| 3 | `222641` | 145 | 250,9 | 6,5 |
| 4 | `220213` | 137 | 246,1 | 6,8 |
| 5 | `221671` | 148 | 240,7 | 5,1 |
| 6 | `222800` | 123 | 238,9 | 6,2 |
| 7 | `224249` | 146 | 237,1 | 5,7 |
| 8 | `222126` | 134 | 235,8 | 5,3 |
| 9 | `224084` | 125 | 233,3 | 5,2 |
| 10 | `222712` | 136 | 233,0 | 8,4 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221479` | 149 | 260,6 | 5,5 |
| 2 | `225082` | 143 | 254,0 | 7,0 |
| 3 | `222641` | 145 | 250,9 | 6,5 |
| 4 | `220213` | 137 | 246,1 | 6,8 |
| 5 | `221671` | 148 | 240,7 | 5,1 |
| 6 | `222800` | 123 | 238,9 | 6,2 |
| 7 | `224249` | 146 | 237,1 | 5,7 |
| 8 | `222126` | 134 | 235,8 | 5,3 |
| 9 | `224084` | 125 | 233,3 | 5,2 |
| 10 | `222712` | 136 | 233,0 | 8,4 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/6e71d3abcdffc371248a4edddc0d1927c173568e/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/6e71d3abcdffc371248a4edddc0d1927c173568e/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/6e71d3abcdffc371248a4edddc0d1927c173568e/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 184 | 74,5 |
| 2 | Mülheim | Mülheim | 137 | 19,1 |
| 3 | Ehrenfeld | Ehrenfeld | 95 | 25,1 |
| 4 | Niehl | Nippes | 94 | 7,9 |
| 5 | Ossendorf | Ehrenfeld | 87 | 12,8 |
| 6 | Neuehrenfeld | Ehrenfeld | 80 | 31,6 |
| 7 | Deutz | Innenstadt | 76 | 14,3 |
| 8 | Poll | Porz | 70 | 13,5 |
| 9 | Kalk | Kalk | 63 | 21,7 |
| 10 | Nippes | Nippes | 61 | 20,3 |
| 11 | Neustadt/Nord | Innenstadt | 61 | 17,6 |
| 12 | Zollstock | Rodenkirchen | 60 | 11,9 |
| 13 | Sülz | Lindenthal | 59 | 11,4 |
| 14 | Neustadt/Süd | Innenstadt | 58 | 20,3 |
| 15 | Altstadt/Süd | Innenstadt | 50 | 21,6 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 429 | 19,6 % | 26,1 |
| Ehrenfeld | 337 | 15,4 % | 14,0 |
| Mülheim | 306 | 14,0 % | 5,8 |
| Nippes | 299 | 13,7 % | 9,5 |
| Lindenthal | 258 | 11,8 % | 6,2 |
| Kalk | 199 | 9,1 % | 5,3 |
| Rodenkirchen | 196 | 9,0 % | 3,6 |
| Porz | 114 | 5,2 % | 1,5 |
| Chorweiler | 48 | 2,2 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/6e71d3abcdffc371248a4edddc0d1927c173568e/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **13–14 Uhr** (272 Fahrten). Ø Strecke heute: **1.534 m** Luftlinie, Ø Geschwindigkeit: **7,3 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 13 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 138 | 269,8 | 1.628 | 1.812 | 6,9 | 7,2 |
| 01–02 Uhr | 94 | 184,1 | 1.585 | 1.933 | 7,4 | 7,6 |
| 02–03 Uhr | 78 | 119,1 | 2.097 | 2.048 | 3,6 | 6,9 |
| 03–04 Uhr | 60 | 87,8 | 1.834 | 1.978 | 5,3 | 7,3 |
| 04–05 Uhr | 45 | 70,3 | 1.535 | 1.868 | 3,3 | 7,3 |
| 05–06 Uhr | 43 | 85,6 | 1.778 | 1.665 | 8,9 | 6,7 |
| 06–07 Uhr | 30 | 187,8 | 1.406 | 1.484 | 7,8 | 6,9 |
| 07–08 Uhr | 52 | 472,7 | 1.445 | 1.590 | 9,5 | 8,1 |
| 08–09 Uhr | 59 | 576,9 | 1.669 | 1.633 | 9,5 | 7,1 |
| 09–10 Uhr | 83 | 586,9 | 1.331 | 1.604 | 8,7 | 7,6 |
| 10–11 Uhr | 126 | 514,6 | 1.659 | 1.549 | 8,7 | 7,2 |
| 11–12 Uhr | 164 | 648,7 | 1.630 | 1.509 | 8,0 | 6,7 |
| 12–13 Uhr | 215 | 749,2 | 1.599 | 1.477 | 7,1 | 6,9 |
| 13–14 Uhr | 272 | 874,3 | 1.453 | 1.489 | 7,9 | 6,6 |
| 14–15 Uhr | 252 | 813,2 | 1.415 | 1.548 | 7,9 | 6,7 |
| 15–16 Uhr | 230 | 912,3 | 1.523 | 1.565 | 6,4 | 6,5 |
| 16–17 Uhr | 234 | 982,4 | 1.438 | 1.617 | 7,8 | 6,5 |
| 17–18 Uhr | 181 | 1.042,5 | 1.480 | 1.681 | 6,9 | 6,3 |
| 18–19 Uhr | 173 | 960,5 | 1.357 | 1.618 | 7,0 | 6,7 |
| 19–20 Uhr | 196 | 817,2 | 1.382 | 1.564 | 8,9 | 6,2 |
| 20–21 Uhr | 166 | 662,4 | 1.545 | 1.601 | 8,4 | 6,5 |
| 21–22 Uhr | 183 | 532,5 | 1.707 | 1.603 | 9,1 | 6,7 |
| 22–23 Uhr | 142 | 453,3 | 1.546 | 1.671 | 8,3 | 7,0 |
| 23–24 Uhr | 45 | 353,1 | 1.420 | 1.683 | 10,2 | 6,7 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/6e71d3abcdffc371248a4edddc0d1927c173568e/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Altstadt/Nord ↔ Neustadt/Nord | 4594 | 1,1 |
| 2 | Lindenthal ↔ Neustadt/Süd | 4230 | 1,5 |
| 3 | Lindenthal ↔ Sülz | 4141 | 1,2 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 4055 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 3714 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 3354 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 3103 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 2823 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 2662 | 1,7 |
| 10 | Ehrenfeld ↔ Lindenthal | 2505 | 2,2 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `224261` | Worringen | 13,7 Tage |
| 2 | `224301` | Linnicher Straße  | 13,7 Tage |
| 3 | `225092` | Teufelsbergstraße/Kallbergstraße | 13,7 Tage |
| 4 | `224994` | Bhf Stümpen - KVB | 13,7 Tage |
| 5 | `220095` | (H) Immendorf (R) | 13,7 Tage |
| 6 | `224300` | (H) Auguste-Kowalski-Str. | 13,7 Tage |
| 7 | `224237` | Rondorf | 13,7 Tage |
| 8 | `224219` | Teufelsbergstraße/Kallbergstraße | 13,7 Tage |
| 9 | `224205` | Flittard (H) | 13,7 Tage |
| 10 | `223713` | Teufelsbergstraße/Kallbergstraße | 13,7 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/6e71d3abcdffc371248a4edddc0d1927c173568e/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Fr 25.12. | 3.261 | 5.003,5 | 22 | 2.252 | 288 |
| Do 24.12. | 4.483 | 6.446,4 | 154 | 2.275 | 292 |
| Mi 23.12. | 9.661 | 14.622,2 | 142 | 2.231 | 291 |
| Di 22.12. | 14.543 | 23.376,5 | 169 | 2.216 | 292 |
| Mo 21.12. | 13.813 | 21.385,8 | 125 | 2.235 | 291 |
| So 20.12. | 10.583 | 18.294,2 | 120 | 2.271 | 293 |
| Sa 19.12. | 12.631 | 20.274,4 | 90 | 2.242 | 294 |
| Fr 18.12. | 16.803 | 26.846,2 | 99 | 2.271 | 291 |
| Do 17.12. | 16.775 | 26.683,3 | 154 | 2.303 | 293 |
| Mi 16.12. | 16.948 | 27.260,8 | 77 | 2.275 | 289 |
| Di 15.12. | 16.749 | 26.886,3 | 91 | 2.324 | 289 |
| Mo 14.12. | 13.870 | 21.376,8 | 73 | 2.394 | 290 |
| So 13.12. | 9.536 | 16.138,2 | 49 | 2.427 | 288 |
| Sa 12.12. | 11.044 | 18.468,2 | 54 | 2.391 | 199 |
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
