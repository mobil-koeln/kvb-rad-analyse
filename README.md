# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-20.%20Dezember%202026%2C%2017%3A54%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 20. Dezember 2026, 17:54 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.188-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.188"> <img src="https://img.shields.io/badge/Fahrten%20heute-7.504-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 7.504"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f097b5e1be6c8daa4e6245e93fbfabcd797fc418/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.188 |
| … davon an einer Station | 689 |
| … davon frei im Stadtgebiet abgestellt | 1.499 |
| … davon außerhalb der Kölner Stadtgrenze | 51 |
| Fahrten heute | 7.504 |
| Bewegte Räder heute | 1.564 |
| Gefahrene Strecke heute (Luftlinie) | 13.114,6 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.748 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,0 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,8 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 121.860 |
| Abrufe des Live-Feeds | 2.450 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f097b5e1be6c8daa4e6245e93fbfabcd797fc418/docs/images/top-raeder.svg" width="800"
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
| 1 | `220504` | 15 | 31,1 | 5,1 |
| 2 | `220485` | 14 | 28,4 | 3,7 |
| 3 | `224899` | 12 | 28,1 | 4,2 |
| 4 | `223499` | 11 | 27,7 | 7,2 |
| 5 | `220613` | 13 | 27,6 | 3,2 |
| 6 | `220436` | 16 | 27,6 | 5,7 |
| 7 | `223653` | 14 | 26,3 | 3,3 |
| 8 | `222406` | 19 | 26,1 | 3,4 |
| 9 | `223550` | 7 | 26,0 | 8,9 |
| 10 | `224438` | 12 | 25,8 | 4,2 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222800` | 93 | 177,6 | 5,2 |
| 2 | `224962` | 93 | 164,0 | 5,0 |
| 3 | `221993` | 94 | 161,1 | 5,7 |
| 4 | `221705` | 90 | 158,0 | 6,8 |
| 5 | `224120` | 90 | 157,2 | 5,3 |
| 6 | `221946` | 92 | 155,8 | 5,2 |
| 7 | `222225` | 88 | 154,9 | 6,4 |
| 8 | `224678` | 96 | 154,2 | 6,0 |
| 9 | `224047` | 85 | 152,9 | 5,2 |
| 10 | `220485` | 84 | 152,8 | 4,6 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222800` | 101 | 193,8 | 6,2 |
| 2 | `221705` | 107 | 189,7 | 6,8 |
| 3 | `224120` | 108 | 188,1 | 5,3 |
| 4 | `224678` | 118 | 187,2 | 6,0 |
| 5 | `224962` | 103 | 186,8 | 10,8 |
| 6 | `224249` | 110 | 185,9 | 5,0 |
| 7 | `222641` | 102 | 183,7 | 6,5 |
| 8 | `222126` | 101 | 181,4 | 5,0 |
| 9 | `220718` | 102 | 177,1 | 6,3 |
| 10 | `224302` | 86 | 176,3 | 6,0 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222800` | 101 | 193,8 | 6,2 |
| 2 | `221705` | 107 | 189,7 | 6,8 |
| 3 | `224120` | 108 | 188,1 | 5,3 |
| 4 | `224678` | 118 | 187,2 | 6,0 |
| 5 | `224962` | 103 | 186,8 | 10,8 |
| 6 | `224249` | 110 | 185,9 | 5,0 |
| 7 | `222641` | 102 | 183,7 | 6,5 |
| 8 | `222126` | 101 | 181,4 | 5,0 |
| 9 | `220718` | 102 | 177,1 | 6,3 |
| 10 | `224302` | 86 | 176,3 | 6,0 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f097b5e1be6c8daa4e6245e93fbfabcd797fc418/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f097b5e1be6c8daa4e6245e93fbfabcd797fc418/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f097b5e1be6c8daa4e6245e93fbfabcd797fc418/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 161 | 65,2 |
| 2 | Mülheim | Mülheim | 125 | 17,5 |
| 3 | Deutz | Innenstadt | 101 | 19,1 |
| 4 | Ehrenfeld | Ehrenfeld | 97 | 25,6 |
| 5 | Altstadt/Süd | Innenstadt | 87 | 37,6 |
| 6 | Neustadt/Nord | Innenstadt | 86 | 24,9 |
| 7 | Sülz | Lindenthal | 86 | 16,7 |
| 8 | Niehl | Nippes | 82 | 6,9 |
| 9 | Ossendorf | Ehrenfeld | 78 | 11,5 |
| 10 | Kalk | Kalk | 65 | 22,3 |
| 11 | Neustadt/Süd | Innenstadt | 61 | 21,3 |
| 12 | Nippes | Nippes | 60 | 20,0 |
| 13 | Poll | Porz | 55 | 10,6 |
| 14 | Bickendorf | Ehrenfeld | 51 | 22,1 |
| 15 | Höhenhaus | Mülheim | 49 | 9,5 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 496 | 23,2 % | 30,2 |
| Mülheim | 296 | 13,9 % | 5,6 |
| Ehrenfeld | 281 | 13,1 % | 11,7 |
| Lindenthal | 272 | 12,7 % | 6,5 |
| Nippes | 269 | 12,6 % | 8,5 |
| Kalk | 230 | 10,8 % | 6,1 |
| Rodenkirchen | 145 | 6,8 % | 2,7 |
| Porz | 100 | 4,7 % | 1,3 |
| Chorweiler | 48 | 2,2 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f097b5e1be6c8daa4e6245e93fbfabcd797fc418/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **14–15 Uhr** (840 Fahrten). Ø Strecke heute: **1.748 m** Luftlinie, Ø Geschwindigkeit: **8,0 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 8 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 489 | 277,9 | 2.026 | 1.797 | 7,3 | 7,1 |
| 01–02 Uhr | 300 | 185,3 | 1.801 | 1.918 | 6,6 | 8,2 |
| 02–03 Uhr | 268 | 115,1 | 2.062 | 1.963 | 6,8 | 7,0 |
| 03–04 Uhr | 187 | 88,6 | 1.972 | 1.946 | 6,0 | 8,6 |
| 04–05 Uhr | 123 | 73,7 | 1.707 | 1.944 | 8,6 | 6,8 |
| 05–06 Uhr | 101 | 98,6 | 2.055 | 1.615 | 10,1 | 5,9 |
| 06–07 Uhr | 85 | 228,3 | 1.436 | 1.458 | 8,0 | 7,0 |
| 07–08 Uhr | 74 | 564,8 | 1.475 | 1.599 | 9,8 | 8,1 |
| 08–09 Uhr | 164 | 681,0 | 1.628 | 1.669 | 7,6 | 7,4 |
| 09–10 Uhr | 311 | 666,8 | 1.640 | 1.632 | 8,1 | 7,8 |
| 10–11 Uhr | 467 | 528,4 | 1.705 | 1.549 | 8,3 | 7,4 |
| 11–12 Uhr | 558 | 663,1 | 1.673 | 1.532 | 7,6 | 6,8 |
| 12–13 Uhr | 673 | 770,4 | 1.741 | 1.496 | 8,4 | 6,9 |
| 13–14 Uhr | 712 | 943,8 | 1.814 | 1.495 | 8,4 | 6,6 |
| 14–15 Uhr | 840 | 875,8 | 1.707 | 1.568 | 8,5 | 7,0 |
| 15–16 Uhr | 815 | 1.011,8 | 1.709 | 1.582 | 8,4 | 6,6 |
| 16–17 Uhr | 822 | 1.071,4 | 1.762 | 1.595 | 8,4 | 6,5 |
| 17–18 Uhr | 515 | 1.186,2 | 1.491 | 1.686 | 8,7 | 6,5 |
| 18–19 Uhr | 0 | 1.118,2 | – | 1.624 | – | 6,6 |
| 19–20 Uhr | 0 | 963,9 | – | 1.588 | – | 6,4 |
| 20–21 Uhr | 0 | 767,8 | – | 1.578 | – | 6,6 |
| 21–22 Uhr | 0 | 623,4 | – | 1.622 | – | 6,6 |
| 22–23 Uhr | 0 | 521,6 | – | 1.697 | – | 6,9 |
| 23–24 Uhr | 0 | 402,4 | – | 1.682 | – | 6,4 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f097b5e1be6c8daa4e6245e93fbfabcd797fc418/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 3319 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 3177 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 3091 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 2942 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 2770 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 2301 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 2254 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 1993 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 1949 | 1,7 |
| 10 | Ehrenfeld ↔ Lindenthal | 1940 | 2,2 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `220095` | (H) Immendorf (R) | 8,4 Tage |
| 2 | `221505` | (H) Merkenich Mitte (R) | 8,4 Tage |
| 3 | `223602` | Bhf Stümpen - KVB | 8,4 Tage |
| 4 | `223665` | Longericher Str/Hansenstraße | 8,4 Tage |
| 5 | `223573` | Mülheim | 8,4 Tage |
| 6 | `223579` | Bhf Stümpen - KVB | 8,4 Tage |
| 7 | `223582` | (H) Merkenich Mitte (R) | 8,4 Tage |
| 8 | `223620` | Teufelsbergstraße/Kallbergstraße | 8,4 Tage |
| 9 | `220164` | Poll | 8,4 Tage |
| 10 | `224845` | Bhf Stümpen - KVB | 8,4 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f097b5e1be6c8daa4e6245e93fbfabcd797fc418/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| So 20.12. | 7.504 | 13.114,6 | 103 | 2.272 | 217 |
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
