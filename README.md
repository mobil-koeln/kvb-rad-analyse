# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-29.%20Dezember%202026%2C%2019%3A22%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 29. Dezember 2026, 19:22 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.106-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.106"> <img src="https://img.shields.io/badge/Fahrten%20heute-6.970-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 6.970"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ec262095e682a5a4282883f936ccb117e91b9c2f/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.106 |
| … davon an einer Station | 685 |
| … davon frei im Stadtgebiet abgestellt | 1.421 |
| … davon außerhalb der Kölner Stadtgrenze | 47 |
| Fahrten heute | 6.970 |
| Bewegte Räder heute | 1.444 |
| Gefahrene Strecke heute (Luftlinie) | 10.444,4 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.498 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,5 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,8 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 195.697 |
| Abrufe des Live-Feeds | 5.094 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ec262095e682a5a4282883f936ccb117e91b9c2f/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Di, 29. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223502` | 17 | 35,0 | 4,4 |
| 2 | `221855` | 8 | 29,3 | 9,8 |
| 3 | `223747` | 11 | 26,7 | 4,1 |
| 4 | `223001` | 16 | 26,1 | 3,5 |
| 5 | `224336` | 12 | 25,7 | 5,5 |
| 6 | `221378` | 14 | 25,2 | 4,6 |
| 7 | `224999` | 8 | 24,9 | 7,3 |
| 8 | `220810` | 14 | 24,4 | 5,3 |
| 9 | `221918` | 11 | 24,4 | 3,9 |
| 10 | `224061` | 10 | 23,6 | 4,9 |

</td>
<td valign="top">

<b>Diese Woche (KW 53)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220056` | 23 | 51,5 | 4,4 |
| 2 | `223001` | 31 | 47,7 | 3,7 |
| 3 | `224826` | 26 | 44,8 | 6,3 |
| 4 | `221855` | 13 | 44,4 | 9,8 |
| 5 | `223502` | 21 | 44,3 | 4,4 |
| 6 | `221899` | 17 | 42,1 | 4,9 |
| 7 | `224372` | 27 | 41,4 | 4,0 |
| 8 | `224065` | 16 | 41,3 | 6,8 |
| 9 | `224967` | 23 | 39,9 | 5,4 |
| 10 | `223747` | 20 | 39,2 | 4,1 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222225` | 170 | 284,6 | 6,4 |
| 2 | `221479` | 158 | 278,8 | 5,5 |
| 3 | `224120` | 164 | 273,9 | 5,3 |
| 4 | `221899` | 158 | 272,2 | 7,9 |
| 5 | `221993` | 157 | 270,1 | 5,7 |
| 6 | `220542` | 159 | 269,9 | 6,7 |
| 7 | `222126` | 153 | 269,5 | 5,8 |
| 8 | `225082` | 151 | 269,4 | 7,0 |
| 9 | `223351` | 166 | 266,6 | 6,9 |
| 10 | `220213` | 145 | 266,0 | 6,8 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222225` | 170 | 284,6 | 6,4 |
| 2 | `221479` | 158 | 278,8 | 5,5 |
| 3 | `224120` | 164 | 273,9 | 5,3 |
| 4 | `221899` | 158 | 272,2 | 7,9 |
| 5 | `221993` | 157 | 270,1 | 5,7 |
| 6 | `220542` | 159 | 269,9 | 6,7 |
| 7 | `222126` | 153 | 269,5 | 5,8 |
| 8 | `225082` | 151 | 269,4 | 7,0 |
| 9 | `223351` | 166 | 266,6 | 6,9 |
| 10 | `220213` | 145 | 266,0 | 6,8 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ec262095e682a5a4282883f936ccb117e91b9c2f/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ec262095e682a5a4282883f936ccb117e91b9c2f/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ec262095e682a5a4282883f936ccb117e91b9c2f/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 9 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Ehrenfeld | Ehrenfeld | 129 | 34,1 |
| 2 | Altstadt/Nord | Innenstadt | 120 | 48,6 |
| 3 | Mülheim | Mülheim | 117 | 16,3 |
| 4 | Deutz | Innenstadt | 104 | 19,6 |
| 5 | Neustadt/Süd | Innenstadt | 99 | 34,6 |
| 6 | Niehl | Nippes | 85 | 7,1 |
| 7 | Neustadt/Nord | Innenstadt | 76 | 22,0 |
| 8 | Ossendorf | Ehrenfeld | 66 | 9,7 |
| 9 | Poll | Porz | 64 | 12,4 |
| 10 | Altstadt/Süd | Innenstadt | 63 | 27,2 |
| 11 | Sülz | Lindenthal | 62 | 12,0 |
| 12 | Nippes | Nippes | 56 | 18,7 |
| 13 | Müngersdorf | Lindenthal | 54 | 10,7 |
| 14 | Kalk | Kalk | 47 | 16,2 |
| 15 | Lindenthal | Lindenthal | 43 | 5,6 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 462 | 22,4 % | 28,2 |
| Ehrenfeld | 297 | 14,4 % | 12,3 |
| Mülheim | 294 | 14,3 % | 5,6 |
| Lindenthal | 274 | 13,3 % | 6,6 |
| Nippes | 266 | 12,9 % | 8,4 |
| Kalk | 167 | 8,1 % | 4,4 |
| Rodenkirchen | 156 | 7,6 % | 2,9 |
| Porz | 109 | 5,3 % | 1,4 |
| Chorweiler | 34 | 1,7 % | 0,5 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ec262095e682a5a4282883f936ccb117e91b9c2f/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **18–19 Uhr** (786 Fahrten). Ø Strecke heute: **1.498 m** Luftlinie, Ø Geschwindigkeit: **7,5 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 17 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 205 | 236,8 | 1.735 | 1.788 | 6,7 | 7,2 |
| 01–02 Uhr | 133 | 160,8 | 1.944 | 1.895 | 6,2 | 7,5 |
| 02–03 Uhr | 102 | 108,1 | 2.351 | 2.052 | 9,3 | 6,6 |
| 03–04 Uhr | 68 | 77,7 | 2.372 | 1.969 | 9,0 | 7,3 |
| 04–05 Uhr | 53 | 62,9 | 1.893 | 1.849 | 6,2 | 7,1 |
| 05–06 Uhr | 83 | 76,4 | 1.603 | 1.658 | 8,1 | 6,8 |
| 06–07 Uhr | 98 | 154,8 | 1.630 | 1.493 | 6,3 | 6,7 |
| 07–08 Uhr | 179 | 381,5 | 1.491 | 1.584 | 7,5 | 8,1 |
| 08–09 Uhr | 263 | 464,9 | 1.517 | 1.627 | 8,5 | 7,2 |
| 09–10 Uhr | 280 | 485,6 | 1.402 | 1.595 | 6,6 | 7,6 |
| 10–11 Uhr | 342 | 442,2 | 1.455 | 1.556 | 7,9 | 7,2 |
| 11–12 Uhr | 415 | 560,6 | 1.465 | 1.516 | 7,1 | 6,7 |
| 12–13 Uhr | 551 | 646,9 | 1.390 | 1.483 | 7,8 | 6,9 |
| 13–14 Uhr | 549 | 750,3 | 1.399 | 1.495 | 7,3 | 6,6 |
| 14–15 Uhr | 610 | 716,3 | 1.408 | 1.551 | 7,1 | 6,7 |
| 15–16 Uhr | 639 | 792,1 | 1.529 | 1.569 | 7,4 | 6,5 |
| 16–17 Uhr | 764 | 853,2 | 1.447 | 1.603 | 7,3 | 6,5 |
| 17–18 Uhr | 740 | 894,4 | 1.519 | 1.662 | 7,7 | 6,4 |
| 18–19 Uhr | 786 | 825,6 | 1.477 | 1.603 | 7,9 | 6,7 |
| 19–20 Uhr | 110 | 708,4 | 1.008 | 1.560 | 8,6 | 6,3 |
| 20–21 Uhr | 0 | 576,2 | – | 1.589 | – | 6,5 |
| 21–22 Uhr | 0 | 467,3 | – | 1.601 | – | 6,8 |
| 22–23 Uhr | 0 | 397,0 | – | 1.663 | – | 7,1 |
| 23–24 Uhr | 0 | 313,2 | – | 1.700 | – | 6,7 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ec262095e682a5a4282883f936ccb117e91b9c2f/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Altstadt/Nord ↔ Neustadt/Nord | 5357 | 1,1 |
| 2 | Lindenthal ↔ Neustadt/Süd | 4591 | 1,6 |
| 3 | Altstadt/Süd ↔ Neustadt/Süd | 4591 | 1,1 |
| 4 | Lindenthal ↔ Sülz | 4561 | 1,2 |
| 5 | Neustadt/Süd ↔ Sülz | 4225 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 3915 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 3601 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 3282 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 3039 | 1,7 |
| 10 | Ehrenfeld ↔ Lindenthal | 2789 | 2,1 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `223908` | Gremberghoven | 17,5 Tage |
| 2 | `220095` | (H) Immendorf (R) | 17,5 Tage |
| 3 | `29852` | Bickendorf | 17,5 Tage |
| 4 | `220028` | Aldi Flittard | 17,5 Tage |
| 5 | `220059` | Birkenweg (H) | 17,5 Tage |
| 6 | `225035` | (H) Humboldtstr | 17,5 Tage |
| 7 | `220956` | Birkenweg (H) | 17,5 Tage |
| 8 | `223277` | Bhf Stümpen - KVB | 17,5 Tage |
| 9 | `223176` | Anna-Lindh-Str. | 17,5 Tage |
| 10 | `220996` | (H) Humboldtstr | 17,5 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ec262095e682a5a4282883f936ccb117e91b9c2f/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Di 29.12. | 6.970 | 10.444,4 | 182 | 2.195 | 235 |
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
| Fr 18.12. | 16.803 | 26.846,2 | 99 | 2.271 | 291 |
| Do 17.12. | 16.775 | 26.683,3 | 154 | 2.303 | 293 |
| Mi 16.12. | 16.948 | 27.260,8 | 77 | 2.275 | 289 |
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
