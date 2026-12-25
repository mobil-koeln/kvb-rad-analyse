# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-25.%20Dezember%202026%2C%2016%3A58%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 25. Dezember 2026, 16:58 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.217-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.217"> <img src="https://img.shields.io/badge/Fahrten%20heute-2.098-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 2.098"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/1e75429be5c681845615c0473807b6bd81868e79/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.217 |
| … davon an einer Station | 765 |
| … davon frei im Stadtgebiet abgestellt | 1.452 |
| … davon außerhalb der Kölner Stadtgrenze | 43 |
| Fahrten heute | 2.098 |
| Bewegte Räder heute | 938 |
| Gefahrene Strecke heute (Luftlinie) | 3.250,9 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.550 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,5 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,7 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 169.537 |
| Abrufe des Live-Feeds | 3.899 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/1e75429be5c681845615c0473807b6bd81868e79/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Fr, 25. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221851` | 7 | 17,3 | 4,2 |
| 2 | `222094` | 7 | 16,5 | 4,3 |
| 3 | `225014` | 7 | 14,4 | 3,0 |
| 4 | `224998` | 9 | 14,3 | 2,9 |
| 5 | `222091` | 6 | 13,8 | 3,9 |
| 6 | `220249` | 5 | 13,4 | 3,7 |
| 7 | `224689` | 6 | 13,3 | 4,0 |
| 8 | `221706` | 6 | 13,2 | 3,6 |
| 9 | `222053` | 6 | 12,9 | 5,1 |
| 10 | `220496` | 3 | 12,8 | 5,8 |

</td>
<td valign="top">

<b>Diese Woche (KW 52)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221479` | 51 | 102,9 | 5,5 |
| 2 | `224411` | 63 | 94,9 | 5,4 |
| 3 | `224084` | 46 | 93,8 | 4,8 |
| 4 | `224584` | 51 | 91,4 | 5,8 |
| 5 | `222227` | 40 | 89,2 | 7,0 |
| 6 | `223638` | 50 | 86,4 | 6,0 |
| 7 | `223946` | 55 | 86,2 | 7,0 |
| 8 | `222359` | 47 | 83,1 | 8,1 |
| 9 | `220213` | 44 | 83,1 | 4,8 |
| 10 | `223008` | 51 | 82,7 | 4,5 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221479` | 148 | 259,4 | 5,5 |
| 2 | `225082` | 143 | 254,0 | 7,0 |
| 3 | `222641` | 144 | 248,2 | 6,5 |
| 4 | `220213` | 136 | 245,4 | 6,8 |
| 5 | `221671` | 145 | 237,1 | 5,1 |
| 6 | `224249` | 146 | 237,1 | 5,7 |
| 7 | `222800` | 122 | 236,5 | 6,2 |
| 8 | `222126` | 133 | 234,0 | 5,3 |
| 9 | `224084` | 124 | 232,6 | 5,2 |
| 10 | `223943` | 138 | 232,1 | 6,6 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221479` | 148 | 259,4 | 5,5 |
| 2 | `225082` | 143 | 254,0 | 7,0 |
| 3 | `222641` | 144 | 248,2 | 6,5 |
| 4 | `220213` | 136 | 245,4 | 6,8 |
| 5 | `221671` | 145 | 237,1 | 5,1 |
| 6 | `224249` | 146 | 237,1 | 5,7 |
| 7 | `222800` | 122 | 236,5 | 6,2 |
| 8 | `222126` | 133 | 234,0 | 5,3 |
| 9 | `224084` | 124 | 232,6 | 5,2 |
| 10 | `223943` | 138 | 232,1 | 6,6 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/1e75429be5c681845615c0473807b6bd81868e79/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/1e75429be5c681845615c0473807b6bd81868e79/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/1e75429be5c681845615c0473807b6bd81868e79/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 208 | 84,3 |
| 2 | Mülheim | Mülheim | 129 | 18,0 |
| 3 | Ehrenfeld | Ehrenfeld | 117 | 30,9 |
| 4 | Niehl | Nippes | 96 | 8,0 |
| 5 | Deutz | Innenstadt | 92 | 17,4 |
| 6 | Ossendorf | Ehrenfeld | 87 | 12,8 |
| 7 | Neuehrenfeld | Ehrenfeld | 72 | 28,4 |
| 8 | Poll | Porz | 69 | 13,3 |
| 9 | Kalk | Kalk | 66 | 22,7 |
| 10 | Sülz | Lindenthal | 64 | 12,4 |
| 11 | Bilderstöckchen | Nippes | 55 | 14,7 |
| 12 | Neustadt/Nord | Innenstadt | 49 | 14,2 |
| 13 | Zollstock | Rodenkirchen | 49 | 9,7 |
| 14 | Müngersdorf | Lindenthal | 45 | 8,9 |
| 15 | Humboldt/Gremberg | Kalk | 45 | 15,8 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 420 | 19,3 % | 25,6 |
| Ehrenfeld | 355 | 16,3 % | 14,7 |
| Mülheim | 298 | 13,7 % | 5,7 |
| Nippes | 289 | 13,3 % | 9,2 |
| Lindenthal | 274 | 12,6 % | 6,6 |
| Kalk | 200 | 9,2 % | 5,3 |
| Rodenkirchen | 176 | 8,1 % | 3,2 |
| Porz | 113 | 5,2 % | 1,4 |
| Chorweiler | 48 | 2,2 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/1e75429be5c681845615c0473807b6bd81868e79/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **13–14 Uhr** (272 Fahrten). Ø Strecke heute: **1.550 m** Luftlinie, Ø Geschwindigkeit: **7,5 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 13 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 138 | 269,8 | 1.628 | 1.812 | 6,9 | 7,2 |
| 01–02 Uhr | 94 | 184,1 | 1.585 | 1.933 | 7,4 | 7,6 |
| 02–03 Uhr | 78 | 119,1 | 2.097 | 2.048 | 3,6 | 6,9 |
| 03–04 Uhr | 60 | 87,8 | 1.834 | 1.978 | 5,3 | 7,3 |
| 04–05 Uhr | 44 | 70,3 | 1.554 | 1.868 | 9,1 | 7,3 |
| 05–06 Uhr | 43 | 85,6 | 1.778 | 1.665 | 8,9 | 6,7 |
| 06–07 Uhr | 30 | 187,8 | 1.406 | 1.484 | 7,8 | 6,9 |
| 07–08 Uhr | 52 | 472,7 | 1.445 | 1.590 | 9,5 | 8,1 |
| 08–09 Uhr | 59 | 576,9 | 1.669 | 1.633 | 9,5 | 7,1 |
| 09–10 Uhr | 83 | 586,9 | 1.331 | 1.604 | 8,7 | 7,6 |
| 10–11 Uhr | 126 | 514,6 | 1.659 | 1.549 | 8,7 | 7,2 |
| 11–12 Uhr | 164 | 648,7 | 1.630 | 1.509 | 8,0 | 6,7 |
| 12–13 Uhr | 214 | 749,2 | 1.596 | 1.477 | 8,6 | 6,9 |
| 13–14 Uhr | 272 | 874,3 | 1.453 | 1.489 | 7,9 | 6,6 |
| 14–15 Uhr | 250 | 813,2 | 1.420 | 1.548 | 8,7 | 6,7 |
| 15–16 Uhr | 222 | 912,3 | 1.544 | 1.565 | 7,8 | 6,5 |
| 16–17 Uhr | 169 | 982,4 | 1.309 | 1.617 | 8,2 | 6,5 |
| 17–18 Uhr | 0 | 1.042,5 | – | 1.681 | – | 6,3 |
| 18–19 Uhr | 0 | 960,5 | – | 1.618 | – | 6,7 |
| 19–20 Uhr | 0 | 817,2 | – | 1.564 | – | 6,2 |
| 20–21 Uhr | 0 | 662,4 | – | 1.601 | – | 6,5 |
| 21–22 Uhr | 0 | 532,5 | – | 1.603 | – | 6,7 |
| 22–23 Uhr | 0 | 453,3 | – | 1.671 | – | 7,0 |
| 23–24 Uhr | 0 | 353,1 | – | 1.683 | – | 6,7 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/1e75429be5c681845615c0473807b6bd81868e79/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Altstadt/Nord ↔ Neustadt/Nord | 4559 | 1,1 |
| 2 | Lindenthal ↔ Neustadt/Süd | 4211 | 1,5 |
| 3 | Lindenthal ↔ Sülz | 4128 | 1,2 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 4044 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 3692 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 3321 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 3084 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 2811 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 2652 | 1,7 |
| 10 | Ehrenfeld ↔ Lindenthal | 2491 | 2,2 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225010` | Klettenberg | 13,4 Tage |
| 2 | `29852` | Bickendorf | 13,4 Tage |
| 3 | `220028` | Aldi Flittard | 13,4 Tage |
| 4 | `220996` | (H) Humboldtstr | 13,4 Tage |
| 5 | `223953` | Teufelsbergstraße/Kallbergstraße | 13,4 Tage |
| 6 | `221024` | Merkenich | 13,4 Tage |
| 7 | `224848` | Teufelsbergstraße/Kallbergstraße | 13,4 Tage |
| 8 | `224845` | Bhf Stümpen - KVB | 13,4 Tage |
| 9 | `220190` | Birkenweg (H) | 13,4 Tage |
| 10 | `221245` | Teufelsbergstraße/Kallbergstraße | 13,4 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/1e75429be5c681845615c0473807b6bd81868e79/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Fr 25.12. | 2.098 | 3.250,9 | 14 | 2.262 | 207 |
| Do 24.12. | 4.483 | 6.446,4 | 154 | 2.275 | 292 |
| Mi 23.12. | 9.661 | 14.622,2 | 142 | 2.231 | 291 |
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
