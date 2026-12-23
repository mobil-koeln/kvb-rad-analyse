# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-23.%20Dezember%202026%2C%2019%3A14%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 23. Dezember 2026, 19:14 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.183-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.183"> <img src="https://img.shields.io/badge/Fahrten%20heute-7.723-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 7.723"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/1d27b06758283434c1275f965506b87e62db24c7/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.183 |
| … davon an einer Station | 821 |
| … davon frei im Stadtgebiet abgestellt | 1.362 |
| … davon außerhalb der Kölner Stadtgrenze | 43 |
| Fahrten heute | 7.723 |
| Bewegte Räder heute | 1.550 |
| Gefahrene Strecke heute (Luftlinie) | 11.630,1 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.506 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,1 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,7 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 161.018 |
| Abrufe des Live-Feeds | 3.343 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/1d27b06758283434c1275f965506b87e62db24c7/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Mi, 23. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224915` | 18 | 27,4 | 3,7 |
| 2 | `222811` | 14 | 25,8 | 4,7 |
| 3 | `221479` | 14 | 25,0 | 3,6 |
| 4 | `223853` | 17 | 23,7 | 3,0 |
| 5 | `223102` | 14 | 23,6 | 3,9 |
| 6 | `220215` | 14 | 23,4 | 5,9 |
| 7 | `222583` | 11 | 23,2 | 7,1 |
| 8 | `223351` | 8 | 22,9 | 6,9 |
| 9 | `220966` | 11 | 22,7 | 5,7 |
| 10 | `221281` | 14 | 22,5 | 4,1 |

</td>
<td valign="top">

<b>Diese Woche (KW 52)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220213` | 43 | 82,5 | 4,8 |
| 2 | `221479` | 35 | 78,8 | 5,5 |
| 3 | `223638` | 48 | 78,4 | 3,6 |
| 4 | `224084` | 35 | 76,8 | 4,8 |
| 5 | `224982` | 35 | 75,4 | 6,9 |
| 6 | `223621` | 41 | 74,2 | 5,1 |
| 7 | `224411` | 49 | 74,2 | 4,2 |
| 8 | `223663` | 42 | 72,8 | 4,2 |
| 9 | `223461` | 40 | 72,6 | 5,3 |
| 10 | `223008` | 45 | 71,3 | 4,5 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220213` | 135 | 244,8 | 6,8 |
| 2 | `222641` | 138 | 240,6 | 6,5 |
| 3 | `225082` | 138 | 236,8 | 7,0 |
| 4 | `221479` | 132 | 235,3 | 5,5 |
| 5 | `222800` | 118 | 230,1 | 6,2 |
| 6 | `223943` | 131 | 226,8 | 6,6 |
| 7 | `224532` | 129 | 224,2 | 6,0 |
| 8 | `223976` | 123 | 224,0 | 6,5 |
| 9 | `224249` | 136 | 223,8 | 5,7 |
| 10 | `222712` | 126 | 222,3 | 8,4 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220213` | 135 | 244,8 | 6,8 |
| 2 | `222641` | 138 | 240,6 | 6,5 |
| 3 | `225082` | 138 | 236,8 | 7,0 |
| 4 | `221479` | 132 | 235,3 | 5,5 |
| 5 | `222800` | 118 | 230,1 | 6,2 |
| 6 | `223943` | 131 | 226,8 | 6,6 |
| 7 | `224532` | 129 | 224,2 | 6,0 |
| 8 | `223976` | 123 | 224,0 | 6,5 |
| 9 | `224249` | 136 | 223,8 | 5,7 |
| 10 | `222712` | 126 | 222,3 | 8,4 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/1d27b06758283434c1275f965506b87e62db24c7/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/1d27b06758283434c1275f965506b87e62db24c7/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/1d27b06758283434c1275f965506b87e62db24c7/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 221 | 89,5 |
| 2 | Müngersdorf | Lindenthal | 123 | 24,3 |
| 3 | Mülheim | Mülheim | 121 | 16,9 |
| 4 | Deutz | Innenstadt | 95 | 17,9 |
| 5 | Ehrenfeld | Ehrenfeld | 92 | 24,3 |
| 6 | Niehl | Nippes | 92 | 7,7 |
| 7 | Neustadt/Süd | Innenstadt | 78 | 27,2 |
| 8 | Poll | Porz | 74 | 14,3 |
| 9 | Ossendorf | Ehrenfeld | 74 | 10,9 |
| 10 | Kalk | Kalk | 70 | 24,1 |
| 11 | Neustadt/Nord | Innenstadt | 64 | 18,5 |
| 12 | Bickendorf | Ehrenfeld | 55 | 23,8 |
| 13 | Sülz | Lindenthal | 54 | 10,5 |
| 14 | Altstadt/Süd | Innenstadt | 53 | 22,9 |
| 15 | Nippes | Nippes | 52 | 17,3 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 511 | 23,9 % | 31,1 |
| Ehrenfeld | 304 | 14,2 % | 12,6 |
| Lindenthal | 281 | 13,1 % | 6,8 |
| Mülheim | 270 | 12,6 % | 5,1 |
| Nippes | 245 | 11,5 % | 7,8 |
| Kalk | 214 | 10,0 % | 5,7 |
| Rodenkirchen | 152 | 7,1 % | 2,8 |
| Porz | 118 | 5,5 % | 1,5 |
| Chorweiler | 44 | 2,1 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/1d27b06758283434c1275f965506b87e62db24c7/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **12–13 Uhr** (715 Fahrten). Ø Strecke heute: **1.506 m** Luftlinie, Ø Geschwindigkeit: **7,1 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 11 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 267 | 276,2 | 1.678 | 1.826 | 7,9 | 7,3 |
| 01–02 Uhr | 195 | 182,7 | 2.177 | 1.917 | 6,7 | 8,0 |
| 02–03 Uhr | 128 | 117,1 | 2.359 | 2.003 | 10,0 | 6,9 |
| 03–04 Uhr | 90 | 89,3 | 2.089 | 1.972 | 7,5 | 7,8 |
| 04–05 Uhr | 57 | 73,2 | 1.938 | 1.867 | 8,9 | 7,2 |
| 05–06 Uhr | 54 | 93,4 | 1.743 | 1.650 | 9,0 | 6,5 |
| 06–07 Uhr | 137 | 207,6 | 1.659 | 1.475 | 6,0 | 6,9 |
| 07–08 Uhr | 275 | 527,0 | 1.671 | 1.591 | 9,0 | 8,1 |
| 08–09 Uhr | 398 | 635,3 | 1.548 | 1.647 | 6,8 | 7,3 |
| 09–10 Uhr | 452 | 635,3 | 1.542 | 1.616 | 7,8 | 7,6 |
| 10–11 Uhr | 533 | 541,1 | 1.491 | 1.564 | 7,3 | 7,2 |
| 11–12 Uhr | 665 | 669,9 | 1.407 | 1.535 | 6,8 | 6,8 |
| 12–13 Uhr | 715 | 778,5 | 1.361 | 1.500 | 6,4 | 7,0 |
| 13–14 Uhr | 689 | 926,5 | 1.360 | 1.510 | 6,5 | 6,6 |
| 14–15 Uhr | 554 | 883,5 | 1.374 | 1.561 | 6,2 | 6,8 |
| 15–16 Uhr | 549 | 1.000,6 | 1.297 | 1.578 | 7,2 | 6,5 |
| 16–17 Uhr | 692 | 1.073,6 | 1.593 | 1.620 | 7,1 | 6,4 |
| 17–18 Uhr | 679 | 1.150,7 | 1.544 | 1.691 | 6,8 | 6,3 |
| 18–19 Uhr | 574 | 1.066,1 | 1.366 | 1.628 | 8,3 | 6,6 |
| 19–20 Uhr | 20 | 911,0 | 763 | 1.576 | 11,0 | 6,3 |
| 20–21 Uhr | 0 | 728,9 | – | 1.596 | – | 6,6 |
| 21–22 Uhr | 0 | 585,2 | – | 1.616 | – | 6,7 |
| 22–23 Uhr | 0 | 498,4 | – | 1.689 | – | 6,9 |
| 23–24 Uhr | 0 | 379,3 | – | 1.693 | – | 6,6 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/1d27b06758283434c1275f965506b87e62db24c7/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Altstadt/Nord ↔ Neustadt/Nord | 4334 | 1,1 |
| 2 | Lindenthal ↔ Neustadt/Süd | 4106 | 1,5 |
| 3 | Lindenthal ↔ Sülz | 3977 | 1,2 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 3890 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 3555 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 3094 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 2942 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 2712 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 2563 | 1,7 |
| 10 | Ehrenfeld ↔ Lindenthal | 2419 | 2,1 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `220625` | Bensberger Marktweg / Penningsfelder Weg | 11,5 Tage |
| 2 | `224046` | Klinik Merheim | 11,5 Tage |
| 3 | `224144` | Lindweiler | 11,5 Tage |
| 4 | `224142` | Mengenich, Heinrich-Mann-Straße | 11,5 Tage |
| 5 | `224127` | Aldi Sürth | 11,5 Tage |
| 6 | `220705` | Bhf Stümpen - KVB | 11,5 Tage |
| 7 | `220690` | Birkenweg (H) | 11,5 Tage |
| 8 | `220687` | Waldbadviertel 3 (R) | 11,5 Tage |
| 9 | `224007` | (H) Flehbachstraße (R) | 11,5 Tage |
| 10 | `223995` | Fühlinger See/Stallagsbergweg | 11,5 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/1d27b06758283434c1275f965506b87e62db24c7/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Mi 23.12. | 7.723 | 11.630,1 | 138 | 2.235 | 234 |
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
