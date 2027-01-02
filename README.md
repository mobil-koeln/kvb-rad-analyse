# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-2.%20Januar%202027%2C%2010%3A58%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 2. Januar 2027, 10:58 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.114-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.114"> <img src="https://img.shields.io/badge/Fahrten%20heute-979-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 979"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/4f568f933a923abc9fe44555b205b0e83da7678e/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.114 |
| … davon an einer Station | 642 |
| … davon frei im Stadtgebiet abgestellt | 1.472 |
| … davon außerhalb der Kölner Stadtgrenze | 42 |
| Fahrten heute | 979 |
| Bewegte Räder heute | 590 |
| Gefahrene Strecke heute (Luftlinie) | 1.473,1 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.505 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,6 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,9 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 218.278 |
| Abrufe des Live-Feeds | 6.158 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/4f568f933a923abc9fe44555b205b0e83da7678e/docs/images/top-raeder.svg" width="800"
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
| 1 | `221596` | 4 | 15,3 | 6,7 |
| 2 | `224974` | 5 | 10,6 | 3,3 |
| 3 | `222455` | 5 | 9,9 | 3,9 |
| 4 | `224222` | 2 | 9,8 | 8,9 |
| 5 | `224394` | 3 | 9,2 | 3,8 |
| 6 | `223422` | 2 | 8,1 | 6,3 |
| 7 | `220025` | 4 | 8,0 | 4,5 |
| 8 | `223028` | 7 | 7,3 | 2,0 |
| 9 | `223321` | 1 | 7,2 | 7,2 |
| 10 | `224591` | 3 | 7,2 | 3,5 |

</td>
<td valign="top">

<b>Diese Woche (KW 53)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223502` | 49 | 97,8 | 5,2 |
| 2 | `220056` | 50 | 88,1 | 4,4 |
| 3 | `221899` | 40 | 82,2 | 4,9 |
| 4 | `223001` | 55 | 82,1 | 3,9 |
| 5 | `221487` | 52 | 81,8 | 4,3 |
| 6 | `220023` | 48 | 77,5 | 5,4 |
| 7 | `222701` | 36 | 76,0 | 6,8 |
| 8 | `220359` | 46 | 73,9 | 4,4 |
| 9 | `225088` | 44 | 73,9 | 4,3 |
| 10 | `221633` | 42 | 72,9 | 5,0 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Januar 2027)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224713` | 15 | 30,0 | 4,5 |
| 2 | `224064` | 15 | 29,7 | 4,7 |
| 3 | `222736` | 11 | 26,7 | 4,0 |
| 4 | `221916` | 13 | 26,5 | 4,3 |
| 5 | `223829` | 10 | 26,3 | 6,7 |
| 6 | `224974` | 14 | 25,7 | 3,3 |
| 7 | `224209` | 13 | 25,3 | 3,8 |
| 8 | `224222` | 10 | 24,2 | 8,9 |
| 9 | `223464` | 14 | 23,7 | 3,5 |
| 10 | `224091` | 10 | 23,5 | 5,2 |

</td>
<td valign="top">

