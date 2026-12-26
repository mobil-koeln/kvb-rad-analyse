# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-26.%20Dezember%202026%2C%2012%3A40%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 26. Dezember 2026, 12:40 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.182-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.182"> <img src="https://img.shields.io/badge/Fahrten%20heute-1.208-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 1.208"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/3cd3223ac0d015969cee123dab885c7586a06992/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.182 |
| … davon an einer Station | 727 |
| … davon frei im Stadtgebiet abgestellt | 1.455 |
| … davon außerhalb der Kölner Stadtgrenze | 43 |
| Fahrten heute | 1.208 |
| Bewegte Räder heute | 699 |
| Gefahrene Strecke heute (Luftlinie) | 1.920,6 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.590 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,2 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,6 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 171.991 |
| Abrufe des Live-Feeds | 4.138 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/3cd3223ac0d015969cee123dab885c7586a06992/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Sa, 26. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220504` | 5 | 13,4 | 3,1 |
| 2 | `222012` | 7 | 13,3 | 2,7 |
| 3 | `224977` | 4 | 13,1 | 5,2 |
| 4 | `221223` | 4 | 11,3 | 4,6 |
| 5 | `224724` | 5 | 11,3 | 3,7 |
| 6 | `223614` | 4 | 11,0 | 5,6 |
| 7 | `224464` | 5 | 10,7 | 3,5 |
| 8 | `220696` | 6 | 10,6 | 3,4 |
| 9 | `224478` | 5 | 10,2 | 3,4 |
| 10 | `224892` | 4 | 9,9 | 5,9 |

</td>
<td valign="top">

<b>Diese Woche (KW 52)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221479` | 53 | 106,7 | 5,5 |
| 2 | `224084` | 50 | 97,8 | 4,8 |
| 3 | `224411` | 66 | 96,6 | 5,4 |
| 4 | `222227` | 43 | 96,5 | 7,0 |
| 5 | `224584` | 52 | 94,2 | 5,8 |
| 6 | `220971` | 56 | 92,7 | 4,4 |
| 7 | `223351` | 50 | 91,0 | 6,9 |
| 8 | `224502` | 57 | 88,5 | 4,4 |
| 9 | `223946` | 56 | 87,6 | 7,0 |
| 10 | `221765` | 49 | 87,3 | 4,2 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221479` | 150 | 263,2 | 5,5 |
| 2 | `222641` | 148 | 254,1 | 6,5 |
| 3 | `225082` | 143 | 254,0 | 7,0 |
| 4 | `220213` | 137 | 246,1 | 6,8 |
| 5 | `221671` | 149 | 242,7 | 5,1 |
| 6 | `222800` | 124 | 241,3 | 6,2 |
| 7 | `223351` | 140 | 238,1 | 6,9 |
| 8 | `224249` | 146 | 237,1 | 5,7 |
| 9 | `222126` | 135 | 236,7 | 5,3 |
| 10 | `223943` | 140 | 236,6 | 6,6 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221479` | 150 | 263,2 | 5,5 |
| 2 | `222641` | 148 | 254,1 | 6,5 |
| 3 | `225082` | 143 | 254,0 | 7,0 |
| 4 | `220213` | 137 | 246,1 | 6,8 |
| 5 | `221671` | 149 | 242,7 | 5,1 |
| 6 | `222800` | 124 | 241,3 | 6,2 |
| 7 | `223351` | 140 | 238,1 | 6,9 |
| 8 | `224249` | 146 | 237,1 | 5,7 |
| 9 | `222126` | 135 | 236,7 | 5,3 |
| 10 | `223943` | 140 | 236,6 | 6,6 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/3cd3223ac0d015969cee123dab885c7586a06992/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/3cd3223ac0d015969cee123dab885c7586a06992/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/3cd3223ac0d015969cee123dab885c7586a06992/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 208 | 84,3 |
| 2 | Mülheim | Mülheim | 136 | 19,0 |
| 3 | Niehl | Nippes | 102 | 8,5 |
| 4 | Ehrenfeld | Ehrenfeld | 95 | 25,1 |
| 5 | Deutz | Innenstadt | 87 | 16,4 |
| 6 | Ossendorf | Ehrenfeld | 83 | 12,2 |
| 7 | Kalk | Kalk | 70 | 24,1 |
| 8 | Neustadt/Nord | Innenstadt | 63 | 18,2 |
| 9 | Poll | Porz | 63 | 12,2 |
| 10 | Neuehrenfeld | Ehrenfeld | 60 | 23,7 |
| 11 | Sülz | Lindenthal | 58 | 11,2 |
| 12 | Bickendorf | Ehrenfeld | 50 | 21,7 |
| 13 | Lindenthal | Lindenthal | 48 | 6,3 |
| 14 | Altstadt/Süd | Innenstadt | 48 | 20,7 |
| 15 | Nippes | Nippes | 47 | 15,7 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 449 | 21,0 % | 27,4 |
| Ehrenfeld | 324 | 15,2 % | 13,5 |
| Mülheim | 304 | 14,2 % | 5,8 |
| Nippes | 279 | 13,0 % | 8,8 |
| Lindenthal | 257 | 12,0 % | 6,2 |
| Kalk | 204 | 9,5 % | 5,4 |
| Rodenkirchen | 169 | 7,9 % | 3,1 |
| Porz | 105 | 4,9 % | 1,3 |
| Chorweiler | 47 | 2,2 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/3cd3223ac0d015969cee123dab885c7586a06992/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **11–12 Uhr** (226 Fahrten). Ø Strecke heute: **1.590 m** Luftlinie, Ø Geschwindigkeit: **8,2 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 14 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 97 | 259,7 | 1.577 | 1.805 | 9,5 | 7,2 |
| 01–02 Uhr | 87 | 177,2 | 1.463 | 1.919 | 4,0 | 7,6 |
| 02–03 Uhr | 60 | 115,9 | 1.694 | 2.050 | 8,8 | 6,6 |
| 03–04 Uhr | 44 | 85,6 | 1.932 | 1.970 | 7,0 | 7,2 |
| 04–05 Uhr | 30 | 68,4 | 1.587 | 1.851 | 9,2 | 6,9 |
| 05–06 Uhr | 32 | 82,3 | 1.439 | 1.669 | 10,1 | 6,7 |
| 06–07 Uhr | 47 | 175,7 | 1.477 | 1.483 | 10,5 | 6,9 |
| 07–08 Uhr | 53 | 442,6 | 1.504 | 1.589 | 9,7 | 8,1 |
| 08–09 Uhr | 85 | 539,9 | 1.529 | 1.634 | 9,6 | 7,1 |
| 09–10 Uhr | 122 | 550,9 | 1.531 | 1.601 | 7,2 | 7,6 |
| 10–11 Uhr | 192 | 486,9 | 1.741 | 1.551 | 9,3 | 7,2 |
| 11–12 Uhr | 226 | 614,1 | 1.699 | 1.511 | 8,6 | 6,7 |
| 12–13 Uhr | 133 | 711,0 | 1.322 | 1.480 | 9,7 | 6,9 |
| 13–14 Uhr | 0 | 831,3 | – | 1.488 | – | 6,6 |
| 14–15 Uhr | 0 | 773,1 | – | 1.545 | – | 6,8 |
| 15–16 Uhr | 0 | 863,6 | – | 1.564 | – | 6,5 |
| 16–17 Uhr | 0 | 928,9 | – | 1.613 | – | 6,5 |
| 17–18 Uhr | 0 | 981,0 | – | 1.678 | – | 6,3 |
| 18–19 Uhr | 0 | 904,2 | – | 1.614 | – | 6,7 |
| 19–20 Uhr | 0 | 772,8 | – | 1.560 | – | 6,3 |
| 20–21 Uhr | 0 | 626,9 | – | 1.600 | – | 6,5 |
| 21–22 Uhr | 0 | 507,6 | – | 1.606 | – | 6,7 |
| 22–23 Uhr | 0 | 431,1 | – | 1.668 | – | 7,0 |
| 23–24 Uhr | 0 | 337,0 | – | 1.686 | – | 6,7 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/3cd3223ac0d015969cee123dab885c7586a06992/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Altstadt/Nord ↔ Neustadt/Nord | 4642 | 1,1 |
| 2 | Lindenthal ↔ Neustadt/Süd | 4252 | 1,5 |
| 3 | Lindenthal ↔ Sülz | 4157 | 1,2 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 4066 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 3736 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 3387 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 3127 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 2843 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 2678 | 1,7 |
| 10 | Ehrenfeld ↔ Lindenthal | 2523 | 2,2 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `29852` | Bickendorf | 14,2 Tage |
| 2 | `220028` | Aldi Flittard | 14,2 Tage |
| 3 | `221359` | Klinik Merheim | 14,2 Tage |
| 4 | `221382` | Anna-Lindh-Str. | 14,2 Tage |
| 5 | `221415` | (H) Auguste-Kowalski-Str. | 14,2 Tage |
| 6 | `220625` | Bensberger Marktweg / Penningsfelder Weg | 14,2 Tage |
| 7 | `220592` | Immendorf | 14,2 Tage |
| 8 | `223390` | Waldbadviertel 3 (R) | 14,2 Tage |
| 9 | `223349` | außerhalb Kölns | 14,2 Tage |
| 10 | `223602` | Bhf Stümpen - KVB | 14,2 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/3cd3223ac0d015969cee123dab885c7586a06992/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Sa 26.12. | 1.208 | 1.920,6 | 14 | 2.229 | 154 |
| Fr 25.12. | 3.344 | 5.166,6 | 22 | 2.251 | 292 |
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
