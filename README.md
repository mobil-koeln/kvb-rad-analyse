# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-28.%20Dezember%202026%2C%2023%3A05%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 28. Dezember 2026, 23:05 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.198-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.198"> <img src="https://img.shields.io/badge/Fahrten%20heute-7.549-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 7.549"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a8b2732ad5aca2b8547132971ffb8a24c0f7666e/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.198 |
| … davon an einer Station | 678 |
| … davon frei im Stadtgebiet abgestellt | 1.520 |
| … davon außerhalb der Kölner Stadtgrenze | 46 |
| Fahrten heute | 7.549 |
| Bewegte Räder heute | 1.451 |
| Gefahrene Strecke heute (Luftlinie) | 11.324,4 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.500 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,5 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,9 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 188.487 |
| Abrufe des Live-Feeds | 4.849 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a8b2732ad5aca2b8547132971ffb8a24c0f7666e/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Mo, 28. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224826` | 14 | 31,3 | 6,3 |
| 2 | `224065` | 12 | 30,4 | 6,8 |
| 3 | `222701` | 11 | 30,2 | 4,4 |
| 4 | `222145` | 15 | 26,3 | 4,5 |
| 5 | `223152` | 14 | 25,4 | 2,8 |
| 6 | `224267` | 14 | 25,1 | 5,6 |
| 7 | `221576` | 12 | 25,0 | 3,7 |
| 8 | `220232` | 10 | 24,7 | 6,1 |
| 9 | `224885` | 16 | 24,7 | 3,9 |
| 10 | `223357` | 8 | 24,7 | 7,8 |

</td>
<td valign="top">

<b>Diese Woche (KW 53)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224826` | 14 | 31,3 | 6,3 |
| 2 | `224065` | 12 | 30,4 | 6,8 |
| 3 | `222701` | 11 | 30,2 | 4,4 |
| 4 | `222145` | 15 | 26,3 | 4,5 |
| 5 | `223152` | 14 | 25,4 | 2,8 |
| 6 | `224267` | 14 | 25,1 | 5,6 |
| 7 | `221576` | 12 | 25,0 | 3,7 |
| 8 | `220232` | 10 | 24,7 | 6,1 |
| 9 | `224885` | 16 | 24,7 | 3,9 |
| 10 | `223357` | 8 | 24,7 | 7,8 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221479` | 156 | 275,1 | 5,5 |
| 2 | `222225` | 158 | 266,9 | 6,4 |
| 3 | `223351` | 163 | 265,0 | 6,9 |
| 4 | `222126` | 152 | 263,7 | 5,3 |
| 5 | `225082` | 146 | 261,0 | 7,0 |
| 6 | `221993` | 151 | 260,8 | 5,7 |
| 7 | `224087` | 161 | 259,9 | 6,9 |
| 8 | `222641` | 155 | 259,1 | 6,5 |
| 9 | `220213` | 142 | 257,5 | 6,8 |
| 10 | `222660` | 158 | 257,1 | 6,9 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221479` | 156 | 275,1 | 5,5 |
| 2 | `222225` | 158 | 266,9 | 6,4 |
| 3 | `223351` | 163 | 265,0 | 6,9 |
| 4 | `222126` | 152 | 263,7 | 5,3 |
| 5 | `225082` | 146 | 261,0 | 7,0 |
| 6 | `221993` | 151 | 260,8 | 5,7 |
| 7 | `224087` | 161 | 259,9 | 6,9 |
| 8 | `222641` | 155 | 259,1 | 6,5 |
| 9 | `220213` | 142 | 257,5 | 6,8 |
| 10 | `222660` | 158 | 257,1 | 6,9 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a8b2732ad5aca2b8547132971ffb8a24c0f7666e/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a8b2732ad5aca2b8547132971ffb8a24c0f7666e/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a8b2732ad5aca2b8547132971ffb8a24c0f7666e/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 9 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Mülheim | Mülheim | 126 | 17,6 |
| 2 | Altstadt/Nord | Innenstadt | 112 | 45,4 |
| 3 | Niehl | Nippes | 94 | 7,9 |
| 4 | Ehrenfeld | Ehrenfeld | 88 | 23,3 |
| 5 | Ossendorf | Ehrenfeld | 86 | 12,6 |
| 6 | Neustadt/Süd | Innenstadt | 81 | 28,3 |
| 7 | Altstadt/Süd | Innenstadt | 79 | 34,1 |
| 8 | Neuehrenfeld | Ehrenfeld | 73 | 28,8 |
| 9 | Deutz | Innenstadt | 72 | 13,6 |
| 10 | Poll | Porz | 69 | 13,3 |
| 11 | Neustadt/Nord | Innenstadt | 69 | 19,9 |
| 12 | Kalk | Kalk | 60 | 20,6 |
| 13 | Müngersdorf | Lindenthal | 59 | 11,6 |
| 14 | Lindenthal | Lindenthal | 58 | 7,6 |
| 15 | Sülz | Lindenthal | 54 | 10,5 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 413 | 19,2 % | 25,2 |
| Mülheim | 331 | 15,4 % | 6,3 |
| Ehrenfeld | 321 | 14,9 % | 13,3 |
| Lindenthal | 313 | 14,5 % | 7,5 |
| Nippes | 260 | 12,1 % | 8,2 |
| Kalk | 189 | 8,8 % | 5,0 |
| Rodenkirchen | 171 | 7,9 % | 3,1 |
| Porz | 112 | 5,2 % | 1,4 |
| Chorweiler | 42 | 2,0 % | 0,6 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a8b2732ad5aca2b8547132971ffb8a24c0f7666e/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **17–18 Uhr** (738 Fahrten). Ø Strecke heute: **1.500 m** Luftlinie, Ø Geschwindigkeit: **7,5 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 16 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 171 | 241,2 | 1.689 | 1.793 | 5,2 | 7,3 |
| 01–02 Uhr | 103 | 164,7 | 2.021 | 1.890 | 9,7 | 7,5 |
| 02–03 Uhr | 78 | 110,1 | 2.593 | 2.027 | 9,3 | 6,5 |
| 03–04 Uhr | 36 | 80,5 | 2.457 | 1.954 | 8,8 | 7,2 |
| 04–05 Uhr | 41 | 64,3 | 1.919 | 1.846 | 10,6 | 7,0 |
| 05–06 Uhr | 53 | 78,0 | 1.408 | 1.670 | 6,3 | 6,9 |
| 06–07 Uhr | 93 | 158,9 | 1.648 | 1.487 | 10,4 | 6,6 |
| 07–08 Uhr | 174 | 394,4 | 1.480 | 1.587 | 8,7 | 8,0 |
| 08–09 Uhr | 178 | 482,9 | 1.432 | 1.632 | 9,4 | 7,2 |
| 09–10 Uhr | 272 | 498,9 | 1.423 | 1.601 | 7,7 | 7,6 |
| 10–11 Uhr | 295 | 451,4 | 1.469 | 1.559 | 6,2 | 7,3 |
| 11–12 Uhr | 409 | 570,0 | 1.414 | 1.520 | 6,6 | 6,8 |
| 12–13 Uhr | 411 | 661,6 | 1.342 | 1.488 | 6,8 | 6,9 |
| 13–14 Uhr | 412 | 771,4 | 1.467 | 1.496 | 7,4 | 6,6 |
| 14–15 Uhr | 547 | 726,9 | 1.485 | 1.554 | 7,5 | 6,7 |
| 15–16 Uhr | 602 | 804,0 | 1.455 | 1.574 | 7,5 | 6,5 |
| 16–17 Uhr | 666 | 864,9 | 1.410 | 1.612 | 7,0 | 6,5 |
| 17–18 Uhr | 738 | 904,2 | 1.522 | 1.669 | 7,5 | 6,3 |
| 18–19 Uhr | 645 | 836,9 | 1.462 | 1.610 | 6,9 | 6,7 |
| 19–20 Uhr | 567 | 716,8 | 1.525 | 1.562 | 7,9 | 6,4 |
| 20–21 Uhr | 437 | 584,8 | 1.468 | 1.595 | 8,2 | 6,6 |
| 21–22 Uhr | 362 | 473,7 | 1.510 | 1.606 | 8,6 | 6,7 |
| 22–23 Uhr | 258 | 404,3 | 1.612 | 1.662 | 9,0 | 7,0 |
| 23–24 Uhr | 1 | 319,9 | 1.098 | 1.700 | 39,5 | 6,7 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a8b2732ad5aca2b8547132971ffb8a24c0f7666e/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Altstadt/Nord ↔ Neustadt/Nord | 5148 | 1,1 |
| 2 | Lindenthal ↔ Neustadt/Süd | 4473 | 1,6 |
| 3 | Lindenthal ↔ Sülz | 4428 | 1,2 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 4415 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 4095 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 3776 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 3465 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 3171 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 2927 | 1,7 |
| 10 | Ehrenfeld ↔ Lindenthal | 2705 | 2,2 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `223796` | Anna-Lindh-Str. | 16,6 Tage |
| 2 | `224597` | außerhalb Kölns | 16,6 Tage |
| 3 | `224598` | Birkenweg (H) | 16,6 Tage |
| 4 | `220059` | Birkenweg (H) | 16,6 Tage |
| 5 | `221059` | Anna-Lindh-Str. | 16,6 Tage |
| 6 | `221245` | Teufelsbergstraße/Kallbergstraße | 16,6 Tage |
| 7 | `224142` | Mengenich, Heinrich-Mann-Straße | 16,6 Tage |
| 8 | `224144` | Lindweiler | 16,6 Tage |
| 9 | `221277` | Goffineweg   | 16,6 Tage |
| 10 | `220956` | Birkenweg (H) | 16,6 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a8b2732ad5aca2b8547132971ffb8a24c0f7666e/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Mo 28.12. | 7.549 | 11.324,4 | 183 | 2.180 | 281 |
| So 27.12. | 5.718 | 9.234,6 | 62 | 2.153 | 292 |
| Sa 26.12. | 4.436 | 7.226,3 | 32 | 2.201 | 292 |
| Fr 25.12. | 3.345 | 5.166,7 | 22 | 2.251 | 292 |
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
