# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-20.%20Dezember%202026%2C%2019%3A54%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 20. Dezember 2026, 19:54 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.254-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.254"> <img src="https://img.shields.io/badge/Fahrten%20heute-8.907-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 8.907"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ee15ab492a17b8743e64b194ca85c9b4b4efaa74/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.254 |
| … davon an einer Station | 672 |
| … davon frei im Stadtgebiet abgestellt | 1.582 |
| … davon außerhalb der Kölner Stadtgrenze | 49 |
| Fahrten heute | 8.907 |
| Bewegte Räder heute | 1.618 |
| Gefahrene Strecke heute (Luftlinie) | 15.507,9 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.741 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,0 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,8 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 123.263 |
| Abrufe des Live-Feeds | 2.476 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ee15ab492a17b8743e64b194ca85c9b4b4efaa74/docs/images/top-raeder.svg" width="800"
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
| 1 | `223653` | 17 | 33,8 | 3,3 |
| 2 | `220485` | 17 | 32,8 | 3,7 |
| 3 | `220504` | 16 | 32,1 | 5,1 |
| 4 | `221584` | 17 | 32,1 | 7,7 |
| 5 | `220613` | 14 | 32,0 | 4,4 |
| 6 | `222800` | 12 | 30,5 | 5,1 |
| 7 | `224668` | 17 | 30,5 | 4,3 |
| 8 | `224971` | 8 | 30,4 | 9,2 |
| 9 | `222829` | 12 | 29,9 | 4,4 |
| 10 | `223499` | 12 | 29,1 | 7,2 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222800` | 95 | 183,1 | 5,2 |
| 2 | `224962` | 93 | 164,0 | 5,0 |
| 3 | `221705` | 92 | 162,0 | 6,8 |
| 4 | `221993` | 94 | 161,1 | 5,7 |
| 5 | `224120` | 92 | 159,5 | 5,3 |
| 6 | `222225` | 90 | 158,5 | 6,4 |
| 7 | `224047` | 87 | 157,4 | 5,2 |
| 8 | `220485` | 87 | 157,2 | 4,6 |
| 9 | `221946` | 92 | 155,8 | 5,2 |
| 10 | `224678` | 98 | 155,0 | 6,0 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222800` | 103 | 199,3 | 6,2 |
| 2 | `221705` | 109 | 193,7 | 6,8 |
| 3 | `224120` | 110 | 190,4 | 5,3 |
| 4 | `224249` | 111 | 188,2 | 5,0 |
| 5 | `224678` | 120 | 188,0 | 6,0 |
| 6 | `224962` | 103 | 186,8 | 10,8 |
| 7 | `222641` | 103 | 184,1 | 6,5 |
| 8 | `222126` | 102 | 181,9 | 5,0 |
| 9 | `223009` | 113 | 179,2 | 5,0 |
| 10 | `220150` | 105 | 178,5 | 7,1 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222800` | 103 | 199,3 | 6,2 |
| 2 | `221705` | 109 | 193,7 | 6,8 |
| 3 | `224120` | 110 | 190,4 | 5,3 |
| 4 | `224249` | 111 | 188,2 | 5,0 |
| 5 | `224678` | 120 | 188,0 | 6,0 |
| 6 | `224962` | 103 | 186,8 | 10,8 |
| 7 | `222641` | 103 | 184,1 | 6,5 |
| 8 | `222126` | 102 | 181,9 | 5,0 |
| 9 | `223009` | 113 | 179,2 | 5,0 |
| 10 | `220150` | 105 | 178,5 | 7,1 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ee15ab492a17b8743e64b194ca85c9b4b4efaa74/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ee15ab492a17b8743e64b194ca85c9b4b4efaa74/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ee15ab492a17b8743e64b194ca85c9b4b4efaa74/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 161 | 65,2 |
| 2 | Mülheim | Mülheim | 133 | 18,6 |
| 3 | Ehrenfeld | Ehrenfeld | 92 | 24,3 |
| 4 | Sülz | Lindenthal | 86 | 16,7 |
| 5 | Ossendorf | Ehrenfeld | 83 | 12,2 |
| 6 | Niehl | Nippes | 81 | 6,8 |
| 7 | Deutz | Innenstadt | 78 | 14,7 |
| 8 | Altstadt/Süd | Innenstadt | 78 | 33,7 |
| 9 | Nippes | Nippes | 73 | 24,3 |
| 10 | Kalk | Kalk | 73 | 25,1 |
| 11 | Neustadt/Nord | Innenstadt | 72 | 20,8 |
| 12 | Poll | Porz | 60 | 11,6 |
| 13 | Bickendorf | Ehrenfeld | 59 | 25,6 |
| 14 | Neustadt/Süd | Innenstadt | 59 | 20,6 |
| 15 | Zollstock | Rodenkirchen | 53 | 10,5 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 448 | 20,3 % | 27,3 |
| Ehrenfeld | 307 | 13,9 % | 12,7 |
| Mülheim | 305 | 13,8 % | 5,8 |
| Nippes | 290 | 13,2 % | 9,2 |
| Lindenthal | 284 | 12,9 % | 6,8 |
| Kalk | 244 | 11,1 % | 6,5 |
| Rodenkirchen | 173 | 7,8 % | 3,2 |
| Porz | 106 | 4,8 % | 1,3 |
| Chorweiler | 48 | 2,2 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ee15ab492a17b8743e64b194ca85c9b4b4efaa74/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **14–15 Uhr** (840 Fahrten). Ø Strecke heute: **1.741 m** Luftlinie, Ø Geschwindigkeit: **8,0 km/h**.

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
| 08–09 Uhr | 165 | 681,0 | 1.634 | 1.669 | 6,1 | 7,4 |
| 09–10 Uhr | 311 | 666,8 | 1.640 | 1.632 | 8,1 | 7,8 |
| 10–11 Uhr | 467 | 528,4 | 1.705 | 1.549 | 8,3 | 7,4 |
| 11–12 Uhr | 558 | 663,1 | 1.673 | 1.532 | 7,6 | 6,8 |
| 12–13 Uhr | 673 | 770,4 | 1.741 | 1.496 | 8,4 | 6,9 |
| 13–14 Uhr | 712 | 943,8 | 1.814 | 1.495 | 8,4 | 6,6 |
| 14–15 Uhr | 840 | 875,8 | 1.707 | 1.568 | 8,5 | 7,0 |
| 15–16 Uhr | 816 | 1.011,8 | 1.708 | 1.582 | 8,3 | 6,6 |
| 16–17 Uhr | 825 | 1.071,4 | 1.762 | 1.595 | 8,1 | 6,5 |
| 17–18 Uhr | 812 | 1.186,2 | 1.692 | 1.686 | 7,9 | 6,5 |
| 18–19 Uhr | 682 | 1.118,2 | 1.706 | 1.624 | 8,3 | 6,6 |
| 19–20 Uhr | 419 | 963,9 | 1.467 | 1.588 | 8,8 | 6,4 |
| 20–21 Uhr | 0 | 767,8 | – | 1.578 | – | 6,6 |
| 21–22 Uhr | 0 | 623,4 | – | 1.622 | – | 6,6 |
| 22–23 Uhr | 0 | 521,6 | – | 1.697 | – | 6,9 |
| 23–24 Uhr | 0 | 402,4 | – | 1.682 | – | 6,4 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ee15ab492a17b8743e64b194ca85c9b4b4efaa74/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 3340 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 3206 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 3121 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 2987 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 2813 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 2330 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 2283 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 2018 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 1974 | 1,7 |
| 10 | Ehrenfeld ↔ Lindenthal | 1953 | 2,2 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225092` | Teufelsbergstraße/Kallbergstraße | 8,5 Tage |
| 2 | `220705` | Bhf Stümpen - KVB | 8,5 Tage |
| 3 | `29852` | Bickendorf | 8,5 Tage |
| 4 | `220996` | (H) Humboldtstr | 8,5 Tage |
| 5 | `221024` | Merkenich | 8,5 Tage |
| 6 | `221028` | Bensberger Marktweg / Penningsfelder Weg | 8,5 Tage |
| 7 | `221059` | Anna-Lindh-Str. | 8,5 Tage |
| 8 | `221207` | (H) Humboldtstr | 8,5 Tage |
| 9 | `221245` | Teufelsbergstraße/Kallbergstraße | 8,5 Tage |
| 10 | `220625` | Bensberger Marktweg / Penningsfelder Weg | 8,5 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ee15ab492a17b8743e64b194ca85c9b4b4efaa74/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| So 20.12. | 8.907 | 15.507,9 | 109 | 2.266 | 243 |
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
