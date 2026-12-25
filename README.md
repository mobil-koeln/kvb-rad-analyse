# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-25.%20Dezember%202026%2C%2009%3A22%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 25. Dezember 2026, 09:22 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.281-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.281"> <img src="https://img.shields.io/badge/Fahrten%20heute-603-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 603"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ded7ecfc95a578bd36ee9ab782b311b98af0f6f3/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.281 |
| … davon an einer Station | 748 |
| … davon frei im Stadtgebiet abgestellt | 1.533 |
| … davon außerhalb der Kölner Stadtgrenze | 42 |
| Fahrten heute | 603 |
| Bewegte Räder heute | 424 |
| Gefahrene Strecke heute (Luftlinie) | 1.009,5 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.674 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,8 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,7 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 168.042 |
| Abrufe des Live-Feeds | 3.807 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ded7ecfc95a578bd36ee9ab782b311b98af0f6f3/docs/images/top-raeder.svg" width="800"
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
| 1 | `221851` | 4 | 12,5 | 4,2 |
| 2 | `221716` | 4 | 11,0 | 3,7 |
| 3 | `225014` | 5 | 9,5 | 3,0 |
| 4 | `222053` | 3 | 9,3 | 5,1 |
| 5 | `224644` | 3 | 9,0 | 3,7 |
| 6 | `224998` | 5 | 8,7 | 2,9 |
| 7 | `221479` | 3 | 8,4 | 2,9 |
| 8 | `221553` | 2 | 8,0 | 4,6 |
| 9 | `221781` | 2 | 8,0 | 5,8 |
| 10 | `223161` | 3 | 7,8 | 5,0 |

</td>
<td valign="top">

