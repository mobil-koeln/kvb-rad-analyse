# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-30.%20Dezember%202026%2C%2011%3A53%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 30. Dezember 2026, 11:53 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.168-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.168"> <img src="https://img.shields.io/badge/Fahrten%20heute-2.268-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 2.268"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d2b5e6342c94bfb2c3bfe17cd3ee50a0155e45f3/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.168 |
| … davon an einer Station | 754 |
| … davon frei im Stadtgebiet abgestellt | 1.414 |
| … davon außerhalb der Kölner Stadtgrenze | 50 |
| Fahrten heute | 2.268 |
| Bewegte Räder heute | 1.031 |
| Gefahrene Strecke heute (Luftlinie) | 3.727,4 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.643 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,2 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,9 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 200.074 |
| Abrufe des Live-Feeds | 5.295 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d2b5e6342c94bfb2c3bfe17cd3ee50a0155e45f3/docs/images/top-raeder.svg" width="800"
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
| 1 | `220951` | 6 | 20,4 | 7,5 |
| 2 | `224077` | 4 | 16,7 | 6,0 |
| 3 | `221023` | 9 | 14,6 | 3,9 |
| 4 | `220694` | 8 | 14,3 | 3,6 |
| 5 | `223890` | 5 | 14,2 | 3,8 |
| 6 | `223443` | 3 | 13,8 | 4,9 |
| 7 | `221096` | 4 | 13,8 | 5,6 |
| 8 | `224410` | 4 | 13,3 | 5,1 |
| 9 | `222475` | 4 | 12,9 | 5,4 |
| 10 | `221294` | 4 | 12,7 | 7,1 |

</td>
<td valign="top">

