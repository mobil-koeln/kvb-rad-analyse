# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-1.%20Januar%202027%2C%2012%3A17%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 1. Januar 2027, 12:17 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.209-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.209"> <img src="https://img.shields.io/badge/Fahrten%20heute-2.505-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 2.505"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a6cc5faaa605efa651e980fde3d304353699b7a9/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.209 |
| … davon an einer Station | 669 |
| … davon frei im Stadtgebiet abgestellt | 1.540 |
| … davon außerhalb der Kölner Stadtgrenze | 45 |
| Fahrten heute | 2.505 |
| Bewegte Räder heute | 1.118 |
| Gefahrene Strecke heute (Luftlinie) | 4.565,7 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.823 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,5 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,9 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 215.154 |
| Abrufe des Live-Feeds | 5.882 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a6cc5faaa605efa651e980fde3d304353699b7a9/docs/images/top-raeder.svg" width="800"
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
| 1 | `223464` | 10 | 19,0 | 3,5 |
| 2 | `223082` | 11 | 18,9 | 3,9 |
| 3 | `224209` | 7 | 17,1 | 3,8 |
| 4 | `224091` | 6 | 16,8 | 5,2 |
| 5 | `223886` | 3 | 16,0 | 10,9 |
| 6 | `222749` | 8 | 15,8 | 3,7 |
| 7 | `222587` | 5 | 15,3 | 6,5 |
| 8 | `221916` | 6 | 15,3 | 4,3 |
| 9 | `223654` | 4 | 14,5 | 10,9 |
| 10 | `224044` | 7 | 14,5 | 5,1 |

</td>
<td valign="top">

<b>Diese Woche (KW 53)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223502` | 45 | 84,2 | 4,4 |
| 2 | `220056` | 46 | 81,4 | 4,4 |
| 3 | `220023` | 48 | 77,5 | 5,4 |
| 4 | `223001` | 51 | 77,5 | 3,9 |
| 5 | `221487` | 46 | 75,0 | 4,3 |
| 6 | `221899` | 36 | 74,4 | 4,9 |
| 7 | `222701` | 35 | 73,8 | 6,8 |
| 8 | `221918` | 39 | 70,9 | 4,2 |
| 9 | `220359` | 44 | 70,5 | 4,4 |
| 10 | `220593` | 33 | 70,4 | 7,9 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Januar 2027)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223464` | 10 | 19,0 | 3,5 |
| 2 | `223082` | 11 | 18,9 | 3,9 |
| 3 | `224209` | 7 | 17,1 | 3,8 |
| 4 | `224091` | 6 | 16,8 | 5,2 |
| 5 | `223886` | 3 | 16,0 | 10,9 |
| 6 | `222749` | 8 | 15,8 | 3,7 |
| 7 | `222587` | 5 | 15,3 | 6,5 |
| 8 | `221916` | 6 | 15,3 | 4,3 |
| 9 | `223654` | 4 | 14,5 | 10,9 |
| 10 | `224044` | 7 | 14,5 | 5,1 |

</td>
<td valign="top">

