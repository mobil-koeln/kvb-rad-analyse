# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-28.%20Dezember%202026%2C%2013%3A49%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 28. Dezember 2026, 13:49 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.184-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.184"> <img src="https://img.shields.io/badge/Fahrten%20heute-2.538-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 2.538"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/c0bf588f7bcc8da9bf0251d1e2e2a1db6661266e/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.184 |
| … davon an einer Station | 769 |
| … davon frei im Stadtgebiet abgestellt | 1.415 |
| … davon außerhalb der Kölner Stadtgrenze | 47 |
| Fahrten heute | 2.538 |
| Bewegte Räder heute | 1.016 |
| Gefahrene Strecke heute (Luftlinie) | 3.827,4 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.508 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,1 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,9 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 183.475 |
| Abrufe des Live-Feeds | 4.737 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/c0bf588f7bcc8da9bf0251d1e2e2a1db6661266e/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Mo, 28. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220232` | 5 | 16,5 | 6,1 |
| 2 | `221651` | 6 | 16,1 | 5,6 |
| 3 | `224913` | 6 | 15,5 | 4,8 |
| 4 | `222283` | 6 | 14,5 | 3,7 |
| 5 | `222145` | 9 | 14,2 | 4,5 |
| 6 | `222225` | 10 | 13,6 | 4,8 |
| 7 | `222172` | 6 | 13,3 | 4,4 |
| 8 | `221576` | 6 | 12,6 | 3,2 |
| 9 | `221899` | 3 | 12,5 | 4,9 |
| 10 | `225034` | 4 | 12,4 | 4,6 |

</td>
<td valign="top">

<b>Diese Woche (KW 53)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220232` | 5 | 16,5 | 6,1 |
| 2 | `221651` | 6 | 16,1 | 5,6 |
| 3 | `224913` | 6 | 15,5 | 4,8 |
| 4 | `222283` | 6 | 14,5 | 3,7 |
| 5 | `222145` | 9 | 14,2 | 4,5 |
| 6 | `222225` | 10 | 13,6 | 4,8 |
| 7 | `222172` | 6 | 13,3 | 4,4 |
| 8 | `221576` | 6 | 12,6 | 3,2 |
| 9 | `221899` | 3 | 12,5 | 4,9 |
| 10 | `225034` | 4 | 12,4 | 4,6 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221479` | 155 | 272,5 | 5,5 |
| 2 | `223351` | 162 | 264,5 | 6,9 |
| 3 | `222225` | 156 | 263,4 | 6,4 |
| 4 | `222641` | 155 | 259,1 | 6,5 |
| 5 | `224087` | 159 | 254,7 | 6,9 |
| 6 | `224120` | 147 | 254,4 | 5,3 |
| 7 | `221993` | 144 | 254,1 | 5,7 |
| 8 | `225082` | 143 | 254,0 | 7,0 |
| 9 | `222660` | 153 | 252,7 | 6,9 |
| 10 | `222126` | 145 | 252,2 | 5,3 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221479` | 155 | 272,5 | 5,5 |
| 2 | `223351` | 162 | 264,5 | 6,9 |
| 3 | `222225` | 156 | 263,4 | 6,4 |
| 4 | `222641` | 155 | 259,1 | 6,5 |
| 5 | `224087` | 159 | 254,7 | 6,9 |
| 6 | `224120` | 147 | 254,4 | 5,3 |
| 7 | `221993` | 144 | 254,1 | 5,7 |
| 8 | `225082` | 143 | 254,0 | 7,0 |
| 9 | `222660` | 153 | 252,7 | 6,9 |
| 10 | `222126` | 145 | 252,2 | 5,3 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/c0bf588f7bcc8da9bf0251d1e2e2a1db6661266e/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/c0bf588f7bcc8da9bf0251d1e2e2a1db6661266e/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/c0bf588f7bcc8da9bf0251d1e2e2a1db6661266e/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 9 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 169 | 68,5 |
| 2 | Mülheim | Mülheim | 115 | 16,1 |
| 3 | Niehl | Nippes | 105 | 8,8 |
| 4 | Ehrenfeld | Ehrenfeld | 90 | 23,8 |
| 5 | Ossendorf | Ehrenfeld | 85 | 12,5 |
| 6 | Deutz | Innenstadt | 82 | 15,5 |
| 7 | Lindenthal | Lindenthal | 75 | 9,8 |
| 8 | Altstadt/Süd | Innenstadt | 67 | 28,9 |
| 9 | Kalk | Kalk | 67 | 23,0 |
| 10 | Poll | Porz | 66 | 12,8 |
| 11 | Sülz | Lindenthal | 62 | 12,0 |
| 12 | Neuehrenfeld | Ehrenfeld | 55 | 21,7 |
| 13 | Neustadt/Nord | Innenstadt | 54 | 15,6 |
| 14 | Neustadt/Süd | Innenstadt | 52 | 18,2 |
| 15 | Nippes | Nippes | 52 | 17,3 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 424 | 19,8 % | 25,8 |
| Lindenthal | 324 | 15,2 % | 7,8 |
| Mülheim | 313 | 14,6 % | 5,9 |
| Ehrenfeld | 308 | 14,4 % | 12,8 |
| Nippes | 256 | 12,0 % | 8,1 |
| Kalk | 190 | 8,9 % | 5,0 |
| Rodenkirchen | 167 | 7,8 % | 3,1 |
| Porz | 109 | 5,1 % | 1,4 |
| Chorweiler | 47 | 2,2 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/c0bf588f7bcc8da9bf0251d1e2e2a1db6661266e/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **11–12 Uhr** (408 Fahrten). Ø Strecke heute: **1.508 m** Luftlinie, Ø Geschwindigkeit: **8,1 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 16 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 170 | 241,2 | 1.693 | 1.793 | 8,2 | 7,3 |
| 01–02 Uhr | 103 | 164,7 | 2.021 | 1.890 | 9,7 | 7,5 |
| 02–03 Uhr | 78 | 110,1 | 2.593 | 2.027 | 9,3 | 6,5 |
| 03–04 Uhr | 36 | 80,5 | 2.457 | 1.954 | 8,8 | 7,2 |
| 04–05 Uhr | 41 | 64,3 | 1.919 | 1.846 | 10,6 | 7,0 |
| 05–06 Uhr | 53 | 78,0 | 1.408 | 1.670 | 6,3 | 6,9 |
| 06–07 Uhr | 93 | 158,9 | 1.648 | 1.487 | 10,4 | 6,6 |
| 07–08 Uhr | 174 | 394,4 | 1.480 | 1.587 | 8,7 | 8,0 |
| 08–09 Uhr | 178 | 482,9 | 1.432 | 1.632 | 9,4 | 7,2 |
| 09–10 Uhr | 272 | 498,9 | 1.423 | 1.601 | 7,7 | 7,6 |
| 10–11 Uhr | 294 | 451,4 | 1.464 | 1.559 | 7,4 | 7,3 |
| 11–12 Uhr | 408 | 570,0 | 1.413 | 1.520 | 7,5 | 6,8 |
| 12–13 Uhr | 405 | 661,6 | 1.323 | 1.488 | 7,5 | 6,9 |
| 13–14 Uhr | 233 | 771,4 | 1.253 | 1.496 | 8,6 | 6,6 |
| 14–15 Uhr | 0 | 726,9 | – | 1.554 | – | 6,7 |
| 15–16 Uhr | 0 | 804,0 | – | 1.574 | – | 6,5 |
| 16–17 Uhr | 0 | 864,9 | – | 1.612 | – | 6,5 |
| 17–18 Uhr | 0 | 904,2 | – | 1.669 | – | 6,3 |
| 18–19 Uhr | 0 | 836,9 | – | 1.610 | – | 6,7 |
| 19–20 Uhr | 0 | 716,8 | – | 1.562 | – | 6,4 |
| 20–21 Uhr | 0 | 584,8 | – | 1.595 | – | 6,6 |
| 21–22 Uhr | 0 | 473,7 | – | 1.606 | – | 6,7 |
| 22–23 Uhr | 0 | 404,3 | – | 1.662 | – | 7,0 |
| 23–24 Uhr | 0 | 319,9 | – | 1.700 | – | 6,7 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/c0bf588f7bcc8da9bf0251d1e2e2a1db6661266e/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Altstadt/Nord ↔ Neustadt/Nord | 4993 | 1,1 |
| 2 | Lindenthal ↔ Neustadt/Süd | 4405 | 1,6 |
| 3 | Lindenthal ↔ Sülz | 4351 | 1,2 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 4289 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 3981 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 3640 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 3357 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 3076 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 2849 | 1,7 |
| 10 | Ehrenfeld ↔ Lindenthal | 2658 | 2,2 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225035` | (H) Humboldtstr | 16,3 Tage |
| 2 | `220028` | Aldi Flittard | 16,3 Tage |
| 3 | `220095` | (H) Immendorf (R) | 16,3 Tage |
| 4 | `29852` | Bickendorf | 16,3 Tage |
| 5 | `225092` | Teufelsbergstraße/Kallbergstraße | 16,3 Tage |
| 6 | `224708` | (H) Auguste-Kowalski-Str. | 16,3 Tage |
| 7 | `221207` | (H) Humboldtstr | 16,3 Tage |
| 8 | `221245` | Teufelsbergstraße/Kallbergstraße | 16,3 Tage |
| 9 | `221415` | (H) Auguste-Kowalski-Str. | 16,3 Tage |
| 10 | `221277` | Goffineweg   | 16,3 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/c0bf588f7bcc8da9bf0251d1e2e2a1db6661266e/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Mo 28.12. | 2.538 | 3.827,4 | 140 | 2.202 | 169 |
| So 27.12. | 5.717 | 9.234,0 | 62 | 2.153 | 292 |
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
