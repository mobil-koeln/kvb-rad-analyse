# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-29.%20Dezember%202026%2C%2012%3A06%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 29. Dezember 2026, 12:06 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.213-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.213"> <img src="https://img.shields.io/badge/Fahrten%20heute-2.175-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 2.175"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d7453037af543f2709154a962139ac26cc67a8c0/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.213 |
| … davon an einer Station | 780 |
| … davon frei im Stadtgebiet abgestellt | 1.433 |
| … davon außerhalb der Kölner Stadtgrenze | 49 |
| Fahrten heute | 2.175 |
| Bewegte Räder heute | 965 |
| Gefahrene Strecke heute (Luftlinie) | 3.461,4 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.591 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,4 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,8 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 190.898 |
| Abrufe des Live-Feeds | 5.006 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d7453037af543f2709154a962139ac26cc67a8c0/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Di, 29. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221855` | 4 | 24,4 | 9,8 |
| 2 | `221378` | 7 | 16,2 | 4,6 |
| 3 | `224861` | 7 | 14,8 | 4,3 |
| 4 | `220810` | 6 | 14,2 | 5,3 |
| 5 | `222322` | 4 | 13,7 | 4,2 |
| 6 | `223502` | 6 | 13,7 | 4,4 |
| 7 | `224682` | 7 | 13,6 | 5,6 |
| 8 | `222258` | 5 | 13,6 | 4,0 |
| 9 | `224707` | 7 | 13,2 | 4,1 |
| 10 | `221918` | 5 | 12,6 | 3,8 |

</td>
<td valign="top">

<b>Diese Woche (KW 53)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221855` | 9 | 39,6 | 9,8 |
| 2 | `224826` | 20 | 37,6 | 6,3 |
| 3 | `220056` | 16 | 36,0 | 4,4 |
| 4 | `221899` | 10 | 33,5 | 4,9 |
| 5 | `223767` | 17 | 32,8 | 4,3 |
| 6 | `223152` | 20 | 32,5 | 2,8 |
| 7 | `224065` | 13 | 31,8 | 6,8 |
| 8 | `224885` | 18 | 30,9 | 3,9 |
| 9 | `222258` | 14 | 30,8 | 5,1 |
| 10 | `222701` | 12 | 30,7 | 4,4 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221479` | 158 | 278,8 | 5,5 |
| 2 | `222225` | 159 | 268,8 | 6,4 |
| 3 | `223351` | 164 | 265,3 | 6,9 |
| 4 | `224120` | 155 | 264,0 | 5,3 |
| 5 | `222126` | 152 | 263,7 | 5,3 |
| 6 | `221899` | 151 | 263,6 | 7,9 |
| 7 | `222660` | 160 | 263,2 | 6,9 |
| 8 | `220542` | 158 | 263,1 | 5,3 |
| 9 | `221993` | 153 | 262,4 | 5,7 |
| 10 | `224087` | 162 | 261,8 | 6,9 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221479` | 158 | 278,8 | 5,5 |
| 2 | `222225` | 159 | 268,8 | 6,4 |
| 3 | `223351` | 164 | 265,3 | 6,9 |
| 4 | `224120` | 155 | 264,0 | 5,3 |
| 5 | `222126` | 152 | 263,7 | 5,3 |
| 6 | `221899` | 151 | 263,6 | 7,9 |
| 7 | `222660` | 160 | 263,2 | 6,9 |
| 8 | `220542` | 158 | 263,1 | 5,3 |
| 9 | `221993` | 153 | 262,4 | 5,7 |
| 10 | `224087` | 162 | 261,8 | 6,9 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d7453037af543f2709154a962139ac26cc67a8c0/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d7453037af543f2709154a962139ac26cc67a8c0/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d7453037af543f2709154a962139ac26cc67a8c0/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 9 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 139 | 56,3 |
| 2 | Ehrenfeld | Ehrenfeld | 127 | 33,6 |
| 3 | Mülheim | Mülheim | 127 | 17,7 |
| 4 | Niehl | Nippes | 101 | 8,4 |
| 5 | Ossendorf | Ehrenfeld | 86 | 12,6 |
| 6 | Altstadt/Süd | Innenstadt | 77 | 33,3 |
| 7 | Deutz | Innenstadt | 77 | 14,5 |
| 8 | Lindenthal | Lindenthal | 69 | 9,0 |
| 9 | Poll | Porz | 67 | 13,0 |
| 10 | Kalk | Kalk | 67 | 23,0 |
| 11 | Neustadt/Nord | Innenstadt | 63 | 18,2 |
| 12 | Bickendorf | Ehrenfeld | 60 | 26,0 |
| 13 | Müngersdorf | Lindenthal | 58 | 11,4 |
| 14 | Zollstock | Rodenkirchen | 57 | 11,3 |
| 15 | Neustadt/Süd | Innenstadt | 47 | 16,4 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 403 | 18,6 % | 24,6 |
| Ehrenfeld | 330 | 15,2 % | 13,7 |
| Mülheim | 327 | 15,1 % | 6,2 |
| Lindenthal | 304 | 14,0 % | 7,3 |
| Nippes | 267 | 12,3 % | 8,5 |
| Kalk | 191 | 8,8 % | 5,1 |
| Rodenkirchen | 189 | 8,7 % | 3,5 |
| Porz | 111 | 5,1 % | 1,4 |
| Chorweiler | 42 | 1,9 % | 0,6 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d7453037af543f2709154a962139ac26cc67a8c0/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **11–12 Uhr** (370 Fahrten). Ø Strecke heute: **1.591 m** Luftlinie, Ø Geschwindigkeit: **8,4 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 17 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 204 | 236,8 | 1.736 | 1.788 | 8,8 | 7,2 |
| 01–02 Uhr | 132 | 160,8 | 1.949 | 1.895 | 8,8 | 7,5 |
| 02–03 Uhr | 102 | 108,1 | 2.351 | 2.052 | 9,3 | 6,6 |
| 03–04 Uhr | 68 | 77,7 | 2.372 | 1.969 | 9,0 | 7,3 |
| 04–05 Uhr | 53 | 62,9 | 1.893 | 1.849 | 6,2 | 7,1 |
| 05–06 Uhr | 83 | 76,4 | 1.603 | 1.658 | 8,1 | 6,8 |
| 06–07 Uhr | 97 | 154,8 | 1.580 | 1.493 | 9,5 | 6,7 |
| 07–08 Uhr | 179 | 381,5 | 1.491 | 1.584 | 7,5 | 8,1 |
| 08–09 Uhr | 263 | 464,9 | 1.517 | 1.627 | 8,5 | 7,2 |
| 09–10 Uhr | 278 | 485,6 | 1.409 | 1.595 | 8,3 | 7,6 |
| 10–11 Uhr | 340 | 442,2 | 1.440 | 1.556 | 8,4 | 7,2 |
| 11–12 Uhr | 370 | 560,6 | 1.385 | 1.516 | 8,3 | 6,7 |
| 12–13 Uhr | 6 | 646,9 | 450 | 1.483 | 16,2 | 6,9 |
| 13–14 Uhr | 0 | 750,3 | – | 1.495 | – | 6,6 |
| 14–15 Uhr | 0 | 716,3 | – | 1.551 | – | 6,7 |
| 15–16 Uhr | 0 | 792,1 | – | 1.569 | – | 6,5 |
| 16–17 Uhr | 0 | 853,2 | – | 1.603 | – | 6,5 |
| 17–18 Uhr | 0 | 894,4 | – | 1.662 | – | 6,4 |
| 18–19 Uhr | 0 | 825,6 | – | 1.603 | – | 6,7 |
| 19–20 Uhr | 0 | 708,2 | – | 1.560 | – | 6,4 |
| 20–21 Uhr | 0 | 576,2 | – | 1.589 | – | 6,6 |
| 21–22 Uhr | 0 | 467,3 | – | 1.601 | – | 6,8 |
| 22–23 Uhr | 0 | 397,0 | – | 1.663 | – | 7,1 |
| 23–24 Uhr | 0 | 313,2 | – | 1.700 | – | 6,7 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d7453037af543f2709154a962139ac26cc67a8c0/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Altstadt/Nord ↔ Neustadt/Nord | 5222 | 1,1 |
| 2 | Lindenthal ↔ Neustadt/Süd | 4517 | 1,6 |
| 3 | Lindenthal ↔ Sülz | 4475 | 1,2 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 4472 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 4134 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 3823 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 3509 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 3208 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 2953 | 1,7 |
| 10 | Ehrenfeld ↔ Lindenthal | 2742 | 2,1 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `220705` | Bhf Stümpen - KVB | 17,2 Tage |
| 2 | `220775` | Aldi Flittard | 17,2 Tage |
| 3 | `224708` | (H) Auguste-Kowalski-Str. | 17,2 Tage |
| 4 | `220749` | Zollstock | 17,2 Tage |
| 5 | `224598` | Birkenweg (H) | 17,2 Tage |
| 6 | `224597` | außerhalb Kölns | 17,2 Tage |
| 7 | `223349` | außerhalb Kölns | 17,2 Tage |
| 8 | `222983` | Teufelsbergstraße/Kallbergstraße | 17,2 Tage |
| 9 | `220059` | Birkenweg (H) | 17,2 Tage |
| 10 | `225035` | (H) Humboldtstr | 17,2 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d7453037af543f2709154a962139ac26cc67a8c0/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Di 29.12. | 2.175 | 3.461,4 | 148 | 2.222 | 147 |
| Mo 28.12. | 7.785 | 11.740,8 | 184 | 2.181 | 291 |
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
| Mi 16.12. | 16.948 | 27.260,8 | 77 | 2.275 | 289 |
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
