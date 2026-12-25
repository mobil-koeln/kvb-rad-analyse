# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-25.%20Dezember%202026%2C%2013%3A43%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 25. Dezember 2026, 13:43 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.245-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.245"> <img src="https://img.shields.io/badge/Fahrten%20heute-1.326-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 1.326"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/b1b39fadadfffeb10b8a711334f69b64fcdf7bf4/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.245 |
| … davon an einer Station | 778 |
| … davon frei im Stadtgebiet abgestellt | 1.467 |
| … davon außerhalb der Kölner Stadtgrenze | 43 |
| Fahrten heute | 1.326 |
| Bewegte Räder heute | 728 |
| Gefahrene Strecke heute (Luftlinie) | 2.116,3 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.596 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,2 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,7 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 168.765 |
| Abrufe des Live-Feeds | 3.859 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/b1b39fadadfffeb10b8a711334f69b64fcdf7bf4/docs/images/top-raeder.svg" width="800"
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
| 1 | `221851` | 6 | 15,0 | 4,2 |
| 2 | `222091` | 5 | 13,5 | 3,9 |
| 3 | `224689` | 6 | 13,3 | 4,0 |
| 4 | `222053` | 5 | 12,6 | 5,1 |
| 5 | `221553` | 3 | 12,3 | 4,6 |
| 6 | `222706` | 4 | 11,9 | 5,5 |
| 7 | `225014` | 6 | 11,9 | 3,0 |
| 8 | `224644` | 4 | 11,7 | 3,7 |
| 9 | `224998` | 7 | 11,6 | 2,9 |
| 10 | `221479` | 5 | 11,3 | 2,9 |

</td>
<td valign="top">

