# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-23.%20Dezember%202026%2C%2023%3A25%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 23. Dezember 2026, 23:25 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.219-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.219"> <img src="https://img.shields.io/badge/Fahrten%20heute-9.418-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 9.418"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/b7e9630eeec3265b228afa34690855cec657377e/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.219 |
| … davon an einer Station | 713 |
| … davon frei im Stadtgebiet abgestellt | 1.506 |
| … davon außerhalb der Kölner Stadtgrenze | 47 |
| Fahrten heute | 9.418 |
| Bewegte Räder heute | 1.627 |
| Gefahrene Strecke heute (Luftlinie) | 14.201,2 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.508 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,0 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,7 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 162.713 |
| Abrufe des Live-Feeds | 3.394 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/b7e9630eeec3265b228afa34690855cec657377e/docs/images/top-raeder.svg" width="800"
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
| 1 | `222811` | 16 | 32,7 | 4,7 |
| 2 | `223853` | 21 | 29,8 | 3,0 |
| 3 | `221479` | 18 | 28,7 | 3,6 |
| 4 | `223102` | 16 | 28,5 | 4,1 |
| 5 | `222267` | 15 | 28,2 | 3,3 |
| 6 | `224915` | 19 | 27,8 | 3,7 |
| 7 | `220215` | 17 | 27,4 | 5,9 |
| 8 | `223881` | 15 | 27,3 | 4,7 |
| 9 | `223351` | 10 | 27,3 | 6,9 |
| 10 | `221460` | 15 | 26,8 | 4,3 |

</td>
<td valign="top">

