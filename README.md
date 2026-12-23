# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-23.%20Dezember%202026%2C%2014%3A44%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 23. Dezember 2026, 14:44 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.225-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.225"> <img src="https://img.shields.io/badge/Fahrten%20heute-4.895-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 4.895"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ad74c365c9ef2bb95f143da0f5916823a4e24276/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.225 |
| … davon an einer Station | 800 |
| … davon frei im Stadtgebiet abgestellt | 1.425 |
| … davon außerhalb der Kölner Stadtgrenze | 42 |
| Fahrten heute | 4.895 |
| Bewegte Räder heute | 1.373 |
| Gefahrene Strecke heute (Luftlinie) | 7.474,5 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.527 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,4 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,7 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 158.187 |
| Abrufe des Live-Feeds | 3.288 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ad74c365c9ef2bb95f143da0f5916823a4e24276/docs/images/top-raeder.svg" width="800"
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
| 1 | `221479` | 11 | 21,4 | 3,6 |
| 2 | `224915` | 12 | 20,9 | 3,7 |
| 3 | `222811` | 12 | 20,2 | 4,7 |
| 4 | `223102` | 13 | 19,6 | 3,3 |
| 5 | `221460` | 10 | 19,2 | 4,3 |
| 6 | `221160` | 8 | 18,5 | 4,7 |
| 7 | `223799` | 10 | 18,1 | 2,7 |
| 8 | `220215` | 11 | 17,8 | 5,9 |
| 9 | `223095` | 9 | 17,5 | 4,2 |
| 10 | `221211` | 12 | 17,1 | 2,8 |

</td>
<td valign="top">