<b>Dieses Jahr (2027)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224713` | 15 | 30,0 | 4,5 |
| 2 | `224064` | 15 | 29,7 | 4,7 |
| 3 | `222736` | 11 | 26,7 | 4,0 |
| 4 | `221916` | 13 | 26,5 | 4,3 |
| 5 | `223829` | 10 | 26,3 | 6,7 |
| 6 | `224974` | 14 | 25,7 | 3,3 |
| 7 | `224209` | 13 | 25,3 | 3,8 |
| 8 | `224222` | 10 | 24,2 | 8,9 |
| 9 | `223464` | 14 | 23,7 | 3,5 |
| 10 | `224091` | 10 | 23,5 | 5,2 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/4f568f933a923abc9fe44555b205b0e83da7678e/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/4f568f933a923abc9fe44555b205b0e83da7678e/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/4f568f933a923abc9fe44555b205b0e83da7678e/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 127 | 51,4 |
| 2 | Deutz | Innenstadt | 115 | 21,7 |
| 3 | Niehl | Nippes | 98 | 8,2 |
| 4 | Mülheim | Mülheim | 96 | 13,4 |
| 5 | Zollstock | Rodenkirchen | 87 | 17,3 |
| 6 | Poll | Porz | 80 | 15,5 |
| 7 | Sülz | Lindenthal | 78 | 15,1 |
| 8 | Neustadt/Nord | Innenstadt | 78 | 22,5 |
| 9 | Nippes | Nippes | 72 | 24,0 |
| 10 | Lindenthal | Lindenthal | 65 | 8,5 |
| 11 | Ossendorf | Ehrenfeld | 62 | 9,1 |
| 12 | Kalk | Kalk | 60 | 20,6 |
| 13 | Neustadt/Süd | Innenstadt | 49 | 17,1 |
| 14 | Riehl | Nippes | 47 | 19,4 |
| 15 | Ehrenfeld | Ehrenfeld | 47 | 12,4 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 409 | 19,7 % | 24,9 |
| Lindenthal | 319 | 15,4 % | 7,7 |
| Nippes | 305 | 14,7 % | 9,7 |
| Mülheim | 269 | 13,0 % | 5,1 |
| Rodenkirchen | 221 | 10,7 % | 4,1 |
| Ehrenfeld | 216 | 10,4 % | 9,0 |
| Kalk | 173 | 8,3 % | 4,6 |
| Porz | 123 | 5,9 % | 1,6 |
| Chorweiler | 37 | 1,8 % | 0,5 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/4f568f933a923abc9fe44555b205b0e83da7678e/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **09–10 Uhr** (259 Fahrten). Ø Strecke heute: **1.505 m** Luftlinie, Ø Geschwindigkeit: **8,6 km/h**.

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
| 09–10 Uhr | 259 | 435,7 | 1.619 | 1.574 | 8,6 | 7,5 |
| 10–11 Uhr | 241 | 416,9 | 1.430 | 1.539 | 8,9 | 7,1 |
| 11–12 Uhr | 0 | 528,0 | – | 1.503 | – | 6,8 |
| 12–13 Uhr | 0 | 616,2 | – | 1.471 | – | 6,8 |
| 13–14 Uhr | 0 | 698,4 | – | 1.479 | – | 6,6 |
| 14–15 Uhr | 0 | 670,0 | – | 1.526 | – | 6,6 |
| 15–16 Uhr | 0 | 728,4 | – | 1.552 | – | 6,5 |
| 16–17 Uhr | 0 | 788,5 | – | 1.583 | – | 6,5 |
| 17–18 Uhr | 0 | 819,0 | – | 1.635 | – | 6,5 |
| 18–19 Uhr | 0 | 767,2 | – | 1.587 | – | 6,6 |
| 19–20 Uhr | 0 | 657,2 | – | 1.547 | – | 6,3 |
| 20–21 Uhr | 0 | 524,9 | – | 1.579 | – | 6,6 |
| 21–22 Uhr | 0 | 423,3 | – | 1.583 | – | 6,9 |
| 22–23 Uhr | 0 | 365,4 | – | 1.648 | – | 7,0 |
| 23–24 Uhr | 0 | 294,5 | – | 1.685 | – | 6,8 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/4f568f933a923abc9fe44555b205b0e83da7678e/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Altstadt/Nord ↔ Neustadt/Nord | 5912 | 1,1 |
| 2 | Altstadt/Süd ↔ Neustadt/Süd | 5069 | 1,1 |
| 3 | Lindenthal ↔ Sülz | 5006 | 1,2 |
| 4 | Lindenthal ↔ Neustadt/Süd | 4908 | 1,6 |
| 5 | Neustadt/Süd ↔ Sülz | 4711 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 4548 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 4027 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 3620 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 3329 | 1,7 |
| 10 | Ehrenfeld ↔ Lindenthal | 3046 | 2,1 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `222325` | Müngersdorf | 21,1 Tage |
| 2 | `225035` | (H) Humboldtstr | 21,1 Tage |
| 3 | `222490` | Worringen | 21,1 Tage |
| 4 | `222195` | Worringen | 21,1 Tage |
| 5 | `222574` | Birkenweg (H) | 21,1 Tage |
| 6 | `222550` | Riehl | 21,1 Tage |
| 7 | `221984` | (H) Humboldtstr | 21,1 Tage |
| 8 | `223054` | Stammheim | 21,1 Tage |
| 9 | `222891` | Bhf Stümpen - KVB | 21,1 Tage |
| 10 | `222762` | (H) Humboldtstr | 21,1 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/4f568f933a923abc9fe44555b205b0e83da7678e/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Sa 2.1. | 979 | 1.473,1 | 8 | 2.177 | 134 |
| Fr 1.1. | 4.650 | 7.610,2 | 53 | 2.200 | 292 |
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
