# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-1.%20Januar%202027%2C%2022%3A12%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 1. Januar 2027, 22:12 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.184-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.184"> <img src="https://img.shields.io/badge/Fahrten%20heute-4.429-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 4.429"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/bdc1788633557d265c94d723c76898b5168c5e82/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.184 |
| … davon an einer Station | 625 |
| … davon frei im Stadtgebiet abgestellt | 1.559 |
| … davon außerhalb der Kölner Stadtgrenze | 42 |
| Fahrten heute | 4.429 |
| Bewegte Räder heute | 1.328 |
| Gefahrene Strecke heute (Luftlinie) | 7.286,8 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.645 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,8 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,9 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 217.078 |
| Abrufe des Live-Feeds | 6.003 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/bdc1788633557d265c94d723c76898b5168c5e82/docs/images/top-raeder.svg" width="800"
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
| 1 | `221916` | 12 | 24,8 | 4,3 |
| 2 | `222736` | 10 | 24,1 | 4,0 |
| 3 | `224091` | 10 | 23,5 | 5,2 |
| 4 | `223464` | 13 | 22,8 | 3,5 |
| 5 | `224209` | 11 | 22,5 | 3,8 |
| 6 | `223966` | 10 | 21,9 | 5,8 |
| 7 | `223829` | 9 | 21,6 | 6,7 |
| 8 | `222722` | 9 | 21,2 | 4,7 |
| 9 | `224064` | 12 | 21,0 | 2,9 |
| 10 | `223082` | 12 | 20,5 | 3,9 |

</td>
<td valign="top">

<b>Diese Woche (KW 53)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223502` | 48 | 96,5 | 5,2 |
| 2 | `220056` | 50 | 88,1 | 4,4 |
| 3 | `223001` | 54 | 81,7 | 3,9 |
| 4 | `221899` | 39 | 80,5 | 4,9 |
| 5 | `221487` | 50 | 78,6 | 4,3 |
| 6 | `220023` | 48 | 77,5 | 5,4 |
| 7 | `222701` | 35 | 73,8 | 6,8 |
| 8 | `221633` | 42 | 72,9 | 5,0 |
| 9 | `223357` | 42 | 72,3 | 7,8 |
| 10 | `222258` | 36 | 70,9 | 5,8 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Januar 2027)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221916` | 12 | 24,8 | 4,3 |
| 2 | `222736` | 10 | 24,1 | 4,0 |
| 3 | `224091` | 10 | 23,5 | 5,2 |
| 4 | `223464` | 13 | 22,8 | 3,5 |
| 5 | `224209` | 11 | 22,5 | 3,8 |
| 6 | `223966` | 10 | 21,9 | 5,8 |
| 7 | `223829` | 9 | 21,6 | 6,7 |
| 8 | `222722` | 9 | 21,2 | 4,7 |
| 9 | `224064` | 12 | 21,0 | 2,9 |
| 10 | `223082` | 12 | 20,5 | 3,9 |

</td>
<td valign="top">

