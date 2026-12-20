# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-20.%20Dezember%202026%2C%2014%3A13%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 20. Dezember 2026, 14:13 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.208-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.208"> <img src="https://img.shields.io/badge/Fahrten%20heute-4.526-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 4.526"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/488b60c3e8d0ff7f10008d380f2a7c840166ddcc/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.208 |
| … davon an einer Station | 767 |
| … davon frei im Stadtgebiet abgestellt | 1.441 |
| … davon außerhalb der Kölner Stadtgrenze | 48 |
| Fahrten heute | 4.526 |
| Bewegte Räder heute | 1.353 |
| Gefahrene Strecke heute (Luftlinie) | 7.982,3 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.764 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,4 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,8 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 118.879 |
| Abrufe des Live-Feeds | 2.407 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/488b60c3e8d0ff7f10008d380f2a7c840166ddcc/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (So, 20. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220485` | 12 | 25,3 | 3,7 |
| 2 | `223550` | 6 | 22,8 | 8,9 |
| 3 | `222800` | 7 | 19,9 | 5,1 |
| 4 | `220436` | 12 | 19,4 | 3,7 |
| 5 | `224966` | 10 | 19,2 | 3,9 |
| 6 | `224899` | 7 | 19,0 | 4,2 |
| 7 | `224438` | 8 | 18,5 | 4,2 |
| 8 | `222705` | 3 | 18,5 | 8,5 |
| 9 | `222829` | 8 | 18,4 | 4,4 |
| 10 | `221741` | 6 | 18,4 | 5,7 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222800` | 90 | 172,5 | 5,2 |
| 2 | `221993` | 92 | 159,1 | 5,7 |
| 3 | `222225` | 88 | 154,9 | 6,4 |
| 4 | `224962` | 89 | 152,2 | 4,8 |
| 5 | `224120` | 87 | 151,3 | 5,3 |
| 6 | `221946` | 91 | 150,7 | 5,1 |
| 7 | `220485` | 82 | 149,7 | 4,6 |
| 8 | `221705` | 85 | 148,6 | 6,8 |
| 9 | `221777` | 79 | 146,8 | 7,1 |
| 10 | `222178` | 83 | 146,4 | 5,2 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222800` | 98 | 188,7 | 6,2 |
| 2 | `224120` | 105 | 182,2 | 5,3 |
| 3 | `221705` | 102 | 180,3 | 6,8 |
| 4 | `222641` | 100 | 180,2 | 6,5 |
| 5 | `224249` | 107 | 177,6 | 5,0 |
| 6 | `224678` | 113 | 177,2 | 4,8 |
| 7 | `222126` | 98 | 175,9 | 5,0 |
| 8 | `224962` | 99 | 175,0 | 10,8 |
| 9 | `223943` | 96 | 173,3 | 6,6 |
| 10 | `224302` | 85 | 173,3 | 6,0 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222800` | 98 | 188,7 | 6,2 |
| 2 | `224120` | 105 | 182,2 | 5,3 |
| 3 | `221705` | 102 | 180,3 | 6,8 |
| 4 | `222641` | 100 | 180,2 | 6,5 |
| 5 | `224249` | 107 | 177,6 | 5,0 |
| 6 | `224678` | 113 | 177,2 | 4,8 |
| 7 | `222126` | 98 | 175,9 | 5,0 |
| 8 | `224962` | 99 | 175,0 | 10,8 |
| 9 | `223943` | 96 | 173,3 | 6,6 |
| 10 | `224302` | 85 | 173,3 | 6,0 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/488b60c3e8d0ff7f10008d380f2a7c840166ddcc/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/488b60c3e8d0ff7f10008d380f2a7c840166ddcc/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/488b60c3e8d0ff7f10008d380f2a7c840166ddcc/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 159 | 64,4 |
| 2 | Mülheim | Mülheim | 115 | 16,1 |
| 3 | Sülz | Lindenthal | 104 | 20,2 |
| 4 | Deutz | Innenstadt | 102 | 19,2 |
| 5 | Ehrenfeld | Ehrenfeld | 92 | 24,3 |
| 6 | Niehl | Nippes | 90 | 7,5 |
| 7 | Neustadt/Nord | Innenstadt | 82 | 23,7 |
| 8 | Ossendorf | Ehrenfeld | 81 | 11,9 |
| 9 | Kalk | Kalk | 72 | 24,7 |
| 10 | Lindenthal | Lindenthal | 64 | 8,4 |
| 11 | Nippes | Nippes | 61 | 20,3 |
| 12 | Neustadt/Süd | Innenstadt | 61 | 21,3 |
| 13 | Altstadt/Süd | Innenstadt | 58 | 25,1 |
| 14 | Poll | Porz | 58 | 11,2 |
| 15 | Zollstock | Rodenkirchen | 51 | 10,1 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 462 | 21,4 % | 28,2 |
| Nippes | 294 | 13,6 % | 9,3 |
| Lindenthal | 292 | 13,5 % | 7,0 |
| Mülheim | 286 | 13,2 % | 5,4 |
| Ehrenfeld | 277 | 12,8 % | 11,5 |
| Kalk | 237 | 11,0 % | 6,3 |
| Rodenkirchen | 165 | 7,6 % | 3,0 |
| Porz | 101 | 4,7 % | 1,3 |
| Chorweiler | 46 | 2,1 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/488b60c3e8d0ff7f10008d380f2a7c840166ddcc/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **13–14 Uhr** (678 Fahrten). Ø Strecke heute: **1.764 m** Luftlinie, Ø Geschwindigkeit: **8,4 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 8 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 488 | 277,9 | 2.026 | 1.797 | 8,2 | 7,1 |
| 01–02 Uhr | 300 | 185,3 | 1.801 | 1.918 | 6,6 | 8,2 |
| 02–03 Uhr | 267 | 115,1 | 2.054 | 1.963 | 8,0 | 7,0 |
| 03–04 Uhr | 186 | 88,6 | 1.976 | 1.946 | 7,5 | 8,6 |
| 04–05 Uhr | 123 | 73,7 | 1.707 | 1.944 | 8,6 | 6,8 |
| 05–06 Uhr | 101 | 98,6 | 2.055 | 1.615 | 10,1 | 5,9 |
| 06–07 Uhr | 85 | 228,3 | 1.436 | 1.458 | 8,0 | 7,0 |
| 07–08 Uhr | 74 | 564,8 | 1.475 | 1.599 | 9,8 | 8,1 |
| 08–09 Uhr | 163 | 681,0 | 1.617 | 1.669 | 9,8 | 7,4 |
| 09–10 Uhr | 310 | 666,8 | 1.637 | 1.632 | 8,7 | 7,8 |
| 10–11 Uhr | 467 | 528,4 | 1.705 | 1.549 | 8,3 | 7,4 |
| 11–12 Uhr | 555 | 663,1 | 1.679 | 1.532 | 8,6 | 6,8 |
| 12–13 Uhr | 672 | 770,4 | 1.743 | 1.496 | 8,5 | 6,9 |
| 13–14 Uhr | 678 | 943,8 | 1.725 | 1.495 | 9,1 | 6,6 |
| 14–15 Uhr | 57 | 875,8 | 858 | 1.568 | 10,1 | 7,0 |
| 15–16 Uhr | 0 | 1.011,8 | – | 1.582 | – | 6,6 |
| 16–17 Uhr | 0 | 1.071,4 | – | 1.595 | – | 6,5 |
| 17–18 Uhr | 0 | 1.186,2 | – | 1.686 | – | 6,5 |
| 18–19 Uhr | 0 | 1.118,2 | – | 1.624 | – | 6,6 |
| 19–20 Uhr | 0 | 963,9 | – | 1.588 | – | 6,4 |
| 20–21 Uhr | 0 | 767,8 | – | 1.578 | – | 6,6 |
| 21–22 Uhr | 0 | 623,1 | – | 1.622 | – | 6,8 |
| 22–23 Uhr | 0 | 521,6 | – | 1.697 | – | 6,9 |
| 23–24 Uhr | 0 | 402,2 | – | 1.682 | – | 6,5 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/488b60c3e8d0ff7f10008d380f2a7c840166ddcc/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 3260 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 3117 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 2990 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 2857 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 2691 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 2256 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 2178 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 1937 | 1,2 |
| 9 | Ehrenfeld ↔ Lindenthal | 1901 | 2,2 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 1888 | 1,7 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225035` | (H) Humboldtstr | 8,3 Tage |
| 2 | `220059` | Birkenweg (H) | 8,3 Tage |
| 3 | `221024` | Merkenich | 8,3 Tage |
| 4 | `221059` | Anna-Lindh-Str. | 8,3 Tage |
| 5 | `221028` | Bensberger Marktweg / Penningsfelder Weg | 8,3 Tage |
| 6 | `224298` | Weidenpesch | 8,3 Tage |
| 7 | `224300` | (H) Auguste-Kowalski-Str. | 8,3 Tage |
| 8 | `220996` | (H) Humboldtstr | 8,3 Tage |
| 9 | `224261` | Worringen | 8,3 Tage |
| 10 | `224262` | Klinik Merheim | 8,3 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/488b60c3e8d0ff7f10008d380f2a7c840166ddcc/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| So 20.12. | 4.526 | 7.982,3 | 82 | 2.289 | 174 |
| Sa 19.12. | 12.628 | 20.266,0 | 90 | 2.242 | 294 |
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
