# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-27.%20Dezember%202026%2C%2021%3A48%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 27. Dezember 2026, 21:48 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.134-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.134"> <img src="https://img.shields.io/badge/Fahrten%20heute-5.173-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 5.173"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/3f8e6b90cb9bec0ef5e8bd77d49e1da19cb18e1d/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.134 |
| … davon an einer Station | 677 |
| … davon frei im Stadtgebiet abgestellt | 1.457 |
| … davon außerhalb der Kölner Stadtgrenze | 44 |
| Fahrten heute | 5.173 |
| Bewegte Räder heute | 1.273 |
| Gefahrene Strecke heute (Luftlinie) | 8.315,2 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.607 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,0 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,6 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 180.393 |
| Abrufe des Live-Feeds | 4.542 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/3f8e6b90cb9bec0ef5e8bd77d49e1da19cb18e1d/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (So, 27. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223383` | 12 | 27,1 | 4,8 |
| 2 | `224691` | 12 | 25,3 | 3,5 |
| 3 | `225017` | 10 | 24,6 | 6,0 |
| 4 | `220286` | 10 | 23,8 | 3,4 |
| 5 | `223130` | 9 | 22,9 | 5,3 |
| 6 | `220080` | 11 | 22,7 | 7,1 |
| 7 | `220315` | 12 | 22,6 | 4,3 |
| 8 | `223920` | 6 | 22,5 | 6,1 |
| 9 | `222042` | 13 | 22,3 | 4,4 |
| 10 | `220630` | 11 | 21,8 | 4,9 |

</td>
<td valign="top">

<b>Diese Woche (KW 52)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223351` | 64 | 113,1 | 6,9 |
| 2 | `221479` | 55 | 111,2 | 5,5 |
| 3 | `224084` | 56 | 109,6 | 5,5 |
| 4 | `220239` | 57 | 108,2 | 4,7 |
| 5 | `224584` | 53 | 104,3 | 10,0 |
| 6 | `221522` | 65 | 103,9 | 4,7 |
| 7 | `221851` | 61 | 103,2 | 4,5 |
| 8 | `224087` | 68 | 102,6 | 5,5 |
| 9 | `221765` | 56 | 102,5 | 4,2 |
| 10 | `220971` | 61 | 102,3 | 4,4 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221479` | 152 | 267,7 | 5,5 |
| 2 | `223351` | 154 | 260,3 | 6,9 |
| 3 | `222641` | 154 | 259,0 | 6,5 |
| 4 | `225082` | 143 | 254,0 | 7,0 |
| 5 | `221671` | 154 | 251,5 | 5,1 |
| 6 | `224120` | 144 | 250,7 | 5,3 |
| 7 | `223976` | 144 | 250,1 | 6,5 |
| 8 | `222126` | 143 | 250,0 | 5,3 |
| 9 | `222225` | 146 | 249,8 | 6,4 |
| 10 | `221993` | 141 | 248,8 | 5,7 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221479` | 152 | 267,7 | 5,5 |
| 2 | `223351` | 154 | 260,3 | 6,9 |
| 3 | `222641` | 154 | 259,0 | 6,5 |
| 4 | `225082` | 143 | 254,0 | 7,0 |
| 5 | `221671` | 154 | 251,5 | 5,1 |
| 6 | `224120` | 144 | 250,7 | 5,3 |
| 7 | `223976` | 144 | 250,1 | 6,5 |
| 8 | `222126` | 143 | 250,0 | 5,3 |
| 9 | `222225` | 146 | 249,8 | 6,4 |
| 10 | `221993` | 141 | 248,8 | 5,7 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/3f8e6b90cb9bec0ef5e8bd77d49e1da19cb18e1d/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/3f8e6b90cb9bec0ef5e8bd77d49e1da19cb18e1d/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/3f8e6b90cb9bec0ef5e8bd77d49e1da19cb18e1d/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 9 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 167 | 67,7 |
| 2 | Mülheim | Mülheim | 136 | 19,0 |
| 3 | Neustadt/Nord | Innenstadt | 104 | 30,1 |
| 4 | Niehl | Nippes | 95 | 7,9 |
| 5 | Ossendorf | Ehrenfeld | 83 | 12,2 |
| 6 | Ehrenfeld | Ehrenfeld | 76 | 20,1 |
| 7 | Deutz | Innenstadt | 65 | 12,3 |
| 8 | Nippes | Nippes | 64 | 21,3 |
| 9 | Altstadt/Süd | Innenstadt | 63 | 27,2 |
| 10 | Poll | Porz | 62 | 12,0 |
| 11 | Kalk | Kalk | 62 | 21,3 |
| 12 | Lindenthal | Lindenthal | 59 | 7,7 |
| 13 | Neuehrenfeld | Ehrenfeld | 57 | 22,5 |
| 14 | Bickendorf | Ehrenfeld | 56 | 24,3 |
| 15 | Neustadt/Süd | Innenstadt | 52 | 18,2 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 451 | 21,6 % | 27,5 |
| Mülheim | 326 | 15,6 % | 6,2 |
| Ehrenfeld | 301 | 14,4 % | 12,5 |
| Lindenthal | 272 | 13,0 % | 6,5 |
| Nippes | 246 | 11,8 % | 7,8 |
| Kalk | 193 | 9,2 % | 5,1 |
| Rodenkirchen | 148 | 7,1 % | 2,7 |
| Porz | 106 | 5,1 % | 1,3 |
| Chorweiler | 47 | 2,2 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/3f8e6b90cb9bec0ef5e8bd77d49e1da19cb18e1d/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **16–17 Uhr** (482 Fahrten). Ø Strecke heute: **1.607 m** Luftlinie, Ø Geschwindigkeit: **8,0 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 15 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 145 | 248,1 | 1.666 | 1.798 | 9,5 | 7,3 |
| 01–02 Uhr | 80 | 170,7 | 1.507 | 1.902 | 9,3 | 7,4 |
| 02–03 Uhr | 83 | 111,9 | 1.747 | 2.037 | 9,2 | 6,6 |
| 03–04 Uhr | 50 | 82,6 | 1.629 | 1.969 | 9,6 | 7,2 |
| 04–05 Uhr | 46 | 65,6 | 1.911 | 1.843 | 7,9 | 7,0 |
| 05–06 Uhr | 68 | 78,7 | 1.783 | 1.663 | 8,3 | 6,8 |
| 06–07 Uhr | 51 | 166,5 | 1.626 | 1.483 | 4,9 | 6,9 |
| 07–08 Uhr | 60 | 416,7 | 1.487 | 1.588 | 5,6 | 8,1 |
| 08–09 Uhr | 82 | 509,6 | 1.556 | 1.632 | 9,3 | 7,2 |
| 09–10 Uhr | 148 | 522,3 | 1.655 | 1.600 | 7,3 | 7,6 |
| 10–11 Uhr | 214 | 467,2 | 1.673 | 1.556 | 9,3 | 7,2 |
| 11–12 Uhr | 293 | 588,5 | 1.596 | 1.517 | 7,7 | 6,7 |
| 12–13 Uhr | 334 | 683,4 | 1.663 | 1.483 | 8,8 | 6,9 |
| 13–14 Uhr | 406 | 795,7 | 1.681 | 1.490 | 7,3 | 6,6 |
| 14–15 Uhr | 451 | 745,1 | 1.674 | 1.549 | 7,8 | 6,8 |
| 15–16 Uhr | 451 | 827,4 | 1.735 | 1.568 | 8,3 | 6,5 |
| 16–17 Uhr | 482 | 890,4 | 1.591 | 1.613 | 6,9 | 6,4 |
| 17–18 Uhr | 438 | 935,3 | 1.514 | 1.674 | 8,0 | 6,3 |
| 18–19 Uhr | 422 | 864,5 | 1.496 | 1.613 | 8,4 | 6,7 |
| 19–20 Uhr | 401 | 737,8 | 1.574 | 1.561 | 8,7 | 6,3 |
| 20–21 Uhr | 317 | 602,7 | 1.496 | 1.599 | 8,1 | 6,5 |
| 21–22 Uhr | 151 | 488,5 | 1.358 | 1.607 | 8,5 | 6,7 |
| 22–23 Uhr | 0 | 416,4 | – | 1.666 | – | 7,0 |
| 23–24 Uhr | 0 | 327,1 | – | 1.702 | – | 6,7 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/3f8e6b90cb9bec0ef5e8bd77d49e1da19cb18e1d/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Altstadt/Nord ↔ Neustadt/Nord | 4899 | 1,1 |
| 2 | Lindenthal ↔ Neustadt/Süd | 4372 | 1,6 |
| 3 | Lindenthal ↔ Sülz | 4294 | 1,2 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 4220 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 3918 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 3579 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 3283 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 3015 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 2806 | 1,7 |
| 10 | Ehrenfeld ↔ Lindenthal | 2615 | 2,2 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `221059` | Anna-Lindh-Str. | 15,6 Tage |
| 2 | `223620` | Teufelsbergstraße/Kallbergstraße | 15,6 Tage |
| 3 | `223796` | Anna-Lindh-Str. | 15,6 Tage |
| 4 | `220956` | Birkenweg (H) | 15,6 Tage |
| 5 | `223713` | Teufelsbergstraße/Kallbergstraße | 15,6 Tage |
| 6 | `224845` | Bhf Stümpen - KVB | 15,6 Tage |
| 7 | `220224` | Birkenweg (H) | 15,6 Tage |
| 8 | `220228` | Longericher Str/Hansenstraße | 15,6 Tage |
| 9 | `220210` | Fühlinger See/Stallagsbergweg | 15,6 Tage |
| 10 | `220190` | Birkenweg (H) | 15,6 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/3f8e6b90cb9bec0ef5e8bd77d49e1da19cb18e1d/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| So 27.12. | 5.173 | 8.315,2 | 30 | 2.154 | 266 |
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
| Mi 16.12. | 16.948 | 27.260,8 | 77 | 2.275 | 289 |
| Di 15.12. | 16.749 | 26.886,3 | 91 | 2.324 | 289 |
| Mo 14.12. | 13.870 | 21.376,8 | 73 | 2.394 | 290 |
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
