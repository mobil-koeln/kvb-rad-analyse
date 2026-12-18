# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-18.%20Dezember%202026%2C%2022%3A05%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 18. Dezember 2026, 22:05 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.204-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.204"> <img src="https://img.shields.io/badge/Fahrten%20heute-15.373-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 15.373"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/01319037d8c619277e304544944b09aa7cd0acec/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.204 |
| … davon an einer Station | 688 |
| … davon frei im Stadtgebiet abgestellt | 1.516 |
| … davon außerhalb der Kölner Stadtgrenze | 50 |
| Fahrten heute | 15.373 |
| Bewegte Räder heute | 1.922 |
| Gefahrene Strecke heute (Luftlinie) | 24.307,1 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.581 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,4 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,0 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 100.295 |
| Abrufe des Live-Feeds | 1.917 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/01319037d8c619277e304544944b09aa7cd0acec/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Fr, 18. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222126` | 16 | 39,9 | 5,0 |
| 2 | `221440` | 22 | 39,4 | 5,6 |
| 3 | `222340` | 20 | 39,0 | 5,2 |
| 4 | `221283` | 15 | 38,4 | 4,7 |
| 5 | `223930` | 16 | 36,6 | 3,8 |
| 6 | `220672` | 18 | 36,4 | 4,9 |
| 7 | `223292` | 15 | 36,1 | 5,2 |
| 8 | `224873` | 16 | 35,8 | 4,7 |
| 9 | `223184` | 18 | 35,6 | 4,9 |
| 10 | `220617` | 20 | 35,6 | 5,1 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222178` | 74 | 131,6 | 5,2 |
| 2 | `221993` | 73 | 126,5 | 5,7 |
| 3 | `221198` | 69 | 126,2 | 4,8 |
| 4 | `220387` | 70 | 124,6 | 7,4 |
| 5 | `222238` | 65 | 123,7 | 7,3 |
| 6 | `222116` | 68 | 122,4 | 6,2 |
| 7 | `224962` | 68 | 122,4 | 4,8 |
| 8 | `222225` | 72 | 122,2 | 5,4 |
| 9 | `224271` | 76 | 121,5 | 4,9 |
| 10 | `222200` | 66 | 120,8 | 6,3 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223009` | 97 | 161,1 | 5,0 |
| 2 | `224302` | 75 | 153,1 | 6,0 |
| 3 | `224678` | 94 | 149,1 | 4,8 |
| 4 | `222641` | 84 | 147,5 | 6,5 |
| 5 | `222178` | 88 | 147,0 | 5,2 |
| 6 | `221705` | 85 | 147,0 | 5,5 |
| 7 | `221198` | 82 | 146,9 | 4,8 |
| 8 | `222712` | 84 | 146,1 | 5,5 |
| 9 | `224098` | 86 | 145,8 | 7,3 |
| 10 | `222200` | 81 | 145,6 | 6,3 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223009` | 97 | 161,1 | 5,0 |
| 2 | `224302` | 75 | 153,1 | 6,0 |
| 3 | `224678` | 94 | 149,1 | 4,8 |
| 4 | `222641` | 84 | 147,5 | 6,5 |
| 5 | `222178` | 88 | 147,0 | 5,2 |
| 6 | `221705` | 85 | 147,0 | 5,5 |
| 7 | `221198` | 82 | 146,9 | 4,8 |
| 8 | `222712` | 84 | 146,1 | 5,5 |
| 9 | `224098` | 86 | 145,8 | 7,3 |
| 10 | `222200` | 81 | 145,6 | 6,3 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/01319037d8c619277e304544944b09aa7cd0acec/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/01319037d8c619277e304544944b09aa7cd0acec/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/01319037d8c619277e304544944b09aa7cd0acec/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 13 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 159 | 64,4 |
| 2 | Mülheim | Mülheim | 140 | 19,5 |
| 3 | Neustadt/Süd | Innenstadt | 126 | 44,0 |
| 4 | Ehrenfeld | Ehrenfeld | 122 | 32,2 |
| 5 | Niehl | Nippes | 94 | 7,9 |
| 6 | Neustadt/Nord | Innenstadt | 91 | 26,3 |
| 7 | Deutz | Innenstadt | 87 | 16,4 |
| 8 | Ossendorf | Ehrenfeld | 74 | 10,9 |
| 9 | Altstadt/Süd | Innenstadt | 71 | 30,7 |
| 10 | Kalk | Kalk | 68 | 23,4 |
| 11 | Sülz | Lindenthal | 68 | 13,2 |
| 12 | Zollstock | Rodenkirchen | 58 | 11,5 |
| 13 | Neuehrenfeld | Ehrenfeld | 57 | 22,5 |
| 14 | Bickendorf | Ehrenfeld | 48 | 20,8 |
| 15 | Poll | Porz | 48 | 9,3 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 534 | 24,8 % | 32,5 |
| Ehrenfeld | 330 | 15,3 % | 13,7 |
| Mülheim | 283 | 13,1 % | 5,4 |
| Nippes | 264 | 12,3 % | 8,4 |
| Lindenthal | 237 | 11,0 % | 5,7 |
| Kalk | 213 | 9,9 % | 5,6 |
| Rodenkirchen | 159 | 7,4 % | 2,9 |
| Porz | 90 | 4,2 % | 1,1 |
| Chorweiler | 44 | 2,0 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/01319037d8c619277e304544944b09aa7cd0acec/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **17–18 Uhr** (1.226 Fahrten). Ø Strecke heute: **1.581 m** Luftlinie, Ø Geschwindigkeit: **7,4 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 6 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 258 | 228,0 | 1.657 | 1.792 | 7,6 | 7,2 |
| 01–02 Uhr | 141 | 151,0 | 2.040 | 1.941 | 9,0 | 8,1 |
| 02–03 Uhr | 112 | 90,2 | 2.265 | 1.992 | 8,4 | 6,6 |
| 03–04 Uhr | 81 | 71,6 | 2.288 | 1.954 | 9,7 | 8,6 |
| 04–05 Uhr | 65 | 66,0 | 1.909 | 1.908 | 6,6 | 6,2 |
| 05–06 Uhr | 88 | 96,4 | 1.450 | 1.618 | 7,8 | 5,2 |
| 06–07 Uhr | 260 | 246,0 | 1.368 | 1.483 | 6,1 | 7,1 |
| 07–08 Uhr | 779 | 602,2 | 1.521 | 1.614 | 7,6 | 8,3 |
| 08–09 Uhr | 872 | 723,5 | 1.686 | 1.672 | 8,7 | 7,5 |
| 09–10 Uhr | 812 | 699,0 | 1.643 | 1.641 | 7,3 | 7,9 |
| 10–11 Uhr | 638 | 524,3 | 1.518 | 1.555 | 7,6 | 7,2 |
| 11–12 Uhr | 785 | 678,5 | 1.575 | 1.534 | 6,0 | 7,0 |
| 12–13 Uhr | 973 | 772,5 | 1.411 | 1.513 | 6,6 | 7,0 |
| 13–14 Uhr | 1.206 | 938,3 | 1.454 | 1.500 | 6,9 | 6,7 |
| 14–15 Uhr | 1.014 | 852,0 | 1.494 | 1.584 | 7,5 | 7,3 |
| 15–16 Uhr | 1.215 | 995,2 | 1.546 | 1.594 | 7,2 | 6,5 |
| 16–17 Uhr | 1.136 | 1.086,0 | 1.596 | 1.605 | 6,8 | 6,5 |
| 17–18 Uhr | 1.226 | 1.223,7 | 1.642 | 1.711 | 7,4 | 6,6 |
| 18–19 Uhr | 1.156 | 1.132,0 | 1.636 | 1.626 | 7,7 | 6,6 |
| 19–20 Uhr | 1.016 | 961,3 | 1.578 | 1.581 | 8,2 | 6,5 |
| 20–21 Uhr | 901 | 737,0 | 1.645 | 1.558 | 8,7 | 6,6 |
| 21–22 Uhr | 635 | 608,2 | 1.620 | 1.605 | 8,9 | 6,9 |
| 22–23 Uhr | 4 | 495,5 | 440 | 1.703 | 10,6 | 7,1 |
| 23–24 Uhr | 0 | 333,5 | – | 1.650 | – | 6,7 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/01319037d8c619277e304544944b09aa7cd0acec/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 2858 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 2769 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 2539 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 2372 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 2204 | 1,5 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 1836 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 1745 | 1,8 |
| 8 | Ehrenfeld ↔ Lindenthal | 1692 | 2,2 |
| 9 | Altstadt/Nord ↔ Altstadt/Süd | 1657 | 1,2 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 1566 | 1,7 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `220976` | Adolf-Menzel-Str./Lukas-Cranach-Str. | 6,6 Tage |
| 2 | `220996` | (H) Humboldtstr | 6,6 Tage |
| 3 | `221028` | Bensberger Marktweg / Penningsfelder Weg | 6,6 Tage |
| 4 | `221024` | Merkenich | 6,6 Tage |
| 5 | `221059` | Anna-Lindh-Str. | 6,6 Tage |
| 6 | `220749` | Zollstock | 6,6 Tage |
| 7 | `224857` | Longericher Str/Hansenstraße | 6,6 Tage |
| 8 | `224853` | Ossendorf | 6,6 Tage |
| 9 | `220777` | Birkenweg (H) | 6,6 Tage |
| 10 | `220775` | Aldi Flittard | 6,6 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/01319037d8c619277e304544944b09aa7cd0acec/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Fr 18.12. | 15.373 | 24.307,1 | 96 | 2.276 | 269 |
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