<b>Diese Woche (KW 52)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220213` | 38 | 76,7 | 4,8 |
| 2 | `221479` | 32 | 75,2 | 5,5 |
| 3 | `221765` | 36 | 69,8 | 4,1 |
| 4 | `223638` | 41 | 69,2 | 3,6 |
| 5 | `225083` | 37 | 69,0 | 3,6 |
| 6 | `224982` | 31 | 68,7 | 6,9 |
| 7 | `222364` | 40 | 68,3 | 8,1 |
| 8 | `223008` | 42 | 67,5 | 4,5 |
| 9 | `224084` | 31 | 67,2 | 4,8 |
| 10 | `224411` | 45 | 66,1 | 4,2 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220213` | 130 | 239,1 | 6,8 |
| 2 | `222641` | 136 | 238,8 | 6,5 |
| 3 | `221479` | 129 | 231,8 | 5,5 |
| 4 | `222800` | 118 | 230,1 | 6,2 |
| 5 | `225082` | 135 | 228,6 | 5,1 |
| 6 | `224249` | 136 | 223,8 | 5,7 |
| 7 | `224532` | 127 | 221,6 | 6,0 |
| 8 | `223976` | 121 | 221,0 | 6,5 |
| 9 | `222225` | 124 | 221,0 | 6,4 |
| 10 | `222126` | 124 | 219,8 | 5,3 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220213` | 130 | 239,1 | 6,8 |
| 2 | `222641` | 136 | 238,8 | 6,5 |
| 3 | `221479` | 129 | 231,8 | 5,5 |
| 4 | `222800` | 118 | 230,1 | 6,2 |
| 5 | `225082` | 135 | 228,6 | 5,1 |
| 6 | `224249` | 136 | 223,8 | 5,7 |
| 7 | `224532` | 127 | 221,6 | 6,0 |
| 8 | `223976` | 121 | 221,0 | 6,5 |
| 9 | `222225` | 124 | 221,0 | 6,4 |
| 10 | `222126` | 124 | 219,8 | 5,3 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ad74c365c9ef2bb95f143da0f5916823a4e24276/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ad74c365c9ef2bb95f143da0f5916823a4e24276/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ad74c365c9ef2bb95f143da0f5916823a4e24276/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 11 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 207 | 83,9 |
| 2 | Mülheim | Mülheim | 122 | 17,0 |
| 3 | Ehrenfeld | Ehrenfeld | 111 | 29,3 |
| 4 | Deutz | Innenstadt | 106 | 20,0 |
| 5 | Niehl | Nippes | 100 | 8,4 |
| 6 | Neustadt/Nord | Innenstadt | 87 | 25,2 |
| 7 | Ossendorf | Ehrenfeld | 81 | 11,9 |
| 8 | Kalk | Kalk | 70 | 24,1 |
| 9 | Sülz | Lindenthal | 69 | 13,4 |
| 10 | Neustadt/Süd | Innenstadt | 68 | 23,7 |
| 11 | Poll | Porz | 66 | 12,8 |
| 12 | Bickendorf | Ehrenfeld | 55 | 23,8 |
| 13 | Müngersdorf | Lindenthal | 54 | 10,7 |
| 14 | Neuehrenfeld | Ehrenfeld | 54 | 21,3 |
| 15 | Zollstock | Rodenkirchen | 53 | 10,5 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 507 | 23,2 % | 30,9 |
| Ehrenfeld | 341 | 15,6 % | 14,2 |
| Mülheim | 286 | 13,1 % | 5,4 |
| Lindenthal | 266 | 12,2 % | 6,4 |
| Nippes | 255 | 11,7 % | 8,1 |
| Kalk | 209 | 9,6 % | 5,5 |
| Rodenkirchen | 164 | 7,5 % | 3,0 |
| Porz | 111 | 5,1 % | 1,4 |
| Chorweiler | 44 | 2,0 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ad74c365c9ef2bb95f143da0f5916823a4e24276/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **12–13 Uhr** (712 Fahrten). Ø Strecke heute: **1.527 m** Luftlinie, Ø Geschwindigkeit: **7,4 km/h**.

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
| 08–09 Uhr | 397 | 635,3 | 1.549 | 1.647 | 7,5 | 7,3 |
| 09–10 Uhr | 452 | 635,3 | 1.542 | 1.616 | 7,8 | 7,6 |
| 10–11 Uhr | 533 | 541,1 | 1.491 | 1.564 | 7,3 | 7,2 |
| 11–12 Uhr | 665 | 669,9 | 1.407 | 1.535 | 6,8 | 6,8 |
| 12–13 Uhr | 712 | 778,5 | 1.362 | 1.500 | 6,7 | 7,0 |
| 13–14 Uhr | 682 | 926,5 | 1.359 | 1.510 | 7,3 | 6,6 |
| 14–15 Uhr | 251 | 883,5 | 1.120 | 1.561 | 8,1 | 6,8 |
| 15–16 Uhr | 0 | 1.000,6 | – | 1.578 | – | 6,5 |
| 16–17 Uhr | 0 | 1.073,6 | – | 1.620 | – | 6,4 |
| 17–18 Uhr | 0 | 1.150,7 | – | 1.691 | – | 6,3 |
| 18–19 Uhr | 0 | 1.066,1 | – | 1.628 | – | 6,6 |
| 19–20 Uhr | 0 | 911,0 | – | 1.576 | – | 6,3 |
| 20–21 Uhr | 0 | 728,7 | – | 1.596 | – | 6,7 |
| 21–22 Uhr | 0 | 585,2 | – | 1.616 | – | 6,7 |
| 22–23 Uhr | 0 | 498,3 | – | 1.689 | – | 7,1 |
| 23–24 Uhr | 0 | 379,3 | – | 1.693 | – | 6,6 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ad74c365c9ef2bb95f143da0f5916823a4e24276/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Altstadt/Nord ↔ Neustadt/Nord | 4239 | 1,1 |
| 2 | Lindenthal ↔ Neustadt/Süd | 4065 | 1,5 |
| 3 | Lindenthal ↔ Sülz | 3945 | 1,2 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 3826 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 3504 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 3012 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 2889 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 2651 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 2533 | 1,7 |
| 10 | Ehrenfeld ↔ Lindenthal | 2398 | 2,2 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `220028` | Aldi Flittard | 11,3 Tage |
| 2 | `223736` | (H) Rheinbergstr. (R) | 11,3 Tage |
| 3 | `223713` | Teufelsbergstraße/Kallbergstraße | 11,3 Tage |
| 4 | `220777` | Birkenweg (H) | 11,3 Tage |
| 5 | `220775` | Aldi Flittard | 11,3 Tage |
| 6 | `223620` | Teufelsbergstraße/Kallbergstraße | 11,3 Tage |
| 7 | `223665` | Longericher Str/Hansenstraße | 11,3 Tage |
| 8 | `223796` | Anna-Lindh-Str. | 11,3 Tage |
| 9 | `220687` | Waldbadviertel 3 (R) | 11,3 Tage |
| 10 | `220806` | außerhalb Kölns | 11,3 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ad74c365c9ef2bb95f143da0f5916823a4e24276/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Mi 23.12. | 4.895 | 7.474,5 | 131 | 2.253 | 179 |
| Di 22.12. | 14.540 | 23.369,7 | 169 | 2.216 | 292 |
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
