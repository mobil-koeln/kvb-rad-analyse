# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-30.%20Dezember%202026%2C%2014%3A43%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 30. Dezember 2026, 14:43 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.165-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.165"> <img src="https://img.shields.io/badge/Fahrten%20heute-3.620-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 3.620"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/be35a0b9c420d9579803b4a054c0feea745cbbb1/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.165 |
| … davon an einer Station | 746 |
| … davon frei im Stadtgebiet abgestellt | 1.419 |
| … davon außerhalb der Kölner Stadtgrenze | 50 |
| Fahrten heute | 3.620 |
| Bewegte Räder heute | 1.227 |
| Gefahrene Strecke heute (Luftlinie) | 5.596,6 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.546 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,8 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,9 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 201.430 |
| Abrufe des Live-Feeds | 5.329 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/be35a0b9c420d9579803b4a054c0feea745cbbb1/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Mi, 30. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220951` | 7 | 22,5 | 7,5 |
| 2 | `221023` | 11 | 20,3 | 4,1 |
| 3 | `220609` | 8 | 19,0 | 4,9 |
| 4 | `222475` | 8 | 18,0 | 5,4 |
| 5 | `220025` | 7 | 17,2 | 4,1 |
| 6 | `224077` | 4 | 16,7 | 6,0 |
| 7 | `224054` | 2 | 16,0 | 8,0 |
| 8 | `220088` | 3 | 15,6 | 7,2 |
| 9 | `224302` | 3 | 15,6 | 5,8 |
| 10 | `223605` | 8 | 15,2 | 3,7 |

</td>
<td valign="top">

<b>Diese Woche (KW 53)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224826` | 30 | 57,8 | 6,3 |
| 2 | `222258` | 28 | 57,8 | 5,8 |
| 3 | `223502` | 26 | 54,8 | 4,4 |
| 4 | `220056` | 26 | 54,5 | 4,4 |
| 5 | `223614` | 27 | 54,1 | 5,5 |
| 6 | `223443` | 29 | 53,5 | 4,9 |
| 7 | `222701` | 24 | 52,4 | 6,8 |
| 8 | `223001` | 34 | 52,2 | 3,7 |
| 9 | `223357` | 25 | 51,7 | 7,8 |
| 10 | `221633` | 28 | 51,6 | 5,0 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222225` | 172 | 288,2 | 6,4 |
| 2 | `224120` | 171 | 281,9 | 5,3 |
| 3 | `221479` | 160 | 280,4 | 5,5 |
| 4 | `221899` | 160 | 278,2 | 7,9 |
| 5 | `221993` | 158 | 273,9 | 5,7 |
| 6 | `225082` | 155 | 273,7 | 7,0 |
| 7 | `222126` | 156 | 272,8 | 5,8 |
| 8 | `223351` | 173 | 271,9 | 6,9 |
| 9 | `220542` | 159 | 269,9 | 6,7 |
| 10 | `224087` | 166 | 267,5 | 6,9 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222225` | 172 | 288,2 | 6,4 |
| 2 | `224120` | 171 | 281,9 | 5,3 |
| 3 | `221479` | 160 | 280,4 | 5,5 |
| 4 | `221899` | 160 | 278,2 | 7,9 |
| 5 | `221993` | 158 | 273,9 | 5,7 |
| 6 | `225082` | 155 | 273,7 | 7,0 |
| 7 | `222126` | 156 | 272,8 | 5,8 |
| 8 | `223351` | 173 | 271,9 | 6,9 |
| 9 | `220542` | 159 | 269,9 | 6,7 |
| 10 | `224087` | 166 | 267,5 | 6,9 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/be35a0b9c420d9579803b4a054c0feea745cbbb1/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/be35a0b9c420d9579803b4a054c0feea745cbbb1/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/be35a0b9c420d9579803b4a054c0feea745cbbb1/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 9 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Ehrenfeld | Ehrenfeld | 156 | 41,2 |
| 2 | Altstadt/Nord | Innenstadt | 123 | 49,8 |
| 3 | Deutz | Innenstadt | 111 | 20,9 |
| 4 | Mülheim | Mülheim | 108 | 15,1 |
| 5 | Neustadt/Nord | Innenstadt | 91 | 26,3 |
| 6 | Niehl | Nippes | 87 | 7,3 |
| 7 | Ossendorf | Ehrenfeld | 68 | 10,0 |
| 8 | Lindenthal | Lindenthal | 66 | 8,6 |
| 9 | Nippes | Nippes | 65 | 21,7 |
| 10 | Poll | Porz | 58 | 11,2 |
| 11 | Sülz | Lindenthal | 54 | 10,5 |
| 12 | Müngersdorf | Lindenthal | 52 | 10,3 |
| 13 | Kalk | Kalk | 50 | 17,2 |
| 14 | Neustadt/Süd | Innenstadt | 50 | 17,5 |
| 15 | Bilderstöckchen | Nippes | 48 | 12,8 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 422 | 20,0 % | 25,7 |
| Ehrenfeld | 336 | 15,9 % | 14,0 |
| Lindenthal | 310 | 14,7 % | 7,4 |
| Nippes | 306 | 14,5 % | 9,7 |
| Mülheim | 288 | 13,6 % | 5,5 |
| Kalk | 172 | 8,1 % | 4,6 |
| Rodenkirchen | 142 | 6,7 % | 2,6 |
| Porz | 108 | 5,1 % | 1,4 |
| Chorweiler | 31 | 1,5 % | 0,5 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/be35a0b9c420d9579803b4a054c0feea745cbbb1/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **12–13 Uhr** (461 Fahrten). Ø Strecke heute: **1.546 m** Luftlinie, Ø Geschwindigkeit: **7,8 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 18 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 220 | 234,9 | 1.907 | 1.786 | 9,9 | 7,2 |
| 01–02 Uhr | 156 | 159,2 | 2.334 | 1.897 | 6,9 | 7,4 |
| 02–03 Uhr | 110 | 107,7 | 2.241 | 2.069 | 8,8 | 6,7 |
| 03–04 Uhr | 95 | 77,1 | 2.525 | 1.990 | 5,9 | 7,4 |
| 04–05 Uhr | 60 | 62,3 | 1.737 | 1.851 | 9,2 | 7,1 |
| 05–06 Uhr | 70 | 76,8 | 1.459 | 1.655 | 5,7 | 6,9 |
| 06–07 Uhr | 113 | 151,4 | 1.363 | 1.498 | 7,6 | 6,7 |
| 07–08 Uhr | 185 | 370,2 | 1.484 | 1.582 | 7,9 | 8,0 |
| 08–09 Uhr | 289 | 453,7 | 1.623 | 1.624 | 8,4 | 7,2 |
| 09–10 Uhr | 341 | 474,2 | 1.431 | 1.589 | 7,7 | 7,5 |
| 10–11 Uhr | 385 | 436,7 | 1.444 | 1.552 | 7,3 | 7,2 |
| 11–12 Uhr | 441 | 552,5 | 1.442 | 1.513 | 7,5 | 6,7 |
| 12–13 Uhr | 461 | 641,6 | 1.455 | 1.478 | 8,0 | 6,9 |
| 13–14 Uhr | 454 | 739,2 | 1.329 | 1.491 | 7,8 | 6,6 |
| 14–15 Uhr | 240 | 710,5 | 1.120 | 1.544 | 8,4 | 6,7 |
| 15–16 Uhr | 0 | 783,7 | – | 1.567 | – | 6,5 |
| 16–17 Uhr | 0 | 848,3 | – | 1.595 | – | 6,5 |
| 17–18 Uhr | 0 | 886,0 | – | 1.656 | – | 6,4 |
| 18–19 Uhr | 0 | 824,8 | – | 1.598 | – | 6,6 |
| 19–20 Uhr | 0 | 704,5 | – | 1.557 | – | 6,3 |
| 20–21 Uhr | 0 | 572,2 | – | 1.585 | – | 6,6 |
| 21–22 Uhr | 0 | 461,7 | – | 1.598 | – | 6,8 |
| 22–23 Uhr | 0 | 395,7 | – | 1.662 | – | 7,0 |
| 23–24 Uhr | 0 | 312,9 | – | 1.696 | – | 6,7 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/be35a0b9c420d9579803b4a054c0feea745cbbb1/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Altstadt/Nord ↔ Neustadt/Nord | 5500 | 1,1 |
| 2 | Altstadt/Süd ↔ Neustadt/Süd | 4725 | 1,1 |
| 3 | Lindenthal ↔ Sülz | 4697 | 1,2 |
| 4 | Lindenthal ↔ Neustadt/Süd | 4667 | 1,6 |
| 5 | Neustadt/Süd ↔ Sülz | 4354 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 4043 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 3708 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 3381 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 3104 | 1,7 |
| 10 | Ehrenfeld ↔ Lindenthal | 2860 | 2,1 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `220028` | Aldi Flittard | 18,3 Tage |
| 2 | `224946` | Birkenweg (H) | 18,3 Tage |
| 3 | `224921` | Wahn | 18,3 Tage |
| 4 | `222195` | Worringen | 18,3 Tage |
| 5 | `222325` | Müngersdorf | 18,3 Tage |
| 6 | `222983` | Teufelsbergstraße/Kallbergstraße | 18,3 Tage |
| 7 | `221415` | (H) Auguste-Kowalski-Str. | 18,3 Tage |
| 8 | `222891` | Bhf Stümpen - KVB | 18,3 Tage |
| 9 | `220210` | Fühlinger See/Stallagsbergweg | 18,3 Tage |
| 10 | `221505` | (H) Merkenich Mitte (R) | 18,3 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/be35a0b9c420d9579803b4a054c0feea745cbbb1/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Mi 30.12. | 3.620 | 5.596,6 | 131 | 2.205 | 179 |
| Di 29.12. | 9.083 | 13.799,0 | 193 | 2.188 | 291 |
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
| Do 17.12. | 16.775 | 26.683,3 | 154 | 2.303 | 293 |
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