<b>Diese Woche (KW 53)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224826` | 30 | 57,8 | 6,3 |
| 2 | `222258` | 27 | 57,2 | 5,8 |
| 3 | `223502` | 26 | 54,8 | 4,4 |
| 4 | `223614` | 27 | 54,1 | 5,5 |
| 5 | `223443` | 29 | 53,5 | 4,9 |
| 6 | `220056` | 24 | 52,7 | 4,4 |
| 7 | `222701` | 23 | 51,0 | 6,8 |
| 8 | `221266` | 23 | 50,6 | 8,1 |
| 9 | `223001` | 32 | 50,4 | 3,7 |
| 10 | `223357` | 24 | 49,1 | 7,8 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222225` | 172 | 288,2 | 6,4 |
| 2 | `224120` | 170 | 281,8 | 5,3 |
| 3 | `221479` | 160 | 280,4 | 5,5 |
| 4 | `221899` | 160 | 278,2 | 7,9 |
| 5 | `221993` | 158 | 273,9 | 5,7 |
| 6 | `225082` | 153 | 270,8 | 7,0 |
| 7 | `222126` | 154 | 270,6 | 5,8 |
| 8 | `223351` | 172 | 270,6 | 6,9 |
| 9 | `220542` | 159 | 269,9 | 6,7 |
| 10 | `224087` | 166 | 267,5 | 6,9 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222225` | 172 | 288,2 | 6,4 |
| 2 | `224120` | 170 | 281,8 | 5,3 |
| 3 | `221479` | 160 | 280,4 | 5,5 |
| 4 | `221899` | 160 | 278,2 | 7,9 |
| 5 | `221993` | 158 | 273,9 | 5,7 |
| 6 | `225082` | 153 | 270,8 | 7,0 |
| 7 | `222126` | 154 | 270,6 | 5,8 |
| 8 | `223351` | 172 | 270,6 | 6,9 |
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
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d2b5e6342c94bfb2c3bfe17cd3ee50a0155e45f3/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d2b5e6342c94bfb2c3bfe17cd3ee50a0155e45f3/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d2b5e6342c94bfb2c3bfe17cd3ee50a0155e45f3/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 8 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Ehrenfeld | Ehrenfeld | 152 | 40,2 |
| 2 | Mülheim | Mülheim | 113 | 15,8 |
| 3 | Altstadt/Nord | Innenstadt | 112 | 45,4 |
| 4 | Deutz | Innenstadt | 107 | 20,2 |
| 5 | Lindenthal | Lindenthal | 87 | 11,4 |
| 6 | Niehl | Nippes | 87 | 7,3 |
| 7 | Neustadt/Nord | Innenstadt | 67 | 19,4 |
| 8 | Ossendorf | Ehrenfeld | 63 | 9,3 |
| 9 | Nippes | Nippes | 60 | 20,0 |
| 10 | Poll | Porz | 58 | 11,2 |
| 11 | Bickendorf | Ehrenfeld | 56 | 24,3 |
| 12 | Müngersdorf | Lindenthal | 56 | 11,1 |
| 13 | Sülz | Lindenthal | 53 | 10,3 |
| 14 | Bilderstöckchen | Nippes | 53 | 14,2 |
| 15 | Kalk | Kalk | 51 | 17,5 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 358 | 16,9 % | 21,8 |
| Ehrenfeld | 341 | 16,1 % | 14,2 |
| Lindenthal | 327 | 15,4 % | 7,9 |
| Nippes | 307 | 14,5 % | 9,7 |
| Mülheim | 297 | 14,0 % | 5,6 |
| Kalk | 176 | 8,3 % | 4,7 |
| Rodenkirchen | 172 | 8,1 % | 3,2 |
| Porz | 107 | 5,1 % | 1,4 |
| Chorweiler | 33 | 1,6 % | 0,5 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d2b5e6342c94bfb2c3bfe17cd3ee50a0155e45f3/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **10–11 Uhr** (383 Fahrten). Ø Strecke heute: **1.643 m** Luftlinie, Ø Geschwindigkeit: **8,2 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 18 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 220 | 234,9 | 1.907 | 1.786 | 9,9 | 7,2 |
| 01–02 Uhr | 156 | 159,2 | 2.334 | 1.897 | 6,9 | 7,4 |
| 02–03 Uhr | 110 | 107,7 | 2.241 | 2.069 | 8,8 | 6,7 |
| 03–04 Uhr | 94 | 77,1 | 2.544 | 1.990 | 7,8 | 7,4 |
| 04–05 Uhr | 60 | 62,3 | 1.737 | 1.851 | 9,2 | 7,1 |
| 05–06 Uhr | 70 | 76,8 | 1.459 | 1.655 | 5,7 | 6,9 |
| 06–07 Uhr | 112 | 151,4 | 1.368 | 1.498 | 10,3 | 6,7 |
| 07–08 Uhr | 185 | 370,2 | 1.484 | 1.582 | 7,9 | 8,0 |
| 08–09 Uhr | 288 | 453,7 | 1.627 | 1.624 | 8,9 | 7,2 |
| 09–10 Uhr | 340 | 474,2 | 1.435 | 1.589 | 8,1 | 7,5 |
| 10–11 Uhr | 383 | 436,7 | 1.444 | 1.552 | 7,8 | 7,2 |
| 11–12 Uhr | 250 | 552,5 | 1.258 | 1.513 | 8,2 | 6,7 |
| 12–13 Uhr | 0 | 641,6 | – | 1.478 | – | 6,9 |
| 13–14 Uhr | 0 | 739,1 | – | 1.491 | – | 6,6 |
| 14–15 Uhr | 0 | 710,4 | – | 1.544 | – | 6,7 |
| 15–16 Uhr | 0 | 783,7 | – | 1.567 | – | 6,5 |
| 16–17 Uhr | 0 | 848,3 | – | 1.595 | – | 6,5 |
| 17–18 Uhr | 0 | 886,0 | – | 1.656 | – | 6,4 |
| 18–19 Uhr | 0 | 824,8 | – | 1.598 | – | 6,7 |
| 19–20 Uhr | 0 | 704,5 | – | 1.557 | – | 6,3 |
| 20–21 Uhr | 0 | 572,2 | – | 1.585 | – | 6,6 |
| 21–22 Uhr | 0 | 461,7 | – | 1.598 | – | 6,8 |
| 22–23 Uhr | 0 | 395,7 | – | 1.662 | – | 7,0 |
| 23–24 Uhr | 0 | 312,8 | – | 1.696 | – | 6,8 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d2b5e6342c94bfb2c3bfe17cd3ee50a0155e45f3/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Altstadt/Nord ↔ Neustadt/Nord | 5456 | 1,1 |
| 2 | Altstadt/Süd ↔ Neustadt/Süd | 4689 | 1,1 |
| 3 | Lindenthal ↔ Sülz | 4657 | 1,2 |
| 4 | Lindenthal ↔ Neustadt/Süd | 4655 | 1,6 |
| 5 | Neustadt/Süd ↔ Sülz | 4327 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 4009 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 3678 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 3350 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 3085 | 1,7 |
| 10 | Ehrenfeld ↔ Lindenthal | 2836 | 2,1 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `224946` | Birkenweg (H) | 18,2 Tage |
| 2 | `222819` | Bhf Stümpen - KVB | 18,2 Tage |
| 3 | `224598` | Birkenweg (H) | 18,2 Tage |
| 4 | `220690` | Birkenweg (H) | 18,2 Tage |
| 5 | `220705` | Bhf Stümpen - KVB | 18,2 Tage |
| 6 | `220059` | Birkenweg (H) | 18,2 Tage |
| 7 | `224597` | außerhalb Kölns | 18,2 Tage |
| 8 | `224572` | Mengenich, Heinrich-Mann-Straße | 18,2 Tage |
| 9 | `220749` | Zollstock | 18,2 Tage |
| 10 | `224554` | Bhf Stümpen - KVB | 18,2 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d2b5e6342c94bfb2c3bfe17cd3ee50a0155e45f3/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Mi 30.12. | 2.268 | 3.727,4 | 117 | 2.207 | 145 |
| Di 29.12. | 9.079 | 13.787,9 | 193 | 2.188 | 291 |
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
