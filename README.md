# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-29.%20Dezember%202026%2C%2018%3A11%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 29. Dezember 2026, 18:11 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.111-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.111"> <img src="https://img.shields.io/badge/Fahrten%20heute-6.062-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 6.062"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/3c3f53d7ae707f46d990d0a9804e648f668cb2ed/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.111 |
| … davon an einer Station | 718 |
| … davon frei im Stadtgebiet abgestellt | 1.393 |
| … davon außerhalb der Kölner Stadtgrenze | 47 |
| Fahrten heute | 6.062 |
| Bewegte Räder heute | 1.398 |
| Gefahrene Strecke heute (Luftlinie) | 9.088,6 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.499 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,5 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,8 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 194.789 |
| Abrufe des Live-Feeds | 5.080 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/3c3f53d7ae707f46d990d0a9804e648f668cb2ed/docs/images/top-raeder.svg" width="800"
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
| 2 | `221855` | 7 | 29,2 | 9,8 |
| 3 | `223747` | 11 | 26,7 | 4,1 |
| 4 | `224336` | 11 | 23,3 | 5,5 |
| 5 | `223265` | 9 | 23,2 | 5,7 |
| 6 | `221378` | 13 | 22,8 | 4,6 |
| 7 | `223001` | 14 | 22,6 | 3,5 |
| 8 | `220814` | 12 | 22,5 | 4,6 |
| 9 | `224638` | 12 | 21,7 | 3,2 |
| 10 | `224999` | 6 | 21,5 | 7,3 |

</td>
<td valign="top">