<b>Diese Woche (KW 52)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221479` | 48 | 99,9 | 5,5 |
| 2 | `224411` | 63 | 94,9 | 5,4 |
| 3 | `224084` | 45 | 92,7 | 4,8 |
| 4 | `223638` | 50 | 86,4 | 6,0 |
| 5 | `224584` | 47 | 85,6 | 5,8 |
| 6 | `223946` | 53 | 83,5 | 7,0 |
| 7 | `222359` | 47 | 83,1 | 8,1 |
| 8 | `220213` | 44 | 83,1 | 4,8 |
| 9 | `222227` | 35 | 82,9 | 7,0 |
| 10 | `223461` | 47 | 81,7 | 5,3 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221479` | 145 | 256,5 | 5,5 |
| 2 | `225082` | 142 | 249,4 | 7,0 |
| 3 | `222641` | 143 | 245,6 | 6,5 |
| 4 | `220213` | 136 | 245,4 | 6,8 |
| 5 | `224249` | 146 | 237,1 | 5,7 |
| 6 | `221671` | 142 | 232,7 | 5,1 |
| 7 | `224084` | 123 | 231,5 | 5,2 |
| 8 | `222800` | 119 | 230,7 | 6,2 |
| 9 | `222712` | 134 | 230,3 | 8,4 |
| 10 | `223943` | 133 | 229,3 | 6,6 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221479` | 145 | 256,5 | 5,5 |
| 2 | `225082` | 142 | 249,4 | 7,0 |
| 3 | `222641` | 143 | 245,6 | 6,5 |
| 4 | `220213` | 136 | 245,4 | 6,8 |
| 5 | `224249` | 146 | 237,1 | 5,7 |
| 6 | `221671` | 142 | 232,7 | 5,1 |
| 7 | `224084` | 123 | 231,5 | 5,2 |
| 8 | `222800` | 119 | 230,7 | 6,2 |
| 9 | `222712` | 134 | 230,3 | 8,4 |
| 10 | `223943` | 133 | 229,3 | 6,6 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ded7ecfc95a578bd36ee9ab782b311b98af0f6f3/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ded7ecfc95a578bd36ee9ab782b311b98af0f6f3/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ded7ecfc95a578bd36ee9ab782b311b98af0f6f3/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 11 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 182 | 73,7 |
| 2 | Mülheim | Mülheim | 130 | 18,2 |
| 3 | Ehrenfeld | Ehrenfeld | 120 | 31,7 |
| 4 | Niehl | Nippes | 100 | 8,4 |
| 5 | Ossendorf | Ehrenfeld | 84 | 12,3 |
| 6 | Deutz | Innenstadt | 81 | 15,3 |
| 7 | Neuehrenfeld | Ehrenfeld | 76 | 30,0 |
| 8 | Sülz | Lindenthal | 69 | 13,4 |
| 9 | Poll | Porz | 67 | 13,0 |
| 10 | Kalk | Kalk | 62 | 21,3 |
| 11 | Zollstock | Rodenkirchen | 62 | 12,3 |
| 12 | Nippes | Nippes | 59 | 19,7 |
| 13 | Bickendorf | Ehrenfeld | 54 | 23,4 |
| 14 | Müngersdorf | Lindenthal | 52 | 10,3 |
| 15 | Lindenthal | Lindenthal | 51 | 6,7 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 390 | 17,4 % | 23,8 |
| Ehrenfeld | 372 | 16,6 % | 15,4 |
| Nippes | 311 | 13,9 % | 9,9 |
| Mülheim | 299 | 13,4 % | 5,7 |
| Lindenthal | 293 | 13,1 % | 7,0 |
| Kalk | 218 | 9,7 % | 5,8 |
| Rodenkirchen | 199 | 8,9 % | 3,7 |
| Porz | 110 | 4,9 % | 1,4 |
| Chorweiler | 46 | 2,1 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ded7ecfc95a578bd36ee9ab782b311b98af0f6f3/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **00–01 Uhr** (137 Fahrten). Ø Strecke heute: **1.674 m** Luftlinie, Ø Geschwindigkeit: **8,8 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 13 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 137 | 269,8 | 1.633 | 1.812 | 9,3 | 7,2 |
| 01–02 Uhr | 94 | 184,1 | 1.585 | 1.933 | 7,4 | 7,6 |
| 02–03 Uhr | 76 | 119,1 | 2.121 | 2.048 | 8,4 | 6,9 |
| 03–04 Uhr | 59 | 87,8 | 1.841 | 1.978 | 9,6 | 7,3 |
| 04–05 Uhr | 44 | 70,3 | 1.554 | 1.868 | 9,1 | 7,3 |
| 05–06 Uhr | 43 | 85,6 | 1.778 | 1.665 | 8,9 | 6,7 |
| 06–07 Uhr | 30 | 187,8 | 1.406 | 1.484 | 7,8 | 6,9 |
| 07–08 Uhr | 52 | 472,7 | 1.445 | 1.590 | 9,5 | 8,1 |
| 08–09 Uhr | 58 | 576,9 | 1.582 | 1.633 | 10,3 | 7,1 |
| 09–10 Uhr | 10 | 586,9 | 1.314 | 1.604 | 10,2 | 7,6 |
| 10–11 Uhr | 0 | 514,6 | – | 1.549 | – | 7,2 |
| 11–12 Uhr | 0 | 648,7 | – | 1.509 | – | 6,7 |
| 12–13 Uhr | 0 | 749,2 | – | 1.477 | – | 6,9 |
| 13–14 Uhr | 0 | 874,3 | – | 1.489 | – | 6,6 |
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ded7ecfc95a578bd36ee9ab782b311b98af0f6f3/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Altstadt/Nord ↔ Neustadt/Nord | 4526 | 1,1 |
| 2 | Lindenthal ↔ Neustadt/Süd | 4197 | 1,5 |
| 3 | Lindenthal ↔ Sülz | 4099 | 1,2 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 4028 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 3667 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 3265 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 3064 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 2796 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 2644 | 1,7 |
| 10 | Ehrenfeld ↔ Lindenthal | 2474 | 2,2 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225092` | Teufelsbergstraße/Kallbergstraße | 13,1 Tage |
| 2 | `223781` | Teufelsbergstraße/Kallbergstraße | 13,1 Tage |
| 3 | `223790` | Franz Kremer Stadion (R) | 13,1 Tage |
| 4 | `224142` | Mengenich, Heinrich-Mann-Straße | 13,1 Tage |
| 5 | `223796` | Anna-Lindh-Str. | 13,1 Tage |
| 6 | `220059` | Birkenweg (H) | 13,1 Tage |
| 7 | `223760` | Mülheim | 13,1 Tage |
| 8 | `223713` | Teufelsbergstraße/Kallbergstraße | 13,1 Tage |
| 9 | `223620` | Teufelsbergstraße/Kallbergstraße | 13,1 Tage |
| 10 | `223736` | (H) Rheinbergstr. (R) | 13,1 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ded7ecfc95a578bd36ee9ab782b311b98af0f6f3/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Fr 25.12. | 603 | 1.009,5 | 6 | 2.278 | 115 |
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