<b>Diese Woche (KW 52)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221479` | 50 | 102,8 | 5,5 |
| 2 | `224411` | 63 | 94,9 | 5,4 |
| 3 | `224084` | 46 | 93,8 | 4,8 |
| 4 | `222227` | 38 | 87,8 | 7,0 |
| 5 | `224584` | 48 | 87,2 | 5,8 |
| 6 | `223638` | 50 | 86,4 | 6,0 |
| 7 | `223946` | 53 | 83,5 | 7,0 |
| 8 | `222359` | 47 | 83,1 | 8,1 |
| 9 | `220213` | 44 | 83,1 | 4,8 |
| 10 | `222660` | 43 | 82,2 | 5,5 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221479` | 147 | 259,3 | 5,5 |
| 2 | `225082` | 142 | 249,4 | 7,0 |
| 3 | `222641` | 144 | 248,2 | 6,5 |
| 4 | `220213` | 136 | 245,4 | 6,8 |
| 5 | `224249` | 146 | 237,1 | 5,7 |
| 6 | `221671` | 144 | 235,1 | 5,1 |
| 7 | `222800` | 121 | 234,2 | 6,2 |
| 8 | `224084` | 124 | 232,6 | 5,2 |
| 9 | `222712` | 135 | 231,8 | 8,4 |
| 10 | `222126` | 131 | 231,8 | 5,3 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221479` | 147 | 259,3 | 5,5 |
| 2 | `225082` | 142 | 249,4 | 7,0 |
| 3 | `222641` | 144 | 248,2 | 6,5 |
| 4 | `220213` | 136 | 245,4 | 6,8 |
| 5 | `224249` | 146 | 237,1 | 5,7 |
| 6 | `221671` | 144 | 235,1 | 5,1 |
| 7 | `222800` | 121 | 234,2 | 6,2 |
| 8 | `224084` | 124 | 232,6 | 5,2 |
| 9 | `222712` | 135 | 231,8 | 8,4 |
| 10 | `222126` | 131 | 231,8 | 5,3 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/b1b39fadadfffeb10b8a711334f69b64fcdf7bf4/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/b1b39fadadfffeb10b8a711334f69b64fcdf7bf4/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/b1b39fadadfffeb10b8a711334f69b64fcdf7bf4/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 206 | 83,5 |
| 2 | Mülheim | Mülheim | 131 | 18,3 |
| 3 | Ehrenfeld | Ehrenfeld | 127 | 33,6 |
| 4 | Niehl | Nippes | 101 | 8,4 |
| 5 | Deutz | Innenstadt | 84 | 15,8 |
| 6 | Ossendorf | Ehrenfeld | 81 | 11,9 |
| 7 | Neuehrenfeld | Ehrenfeld | 72 | 28,4 |
| 8 | Poll | Porz | 68 | 13,1 |
| 9 | Zollstock | Rodenkirchen | 66 | 13,1 |
| 10 | Sülz | Lindenthal | 62 | 12,0 |
| 11 | Kalk | Kalk | 61 | 21,0 |
| 12 | Bickendorf | Ehrenfeld | 52 | 22,5 |
| 13 | Humboldt/Gremberg | Kalk | 51 | 17,9 |
| 14 | Bilderstöckchen | Nippes | 50 | 13,4 |
| 15 | Nippes | Nippes | 49 | 16,3 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 398 | 18,1 % | 24,3 |
| Ehrenfeld | 370 | 16,8 % | 15,4 |
| Nippes | 296 | 13,4 % | 9,4 |
| Mülheim | 290 | 13,2 % | 5,5 |
| Lindenthal | 275 | 12,5 % | 6,6 |
| Kalk | 213 | 9,7 % | 5,6 |
| Rodenkirchen | 202 | 9,2 % | 3,7 |
| Porz | 112 | 5,1 % | 1,4 |
| Chorweiler | 45 | 2,0 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/b1b39fadadfffeb10b8a711334f69b64fcdf7bf4/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **12–13 Uhr** (211 Fahrten). Ø Strecke heute: **1.596 m** Luftlinie, Ø Geschwindigkeit: **8,2 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 13 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 138 | 269,8 | 1.628 | 1.812 | 6,9 | 7,2 |
| 01–02 Uhr | 94 | 184,1 | 1.585 | 1.933 | 7,4 | 7,6 |
| 02–03 Uhr | 76 | 119,1 | 2.121 | 2.048 | 8,4 | 6,9 |
| 03–04 Uhr | 60 | 87,8 | 1.834 | 1.978 | 5,3 | 7,3 |
| 04–05 Uhr | 44 | 70,3 | 1.554 | 1.868 | 9,1 | 7,3 |
| 05–06 Uhr | 43 | 85,6 | 1.778 | 1.665 | 8,9 | 6,7 |
| 06–07 Uhr | 30 | 187,8 | 1.406 | 1.484 | 7,8 | 6,9 |
| 07–08 Uhr | 52 | 472,7 | 1.445 | 1.590 | 9,5 | 8,1 |
| 08–09 Uhr | 59 | 576,9 | 1.669 | 1.633 | 9,5 | 7,1 |
| 09–10 Uhr | 83 | 586,9 | 1.331 | 1.604 | 8,7 | 7,6 |
| 10–11 Uhr | 126 | 514,6 | 1.659 | 1.549 | 8,7 | 7,2 |
| 11–12 Uhr | 164 | 648,7 | 1.630 | 1.509 | 8,0 | 6,7 |
| 12–13 Uhr | 211 | 749,2 | 1.611 | 1.477 | 9,5 | 6,9 |
| 13–14 Uhr | 146 | 874,3 | 1.261 | 1.489 | 9,4 | 6,6 |
| 14–15 Uhr | 0 | 813,2 | – | 1.548 | – | 6,7 |
| 15–16 Uhr | 0 | 912,3 | – | 1.565 | – | 6,5 |
| 16–17 Uhr | 0 | 982,4 | – | 1.617 | – | 6,5 |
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/b1b39fadadfffeb10b8a711334f69b64fcdf7bf4/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Altstadt/Nord ↔ Neustadt/Nord | 4540 | 1,1 |
| 2 | Lindenthal ↔ Neustadt/Süd | 4206 | 1,5 |
| 3 | Lindenthal ↔ Sülz | 4116 | 1,2 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 4036 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 3680 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 3293 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 3072 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 2803 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 2648 | 1,7 |
| 10 | Ehrenfeld ↔ Lindenthal | 2481 | 2,2 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225092` | Teufelsbergstraße/Kallbergstraße | 13,3 Tage |
| 2 | `220592` | Immendorf | 13,3 Tage |
| 3 | `29852` | Bickendorf | 13,3 Tage |
| 4 | `220625` | Bensberger Marktweg / Penningsfelder Weg | 13,3 Tage |
| 5 | `220028` | Aldi Flittard | 13,3 Tage |
| 6 | `220746` | Bensberger Marktweg / Penningsfelder Weg | 13,3 Tage |
| 7 | `220687` | Waldbadviertel 3 (R) | 13,3 Tage |
| 8 | `220956` | Birkenweg (H) | 13,3 Tage |
| 9 | `220528` | Vingst | 13,3 Tage |
| 10 | `220996` | (H) Humboldtstr | 13,3 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/b1b39fadadfffeb10b8a711334f69b64fcdf7bf4/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Fr 25.12. | 1.326 | 2.116,3 | 8 | 2.270 | 167 |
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