<b>Diese Woche (KW 53)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220056` | 21 | 46,8 | 4,4 |
| 2 | `223502` | 21 | 44,3 | 4,4 |
| 3 | `221855` | 12 | 44,3 | 9,8 |
| 4 | `223001` | 29 | 44,2 | 3,7 |
| 5 | `224826` | 24 | 41,6 | 6,3 |
| 6 | `224065` | 16 | 41,3 | 6,8 |
| 7 | `221899` | 16 | 40,4 | 4,9 |
| 8 | `223747` | 20 | 39,2 | 4,1 |
| 9 | `224372` | 26 | 39,1 | 4,0 |
| 10 | `222701` | 16 | 37,9 | 4,4 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222225` | 168 | 283,9 | 6,4 |
| 2 | `221479` | 158 | 278,8 | 5,5 |
| 3 | `224120` | 164 | 273,9 | 5,3 |
| 4 | `221899` | 157 | 270,6 | 7,9 |
| 5 | `221993` | 157 | 270,1 | 5,7 |
| 6 | `220542` | 159 | 269,9 | 6,7 |
| 7 | `222126` | 153 | 269,5 | 5,8 |
| 8 | `225082` | 151 | 269,4 | 7,0 |
| 9 | `223351` | 165 | 266,1 | 6,9 |
| 10 | `222660` | 162 | 264,2 | 6,9 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222225` | 168 | 283,9 | 6,4 |
| 2 | `221479` | 158 | 278,8 | 5,5 |
| 3 | `224120` | 164 | 273,9 | 5,3 |
| 4 | `221899` | 157 | 270,6 | 7,9 |
| 5 | `221993` | 157 | 270,1 | 5,7 |
| 6 | `220542` | 159 | 269,9 | 6,7 |
| 7 | `222126` | 153 | 269,5 | 5,8 |
| 8 | `225082` | 151 | 269,4 | 7,0 |
| 9 | `223351` | 165 | 266,1 | 6,9 |
| 10 | `222660` | 162 | 264,2 | 6,9 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/3c3f53d7ae707f46d990d0a9804e648f668cb2ed/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/3c3f53d7ae707f46d990d0a9804e648f668cb2ed/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/3c3f53d7ae707f46d990d0a9804e648f668cb2ed/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 8 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 147 | 59,6 |
| 2 | Ehrenfeld | Ehrenfeld | 130 | 34,4 |
| 3 | Mülheim | Mülheim | 115 | 16,1 |
| 4 | Niehl | Nippes | 87 | 7,3 |
| 5 | Deutz | Innenstadt | 86 | 16,2 |
| 6 | Neustadt/Nord | Innenstadt | 76 | 22,0 |
| 7 | Sülz | Lindenthal | 68 | 13,2 |
| 8 | Poll | Porz | 67 | 13,0 |
| 9 | Neustadt/Süd | Innenstadt | 65 | 22,7 |
| 10 | Ossendorf | Ehrenfeld | 65 | 9,5 |
| 11 | Altstadt/Süd | Innenstadt | 63 | 27,2 |
| 12 | Müngersdorf | Lindenthal | 55 | 10,9 |
| 13 | Kalk | Kalk | 52 | 17,9 |
| 14 | Zollstock | Rodenkirchen | 51 | 10,1 |
| 15 | Nippes | Nippes | 51 | 17,0 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 437 | 21,2 % | 26,6 |
| Ehrenfeld | 302 | 14,6 % | 12,5 |
| Mülheim | 296 | 14,3 % | 5,6 |
| Lindenthal | 281 | 13,6 % | 6,8 |
| Nippes | 261 | 12,6 % | 8,3 |
| Kalk | 171 | 8,3 % | 4,5 |
| Rodenkirchen | 163 | 7,9 % | 3,0 |
| Porz | 112 | 5,4 % | 1,4 |
| Chorweiler | 41 | 2,0 % | 0,6 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/3c3f53d7ae707f46d990d0a9804e648f668cb2ed/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **16–17 Uhr** (762 Fahrten). Ø Strecke heute: **1.499 m** Luftlinie, Ø Geschwindigkeit: **7,5 km/h**.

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
| 15–16 Uhr | 638 | 792,1 | 1.531 | 1.569 | 7,6 | 6,5 |
| 16–17 Uhr | 762 | 853,2 | 1.447 | 1.603 | 7,5 | 6,5 |
| 17–18 Uhr | 700 | 894,4 | 1.460 | 1.662 | 8,0 | 6,4 |
| 18–19 Uhr | 31 | 825,6 | 695 | 1.603 | 11,9 | 6,7 |
| 19–20 Uhr | 0 | 708,4 | – | 1.560 | – | 6,3 |
| 20–21 Uhr | 0 | 576,2 | – | 1.589 | – | 6,5 |
| 21–22 Uhr | 0 | 467,3 | – | 1.601 | – | 6,8 |
| 22–23 Uhr | 0 | 397,0 | – | 1.663 | – | 7,1 |
| 23–24 Uhr | 0 | 313,2 | – | 1.700 | – | 6,7 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/3c3f53d7ae707f46d990d0a9804e648f668cb2ed/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Altstadt/Nord ↔ Neustadt/Nord | 5331 | 1,1 |
| 2 | Lindenthal ↔ Neustadt/Süd | 4574 | 1,6 |
| 3 | Altstadt/Süd ↔ Neustadt/Süd | 4560 | 1,1 |
| 4 | Lindenthal ↔ Sülz | 4550 | 1,2 |
| 5 | Neustadt/Süd ↔ Sülz | 4204 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 3899 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 3590 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 3272 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 3021 | 1,7 |
| 10 | Ehrenfeld ↔ Lindenthal | 2780 | 2,1 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `223995` | Fühlinger See/Stallagsbergweg | 17,4 Tage |
| 2 | `223980` | Anna-Lindh-Str. | 17,4 Tage |
| 3 | `220190` | Birkenweg (H) | 17,4 Tage |
| 4 | `220195` | außerhalb Kölns | 17,4 Tage |
| 5 | `220224` | Birkenweg (H) | 17,4 Tage |
| 6 | `224046` | Klinik Merheim | 17,4 Tage |
| 7 | `224142` | Mengenich, Heinrich-Mann-Straße | 17,4 Tage |
| 8 | `224144` | Lindweiler | 17,4 Tage |
| 9 | `221505` | (H) Merkenich Mitte (R) | 17,4 Tage |
| 10 | `224127` | Aldi Sürth | 17,4 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/3c3f53d7ae707f46d990d0a9804e648f668cb2ed/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Di 29.12. | 6.062 | 9.088,6 | 181 | 2.201 | 221 |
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
