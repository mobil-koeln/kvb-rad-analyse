# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-20.%20Dezember%202026%2C%2023%3A44%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 20. Dezember 2026, 23:44 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.340-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.340"> <img src="https://img.shields.io/badge/Fahrten%20heute-10.443-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 10.443"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/6a1ab3d71a9aa14921c4f468af2614983fe0709d/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.340 |
| … davon an einer Station | 639 |
| … davon frei im Stadtgebiet abgestellt | 1.701 |
| … davon außerhalb der Kölner Stadtgrenze | 50 |
| Fahrten heute | 10.443 |
| Bewegte Räder heute | 1.657 |
| Gefahrene Strecke heute (Luftlinie) | 18.022,9 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.726 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,9 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,8 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 124.799 |
| Abrufe des Live-Feeds | 2.522 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/6a1ab3d71a9aa14921c4f468af2614983fe0709d/docs/images/top-raeder.svg" width="800"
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
| 1 | `223653` | 19 | 40,9 | 6,5 |
| 2 | `220613` | 18 | 38,7 | 4,4 |
| 3 | `221811` | 17 | 35,5 | 4,0 |
| 4 | `220504` | 17 | 34,7 | 5,1 |
| 5 | `224899` | 16 | 34,2 | 4,2 |
| 6 | `222853` | 18 | 34,2 | 3,3 |
| 7 | `224438` | 16 | 33,4 | 4,2 |
| 8 | `220485` | 17 | 32,8 | 3,7 |
| 9 | `221874` | 15 | 32,7 | 3,5 |
| 10 | `221584` | 17 | 32,1 | 7,7 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222800` | 95 | 183,1 | 5,2 |
| 2 | `224962` | 93 | 164,0 | 5,0 |
| 3 | `222225` | 91 | 162,5 | 6,4 |
| 4 | `221705` | 92 | 162,0 | 6,8 |
| 5 | `221993` | 94 | 161,1 | 5,7 |
| 6 | `224047` | 90 | 160,9 | 5,2 |
| 7 | `224120` | 92 | 159,5 | 5,3 |
| 8 | `221777` | 85 | 157,8 | 7,1 |
| 9 | `220485` | 87 | 157,2 | 4,6 |
| 10 | `222853` | 98 | 156,7 | 6,8 |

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
| 4 | `224249` | 113 | 189,9 | 5,0 |
| 5 | `224678` | 120 | 188,0 | 6,0 |
| 6 | `224962` | 103 | 186,8 | 10,8 |
| 7 | `222641` | 105 | 184,7 | 6,5 |
| 8 | `220150` | 106 | 183,0 | 7,1 |
| 9 | `222126` | 102 | 181,9 | 5,0 |
| 10 | `224047` | 98 | 180,5 | 5,9 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222800` | 103 | 199,3 | 6,2 |
| 2 | `221705` | 109 | 193,7 | 6,8 |
| 3 | `224120` | 110 | 190,4 | 5,3 |
| 4 | `224249` | 113 | 189,9 | 5,0 |
| 5 | `224678` | 120 | 188,0 | 6,0 |
| 6 | `224962` | 103 | 186,8 | 10,8 |
| 7 | `222641` | 105 | 184,7 | 6,5 |
| 8 | `220150` | 106 | 183,0 | 7,1 |
| 9 | `222126` | 102 | 181,9 | 5,0 |
| 10 | `224047` | 98 | 180,5 | 5,9 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/6a1ab3d71a9aa14921c4f468af2614983fe0709d/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/6a1ab3d71a9aa14921c4f468af2614983fe0709d/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/6a1ab3d71a9aa14921c4f468af2614983fe0709d/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 11 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Mülheim | Mülheim | 134 | 18,7 |
| 2 | Altstadt/Nord | Innenstadt | 108 | 43,8 |
| 3 | Sülz | Lindenthal | 103 | 20,0 |
| 4 | Nippes | Nippes | 102 | 34,0 |
| 5 | Ehrenfeld | Ehrenfeld | 101 | 26,7 |
| 6 | Niehl | Nippes | 93 | 7,8 |
| 7 | Ossendorf | Ehrenfeld | 87 | 12,8 |
| 8 | Zollstock | Rodenkirchen | 83 | 16,5 |
| 9 | Kalk | Kalk | 82 | 28,2 |
| 10 | Lindenthal | Lindenthal | 75 | 9,8 |
| 11 | Deutz | Innenstadt | 69 | 13,0 |
| 12 | Neustadt/Süd | Innenstadt | 63 | 22,0 |
| 13 | Altstadt/Süd | Innenstadt | 61 | 26,3 |
| 14 | Poll | Porz | 56 | 10,8 |
| 15 | Humboldt/Gremberg | Kalk | 56 | 19,7 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 354 | 15,5 % | 21,6 |
| Nippes | 349 | 15,2 % | 11,1 |
| Ehrenfeld | 321 | 14,0 % | 13,3 |
| Lindenthal | 319 | 13,9 % | 7,7 |
| Mülheim | 312 | 13,6 % | 5,9 |
| Kalk | 261 | 11,4 % | 6,9 |
| Rodenkirchen | 224 | 9,8 % | 4,1 |
| Porz | 102 | 4,5 % | 1,3 |
| Chorweiler | 48 | 2,1 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/6a1ab3d71a9aa14921c4f468af2614983fe0709d/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **14–15 Uhr** (841 Fahrten). Ø Strecke heute: **1.726 m** Luftlinie, Ø Geschwindigkeit: **7,9 km/h**.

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
| 10–11 Uhr | 468 | 528,4 | 1.705 | 1.549 | 7,6 | 7,4 |
| 11–12 Uhr | 559 | 663,1 | 1.678 | 1.532 | 7,1 | 6,8 |
| 12–13 Uhr | 673 | 770,4 | 1.741 | 1.496 | 8,4 | 6,9 |
| 13–14 Uhr | 712 | 943,8 | 1.814 | 1.495 | 8,4 | 6,6 |
| 14–15 Uhr | 841 | 875,8 | 1.707 | 1.568 | 8,2 | 7,0 |
| 15–16 Uhr | 816 | 1.011,8 | 1.708 | 1.582 | 8,3 | 6,6 |
| 16–17 Uhr | 825 | 1.071,4 | 1.762 | 1.595 | 8,1 | 6,5 |
| 17–18 Uhr | 812 | 1.186,2 | 1.692 | 1.686 | 7,9 | 6,5 |
| 18–19 Uhr | 688 | 1.118,2 | 1.706 | 1.624 | 7,7 | 6,6 |
| 19–20 Uhr | 607 | 963,9 | 1.624 | 1.588 | 8,0 | 6,4 |
| 20–21 Uhr | 497 | 767,8 | 1.574 | 1.578 | 7,6 | 6,6 |
| 21–22 Uhr | 363 | 623,4 | 1.682 | 1.622 | 8,6 | 6,6 |
| 22–23 Uhr | 342 | 521,6 | 1.558 | 1.697 | 8,8 | 6,9 |
| 23–24 Uhr | 137 | 402,4 | 1.467 | 1.682 | 9,7 | 6,4 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/6a1ab3d71a9aa14921c4f468af2614983fe0709d/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 3374 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 3232 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 3152 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 3026 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 2856 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 2353 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 2319 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 2036 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 2008 | 1,7 |
| 10 | Ehrenfeld ↔ Lindenthal | 1971 | 2,2 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `222983` | Teufelsbergstraße/Kallbergstraße | 8,7 Tage |
| 2 | `225035` | (H) Humboldtstr | 8,7 Tage |
| 3 | `225010` | Klettenberg | 8,7 Tage |
| 4 | `220095` | (H) Immendorf (R) | 8,7 Tage |
| 5 | `29852` | Bickendorf | 8,7 Tage |
| 6 | `220059` | Birkenweg (H) | 8,7 Tage |
| 7 | `220052` | Longericher Str/Hansenstraße | 8,7 Tage |
| 8 | `225092` | Teufelsbergstraße/Kallbergstraße | 8,7 Tage |
| 9 | `224996` | Rodenkirchenbad (R) | 8,7 Tage |
| 10 | `224994` | Bhf Stümpen - KVB | 8,7 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/6a1ab3d71a9aa14921c4f468af2614983fe0709d/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| So 20.12. | 10.443 | 18.022,9 | 118 | 2.270 | 289 |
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
