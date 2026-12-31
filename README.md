# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-31.%20Dezember%202026%2C%2015%3A40%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 31. Dezember 2026, 15:40 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.175-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.175"> <img src="https://img.shields.io/badge/Fahrten%20heute-4.208-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 4.208"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/7c03d30f3d9c31577c7f05dec3a0bc4bfa802e6e/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.175 |
| … davon an einer Station | 756 |
| … davon frei im Stadtgebiet abgestellt | 1.419 |
| … davon außerhalb der Kölner Stadtgrenze | 48 |
| Fahrten heute | 4.208 |
| Bewegte Räder heute | 1.236 |
| Gefahrene Strecke heute (Luftlinie) | 5.896,5 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.401 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,2 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,9 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 209.017 |
| Abrufe des Live-Feeds | 5.632 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/7c03d30f3d9c31577c7f05dec3a0bc4bfa802e6e/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Do, 31. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222540` | 12 | 23,6 | 4,7 |
| 2 | `225013` | 6 | 20,8 | 6,9 |
| 3 | `223943` | 10 | 18,3 | 3,3 |
| 4 | `222987` | 9 | 17,7 | 4,6 |
| 5 | `221090` | 4 | 17,4 | 10,4 |
| 6 | `224601` | 12 | 17,0 | 4,3 |
| 7 | `223170` | 9 | 16,5 | 3,9 |
| 8 | `221487` | 14 | 16,3 | 3,3 |
| 9 | `222241` | 9 | 16,0 | 4,1 |
| 10 | `221220` | 9 | 15,4 | 4,3 |

</td>
<td valign="top">

<b>Diese Woche (KW 53)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223502` | 41 | 79,9 | 4,4 |
| 2 | `223357` | 34 | 67,0 | 7,8 |
| 3 | `220056` | 36 | 66,7 | 4,4 |
| 4 | `225088` | 39 | 64,2 | 4,3 |
| 5 | `222701` | 30 | 63,2 | 6,8 |
| 6 | `223813` | 40 | 63,1 | 6,7 |
| 7 | `223001` | 43 | 62,7 | 3,7 |
| 8 | `221378` | 38 | 61,9 | 4,6 |
| 9 | `223614` | 32 | 61,3 | 5,5 |
| 10 | `224372` | 36 | 61,3 | 4,0 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222225` | 179 | 297,2 | 6,4 |
| 2 | `224120` | 179 | 296,2 | 5,3 |
| 3 | `221899` | 167 | 289,4 | 7,9 |
| 4 | `222126` | 167 | 285,5 | 5,8 |
| 5 | `221705` | 164 | 281,5 | 6,8 |
| 6 | `221479` | 160 | 280,4 | 5,5 |
| 7 | `225082` | 160 | 278,4 | 7,0 |
| 8 | `220542` | 162 | 277,0 | 6,7 |
| 9 | `223943` | 168 | 276,8 | 6,6 |
| 10 | `223351` | 176 | 275,2 | 6,9 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222225` | 179 | 297,2 | 6,4 |
| 2 | `224120` | 179 | 296,2 | 5,3 |
| 3 | `221899` | 167 | 289,4 | 7,9 |
| 4 | `222126` | 167 | 285,5 | 5,8 |
| 5 | `221705` | 164 | 281,5 | 6,8 |
| 6 | `221479` | 160 | 280,4 | 5,5 |
| 7 | `225082` | 160 | 278,4 | 7,0 |
| 8 | `220542` | 162 | 277,0 | 6,7 |
| 9 | `223943` | 168 | 276,8 | 6,6 |
| 10 | `223351` | 176 | 275,2 | 6,9 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/7c03d30f3d9c31577c7f05dec3a0bc4bfa802e6e/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/7c03d30f3d9c31577c7f05dec3a0bc4bfa802e6e/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/7c03d30f3d9c31577c7f05dec3a0bc4bfa802e6e/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 9 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 148 | 60,0 |
| 2 | Mülheim | Mülheim | 117 | 16,3 |
| 3 | Deutz | Innenstadt | 109 | 20,6 |
| 4 | Ehrenfeld | Ehrenfeld | 96 | 25,4 |
| 5 | Niehl | Nippes | 96 | 8,0 |
| 6 | Poll | Porz | 71 | 13,7 |
| 7 | Nippes | Nippes | 70 | 23,3 |
| 8 | Ossendorf | Ehrenfeld | 66 | 9,7 |
| 9 | Neustadt/Süd | Innenstadt | 62 | 21,7 |
| 10 | Müngersdorf | Lindenthal | 59 | 11,6 |
| 11 | Sülz | Lindenthal | 58 | 11,2 |
| 12 | Neuehrenfeld | Ehrenfeld | 57 | 22,5 |
| 13 | Braunsfeld | Lindenthal | 57 | 33,4 |
| 14 | Zollstock | Rodenkirchen | 53 | 10,5 |
| 15 | Neustadt/Nord | Innenstadt | 51 | 14,7 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 419 | 19,7 % | 25,5 |
| Lindenthal | 316 | 14,9 % | 7,6 |
| Nippes | 314 | 14,8 % | 9,9 |
| Ehrenfeld | 295 | 13,9 % | 12,3 |
| Mülheim | 291 | 13,7 % | 5,5 |
| Rodenkirchen | 170 | 8,0 % | 3,1 |
| Kalk | 170 | 8,0 % | 4,5 |
| Porz | 119 | 5,6 % | 1,5 |
| Chorweiler | 33 | 1,6 % | 0,5 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/7c03d30f3d9c31577c7f05dec3a0bc4bfa802e6e/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **12–13 Uhr** (684 Fahrten). Ø Strecke heute: **1.401 m** Luftlinie, Ø Geschwindigkeit: **7,2 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 19 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 170 | 234,2 | 1.509 | 1.792 | 8,9 | 7,1 |
| 01–02 Uhr | 123 | 159,0 | 1.953 | 1.921 | 8,3 | 7,4 |
| 02–03 Uhr | 109 | 107,8 | 2.193 | 2.079 | 9,5 | 6,8 |
| 03–04 Uhr | 46 | 78,1 | 2.237 | 2.026 | 8,5 | 7,2 |
| 04–05 Uhr | 48 | 62,2 | 1.913 | 1.845 | 9,2 | 7,2 |
| 05–06 Uhr | 54 | 76,4 | 1.672 | 1.645 | 10,5 | 6,8 |
| 06–07 Uhr | 52 | 149,3 | 1.424 | 1.493 | 4,5 | 6,7 |
| 07–08 Uhr | 88 | 360,5 | 1.332 | 1.579 | 6,8 | 8,0 |
| 08–09 Uhr | 112 | 445,1 | 1.284 | 1.624 | 9,0 | 7,3 |
| 09–10 Uhr | 221 | 467,2 | 1.290 | 1.583 | 7,7 | 7,5 |
| 10–11 Uhr | 395 | 434,0 | 1.399 | 1.547 | 7,2 | 7,2 |
| 11–12 Uhr | 541 | 546,7 | 1.318 | 1.511 | 6,9 | 6,8 |
| 12–13 Uhr | 684 | 632,2 | 1.346 | 1.478 | 6,6 | 6,9 |
| 13–14 Uhr | 652 | 724,4 | 1.348 | 1.486 | 6,4 | 6,6 |
| 14–15 Uhr | 635 | 699,5 | 1.347 | 1.536 | 7,1 | 6,6 |
| 15–16 Uhr | 278 | 765,9 | 1.207 | 1.561 | 8,4 | 6,5 |
| 16–17 Uhr | 0 | 828,2 | – | 1.590 | – | 6,5 |
| 17–18 Uhr | 0 | 863,4 | – | 1.645 | – | 6,4 |
| 18–19 Uhr | 0 | 803,8 | – | 1.591 | – | 6,6 |
| 19–20 Uhr | 0 | 687,9 | – | 1.547 | – | 6,3 |
| 20–21 Uhr | 0 | 556,1 | – | 1.583 | – | 6,6 |
| 21–22 Uhr | 0 | 450,2 | – | 1.588 | – | 6,8 |
| 22–23 Uhr | 0 | 385,8 | – | 1.656 | – | 6,9 |
| 23–24 Uhr | 0 | 307,5 | – | 1.689 | – | 6,8 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/7c03d30f3d9c31577c7f05dec3a0bc4bfa802e6e/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Altstadt/Nord ↔ Neustadt/Nord | 5721 | 1,1 |
| 2 | Altstadt/Süd ↔ Neustadt/Süd | 4880 | 1,1 |
| 3 | Lindenthal ↔ Sülz | 4838 | 1,2 |
| 4 | Lindenthal ↔ Neustadt/Süd | 4773 | 1,6 |
| 5 | Neustadt/Süd ↔ Sülz | 4507 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 4289 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 3873 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 3516 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 3229 | 1,7 |
| 10 | Altstadt/Nord ↔ Neustadt/Süd | 2926 | 1,8 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `220028` | Aldi Flittard | 19,3 Tage |
| 2 | `29852` | Bickendorf | 19,3 Tage |
| 3 | `221505` | (H) Merkenich Mitte (R) | 19,3 Tage |
| 4 | `220690` | Birkenweg (H) | 19,3 Tage |
| 5 | `221382` | Anna-Lindh-Str. | 19,3 Tage |
| 6 | `221415` | (H) Auguste-Kowalski-Str. | 19,3 Tage |
| 7 | `224538` | Longericher Str/Hansenstraße | 19,3 Tage |
| 8 | `224597` | außerhalb Kölns | 19,3 Tage |
| 9 | `220705` | Bhf Stümpen - KVB | 19,3 Tage |
| 10 | `220749` | Zollstock | 19,3 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/7c03d30f3d9c31577c7f05dec3a0bc4bfa802e6e/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Do 31.12. | 4.208 | 5.896,5 | 76 | 2.229 | 190 |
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
| Sa 19.12. | 12.631 | 20.274,4 | 90 | 2.242 | 294 |
| Fr 18.12. | 16.803 | 26.846,2 | 99 | 2.271 | 291 |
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