<b>Diese Woche (KW 52)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223638` | 49 | 84,4 | 6,0 |
| 2 | `224084` | 38 | 82,5 | 4,8 |
| 3 | `221479` | 39 | 82,5 | 5,5 |
| 4 | `220213` | 43 | 82,5 | 4,8 |
| 5 | `224411` | 51 | 78,2 | 4,2 |
| 6 | `224982` | 35 | 75,4 | 6,9 |
| 7 | `223461` | 43 | 75,2 | 5,3 |
| 8 | `224584` | 41 | 75,1 | 5,8 |
| 9 | `224835` | 38 | 74,6 | 4,7 |
| 10 | `223621` | 41 | 74,2 | 5,1 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220213` | 135 | 244,8 | 6,8 |
| 2 | `225082` | 139 | 242,9 | 7,0 |
| 3 | `222641` | 138 | 240,6 | 6,5 |
| 4 | `221479` | 136 | 239,1 | 5,5 |
| 5 | `222800` | 118 | 230,1 | 6,2 |
| 6 | `222712` | 131 | 228,2 | 8,4 |
| 7 | `221671` | 137 | 226,9 | 5,1 |
| 8 | `224249` | 138 | 226,8 | 5,7 |
| 9 | `223943` | 131 | 226,8 | 6,6 |
| 10 | `224120` | 130 | 224,6 | 5,3 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220213` | 135 | 244,8 | 6,8 |
| 2 | `225082` | 139 | 242,9 | 7,0 |
| 3 | `222641` | 138 | 240,6 | 6,5 |
| 4 | `221479` | 136 | 239,1 | 5,5 |
| 5 | `222800` | 118 | 230,1 | 6,2 |
| 6 | `222712` | 131 | 228,2 | 8,4 |
| 7 | `221671` | 137 | 226,9 | 5,1 |
| 8 | `224249` | 138 | 226,8 | 5,7 |
| 9 | `223943` | 131 | 226,8 | 6,6 |
| 10 | `224120` | 130 | 224,6 | 5,3 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/b7e9630eeec3265b228afa34690855cec657377e/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/b7e9630eeec3265b228afa34690855cec657377e/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/b7e9630eeec3265b228afa34690855cec657377e/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 192 | 77,8 |
| 2 | Mülheim | Mülheim | 126 | 17,6 |
| 3 | Ehrenfeld | Ehrenfeld | 104 | 27,5 |
| 4 | Niehl | Nippes | 97 | 8,1 |
| 5 | Deutz | Innenstadt | 85 | 16,0 |
| 6 | Neustadt/Nord | Innenstadt | 80 | 23,1 |
| 7 | Neustadt/Süd | Innenstadt | 79 | 27,6 |
| 8 | Ossendorf | Ehrenfeld | 76 | 11,2 |
| 9 | Poll | Porz | 71 | 13,7 |
| 10 | Kalk | Kalk | 71 | 24,4 |
| 11 | Altstadt/Süd | Innenstadt | 62 | 26,8 |
| 12 | Müngersdorf | Lindenthal | 58 | 11,4 |
| 13 | Bickendorf | Ehrenfeld | 55 | 23,8 |
| 14 | Zollstock | Rodenkirchen | 54 | 10,7 |
| 15 | Nippes | Nippes | 53 | 17,7 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 498 | 22,9 % | 30,4 |
| Ehrenfeld | 322 | 14,8 % | 13,4 |
| Mülheim | 281 | 12,9 % | 5,3 |
| Nippes | 263 | 12,1 % | 8,3 |
| Lindenthal | 246 | 11,3 % | 5,9 |
| Kalk | 231 | 10,6 % | 6,1 |
| Rodenkirchen | 171 | 7,9 % | 3,1 |
| Porz | 116 | 5,3 % | 1,5 |
| Chorweiler | 44 | 2,0 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/b7e9630eeec3265b228afa34690855cec657377e/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **12–13 Uhr** (715 Fahrten). Ø Strecke heute: **1.508 m** Luftlinie, Ø Geschwindigkeit: **7,0 km/h**.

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
| 08–09 Uhr | 399 | 635,3 | 1.550 | 1.647 | 5,9 | 7,3 |
| 09–10 Uhr | 452 | 635,3 | 1.542 | 1.616 | 7,8 | 7,6 |
| 10–11 Uhr | 533 | 541,1 | 1.491 | 1.564 | 7,3 | 7,2 |
| 11–12 Uhr | 666 | 669,9 | 1.408 | 1.535 | 6,4 | 6,8 |
| 12–13 Uhr | 715 | 778,5 | 1.361 | 1.500 | 6,4 | 7,0 |
| 13–14 Uhr | 690 | 926,5 | 1.363 | 1.510 | 6,3 | 6,6 |
| 14–15 Uhr | 555 | 883,5 | 1.372 | 1.561 | 6,0 | 6,8 |
| 15–16 Uhr | 550 | 1.000,6 | 1.295 | 1.578 | 6,9 | 6,5 |
| 16–17 Uhr | 692 | 1.073,6 | 1.593 | 1.620 | 7,1 | 6,4 |
| 17–18 Uhr | 682 | 1.150,7 | 1.541 | 1.691 | 6,5 | 6,3 |
| 18–19 Uhr | 619 | 1.066,1 | 1.464 | 1.628 | 7,2 | 6,6 |
| 19–20 Uhr | 480 | 911,0 | 1.358 | 1.576 | 7,4 | 6,3 |
| 20–21 Uhr | 463 | 728,9 | 1.770 | 1.596 | 8,5 | 6,6 |
| 21–22 Uhr | 374 | 585,2 | 1.389 | 1.616 | 7,9 | 6,7 |
| 22–23 Uhr | 295 | 498,4 | 1.368 | 1.689 | 8,3 | 6,9 |
| 23–24 Uhr | 50 | 379,3 | 1.160 | 1.693 | 11,1 | 6,6 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/b7e9630eeec3265b228afa34690855cec657377e/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Altstadt/Nord ↔ Neustadt/Nord | 4376 | 1,1 |
| 2 | Lindenthal ↔ Neustadt/Süd | 4126 | 1,5 |
| 3 | Lindenthal ↔ Sülz | 3999 | 1,2 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 3935 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 3589 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 3136 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 2982 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 2745 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 2584 | 1,7 |
| 10 | Ehrenfeld ↔ Lindenthal | 2427 | 2,2 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `29852` | Bickendorf | 11,7 Tage |
| 2 | `223277` | Bhf Stümpen - KVB | 11,7 Tage |
| 3 | `225035` | (H) Humboldtstr | 11,7 Tage |
| 4 | `223390` | Waldbadviertel 3 (R) | 11,7 Tage |
| 5 | `223391` | außerhalb Kölns | 11,7 Tage |
| 6 | `224538` | Longericher Str/Hansenstraße | 11,7 Tage |
| 7 | `223953` | Teufelsbergstraße/Kallbergstraße | 11,7 Tage |
| 8 | `222496` | außerhalb Kölns | 11,7 Tage |
| 9 | `221024` | Merkenich | 11,7 Tage |
| 10 | `224554` | Bhf Stümpen - KVB | 11,7 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/b7e9630eeec3265b228afa34690855cec657377e/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Mi 23.12. | 9.418 | 14.201,2 | 141 | 2.231 | 285 |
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