<b>Dieses Jahr (2027)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223464` | 10 | 19,0 | 3,5 |
| 2 | `223082` | 11 | 18,9 | 3,9 |
| 3 | `224209` | 7 | 17,1 | 3,8 |
| 4 | `224091` | 6 | 16,8 | 5,2 |
| 5 | `223886` | 3 | 16,0 | 10,9 |
| 6 | `222749` | 8 | 15,8 | 3,7 |
| 7 | `222587` | 5 | 15,3 | 6,5 |
| 8 | `221916` | 6 | 15,3 | 4,3 |
| 9 | `223654` | 4 | 14,5 | 10,9 |
| 10 | `224044` | 7 | 14,5 | 5,1 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a6cc5faaa605efa651e980fde3d304353699b7a9/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a6cc5faaa605efa651e980fde3d304353699b7a9/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a6cc5faaa605efa651e980fde3d304353699b7a9/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 9 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 115 | 46,6 |
| 2 | Lindenthal | Lindenthal | 103 | 13,5 |
| 3 | Mülheim | Mülheim | 100 | 14,0 |
| 4 | Niehl | Nippes | 98 | 8,2 |
| 5 | Deutz | Innenstadt | 97 | 18,3 |
| 6 | Nippes | Nippes | 97 | 32,3 |
| 7 | Zollstock | Rodenkirchen | 77 | 15,3 |
| 8 | Poll | Porz | 76 | 14,7 |
| 9 | Sülz | Lindenthal | 71 | 13,8 |
| 10 | Ossendorf | Ehrenfeld | 62 | 9,1 |
| 11 | Neuehrenfeld | Ehrenfeld | 62 | 24,5 |
| 12 | Humboldt/Gremberg | Kalk | 56 | 19,7 |
| 13 | Ehrenfeld | Ehrenfeld | 55 | 14,5 |
| 14 | Kalk | Kalk | 53 | 18,2 |
| 15 | Altstadt/Süd | Innenstadt | 52 | 22,5 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 367 | 17,0 % | 22,4 |
| Lindenthal | 367 | 17,0 % | 8,8 |
| Nippes | 333 | 15,4 % | 10,6 |
| Mülheim | 278 | 12,8 % | 5,3 |
| Ehrenfeld | 251 | 11,6 % | 10,4 |
| Rodenkirchen | 214 | 9,9 % | 3,9 |
| Kalk | 190 | 8,8 % | 5,0 |
| Porz | 127 | 5,9 % | 1,6 |
| Chorweiler | 37 | 1,7 % | 0,5 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a6cc5faaa605efa651e980fde3d304353699b7a9/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **03–04 Uhr** (470 Fahrten). Ø Strecke heute: **1.823 m** Luftlinie, Ø Geschwindigkeit: **8,5 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 20 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 185 | 230,8 | 1.395 | 1.781 | 7,3 | 7,2 |
| 01–02 Uhr | 230 | 157,1 | 1.791 | 1.922 | 7,4 | 7,4 |
| 02–03 Uhr | 406 | 107,9 | 1.947 | 2.085 | 8,9 | 6,9 |
| 03–04 Uhr | 470 | 76,4 | 2.045 | 2.033 | 8,7 | 7,2 |
| 04–05 Uhr | 389 | 61,4 | 1.953 | 1.848 | 8,8 | 7,2 |
| 05–06 Uhr | 193 | 75,3 | 1.766 | 1.646 | 8,8 | 6,9 |
| 06–07 Uhr | 139 | 144,2 | 1.931 | 1.491 | 8,0 | 6,7 |
| 07–08 Uhr | 84 | 346,9 | 1.726 | 1.576 | 8,8 | 8,0 |
| 08–09 Uhr | 78 | 428,4 | 1.870 | 1.619 | 9,1 | 7,3 |
| 09–10 Uhr | 51 | 454,9 | 1.332 | 1.575 | 8,5 | 7,5 |
| 10–11 Uhr | 112 | 432,1 | 1.502 | 1.540 | 8,6 | 7,2 |
| 11–12 Uhr | 150 | 546,5 | 1.540 | 1.501 | 8,9 | 6,7 |
| 12–13 Uhr | 18 | 634,8 | 945 | 1.471 | 9,7 | 6,9 |
| 13–14 Uhr | 0 | 721,0 | – | 1.480 | – | 6,5 |
| 14–15 Uhr | 0 | 696,8 | – | 1.528 | – | 6,6 |
| 15–16 Uhr | 0 | 756,9 | – | 1.553 | – | 6,5 |
| 16–17 Uhr | 0 | 816,9 | – | 1.586 | – | 6,5 |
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a6cc5faaa605efa651e980fde3d304353699b7a9/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Altstadt/Nord ↔ Neustadt/Nord | 5815 | 1,1 |
| 2 | Altstadt/Süd ↔ Neustadt/Süd | 5017 | 1,1 |
| 3 | Lindenthal ↔ Sülz | 4953 | 1,2 |
| 4 | Lindenthal ↔ Neustadt/Süd | 4860 | 1,6 |
| 5 | Neustadt/Süd ↔ Sülz | 4649 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 4479 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 3972 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 3582 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 3290 | 1,7 |
| 10 | Ehrenfeld ↔ Lindenthal | 3001 | 2,1 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `220059` | Birkenweg (H) | 20,2 Tage |
| 2 | `224994` | Bhf Stümpen - KVB | 20,2 Tage |
| 3 | `222983` | Teufelsbergstraße/Kallbergstraße | 20,2 Tage |
| 4 | `222891` | Bhf Stümpen - KVB | 20,2 Tage |
| 5 | `221245` | Teufelsbergstraße/Kallbergstraße | 20,2 Tage |
| 6 | `222819` | Bhf Stümpen - KVB | 20,2 Tage |
| 7 | `220224` | Birkenweg (H) | 20,2 Tage |
| 8 | `220190` | Birkenweg (H) | 20,2 Tage |
| 9 | `221059` | Anna-Lindh-Str. | 20,2 Tage |
| 10 | `224300` | (H) Auguste-Kowalski-Str. | 20,2 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a6cc5faaa605efa651e980fde3d304353699b7a9/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Fr 1.1. | 2.505 | 4.565,7 | 34 | 2.212 | 150 |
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