<b>Dieses Jahr (2027)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221916` | 12 | 24,8 | 4,3 |
| 2 | `222736` | 10 | 24,1 | 4,0 |
| 3 | `224091` | 10 | 23,5 | 5,2 |
| 4 | `223464` | 13 | 22,8 | 3,5 |
| 5 | `224209` | 11 | 22,5 | 3,8 |
| 6 | `223966` | 10 | 21,9 | 5,8 |
| 7 | `223829` | 9 | 21,6 | 6,7 |
| 8 | `222722` | 9 | 21,2 | 4,7 |
| 9 | `224064` | 12 | 21,0 | 2,9 |
| 10 | `223082` | 12 | 20,5 | 3,9 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/bdc1788633557d265c94d723c76898b5168c5e82/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/bdc1788633557d265c94d723c76898b5168c5e82/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/bdc1788633557d265c94d723c76898b5168c5e82/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Deutz | Innenstadt | 108 | 20,4 |
| 2 | Altstadt/Nord | Innenstadt | 100 | 40,5 |
| 3 | Mülheim | Mülheim | 98 | 13,7 |
| 4 | Niehl | Nippes | 90 | 7,5 |
| 5 | Nippes | Nippes | 88 | 29,3 |
| 6 | Zollstock | Rodenkirchen | 86 | 17,1 |
| 7 | Lindenthal | Lindenthal | 84 | 11,0 |
| 8 | Poll | Porz | 78 | 15,1 |
| 9 | Sülz | Lindenthal | 75 | 14,5 |
| 10 | Neustadt/Nord | Innenstadt | 74 | 21,4 |
| 11 | Ehrenfeld | Ehrenfeld | 71 | 18,8 |
| 12 | Ossendorf | Ehrenfeld | 64 | 9,4 |
| 13 | Neuehrenfeld | Ehrenfeld | 62 | 24,5 |
| 14 | Kalk | Kalk | 58 | 19,9 |
| 15 | Neustadt/Süd | Innenstadt | 54 | 18,9 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 385 | 18,0 % | 23,5 |
| Lindenthal | 336 | 15,7 % | 8,1 |
| Nippes | 328 | 15,3 % | 10,4 |
| Mülheim | 275 | 12,8 % | 5,2 |
| Ehrenfeld | 260 | 12,1 % | 10,8 |
| Rodenkirchen | 220 | 10,3 % | 4,0 |
| Kalk | 180 | 8,4 % | 4,8 |
| Porz | 121 | 5,6 % | 1,5 |
| Chorweiler | 37 | 1,7 % | 0,5 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/bdc1788633557d265c94d723c76898b5168c5e82/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **03–04 Uhr** (472 Fahrten). Ø Strecke heute: **1.645 m** Luftlinie, Ø Geschwindigkeit: **7,8 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 20 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 185 | 230,8 | 1.395 | 1.781 | 7,3 | 7,2 |
| 01–02 Uhr | 230 | 157,1 | 1.791 | 1.922 | 7,4 | 7,4 |
| 02–03 Uhr | 408 | 107,9 | 1.943 | 2.085 | 6,8 | 6,9 |
| 03–04 Uhr | 472 | 76,4 | 2.052 | 2.033 | 7,1 | 7,2 |
| 04–05 Uhr | 389 | 61,4 | 1.953 | 1.848 | 8,8 | 7,2 |
| 05–06 Uhr | 193 | 75,3 | 1.766 | 1.646 | 8,8 | 6,9 |
| 06–07 Uhr | 139 | 144,2 | 1.931 | 1.491 | 8,0 | 6,7 |
| 07–08 Uhr | 84 | 346,9 | 1.726 | 1.576 | 8,8 | 8,0 |
| 08–09 Uhr | 78 | 428,4 | 1.870 | 1.619 | 9,1 | 7,3 |
| 09–10 Uhr | 51 | 454,9 | 1.332 | 1.575 | 8,5 | 7,5 |
| 10–11 Uhr | 113 | 432,1 | 1.499 | 1.540 | 7,4 | 7,2 |
| 11–12 Uhr | 159 | 546,5 | 1.654 | 1.501 | 7,8 | 6,7 |
| 12–13 Uhr | 244 | 634,8 | 1.512 | 1.471 | 7,0 | 6,9 |
| 13–14 Uhr | 248 | 721,0 | 1.406 | 1.480 | 8,0 | 6,5 |
| 14–15 Uhr | 136 | 696,8 | 1.310 | 1.528 | 9,2 | 6,6 |
| 15–16 Uhr | 160 | 756,9 | 1.478 | 1.553 | 9,0 | 6,5 |
| 16–17 Uhr | 221 | 816,9 | 1.359 | 1.586 | 8,7 | 6,5 |
| 17–18 Uhr | 214 | 849,2 | 1.530 | 1.636 | 7,6 | 6,5 |
| 18–19 Uhr | 240 | 793,6 | 1.323 | 1.591 | 7,5 | 6,6 |
| 19–20 Uhr | 216 | 679,2 | 1.439 | 1.549 | 8,5 | 6,3 |
| 20–21 Uhr | 133 | 544,5 | 1.299 | 1.582 | 8,3 | 6,6 |
| 21–22 Uhr | 110 | 438,8 | 1.183 | 1.588 | 8,6 | 6,9 |
| 22–23 Uhr | 6 | 377,6 | 678 | 1.652 | 9,1 | 7,0 |
| 23–24 Uhr | 0 | 304,3 | – | 1.688 | – | 6,8 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/bdc1788633557d265c94d723c76898b5168c5e82/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Altstadt/Nord ↔ Neustadt/Nord | 5873 | 1,1 |
| 2 | Altstadt/Süd ↔ Neustadt/Süd | 5046 | 1,1 |
| 3 | Lindenthal ↔ Sülz | 4986 | 1,2 |
| 4 | Lindenthal ↔ Neustadt/Süd | 4890 | 1,6 |
| 5 | Neustadt/Süd ↔ Sülz | 4687 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 4523 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 4004 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 3601 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 3311 | 1,7 |
| 10 | Ehrenfeld ↔ Lindenthal | 3029 | 2,1 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `29852` | Bickendorf | 20,6 Tage |
| 2 | `225035` | (H) Humboldtstr | 20,6 Tage |
| 3 | `220190` | Birkenweg (H) | 20,6 Tage |
| 4 | `223781` | Teufelsbergstraße/Kallbergstraße | 20,6 Tage |
| 5 | `224301` | Linnicher Straße  | 20,6 Tage |
| 6 | `224300` | (H) Auguste-Kowalski-Str. | 20,6 Tage |
| 7 | `224261` | Worringen | 20,6 Tage |
| 8 | `223796` | Anna-Lindh-Str. | 20,6 Tage |
| 9 | `222574` | Birkenweg (H) | 20,6 Tage |
| 10 | `220775` | Aldi Flittard | 20,6 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/bdc1788633557d265c94d723c76898b5168c5e82/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Fr 1.1. | 4.429 | 7.286,8 | 50 | 2.202 | 271 |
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
