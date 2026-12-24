# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-24.%20Dezember%202026%2C%2013%3A01%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 24. Dezember 2026, 13:01 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.222-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.222"> <img src="https://img.shields.io/badge/Fahrten%20heute-2.058-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 2.058"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/beaac777f066922d15417fe9b29f7dd32fc8a150/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.222 |
| … davon an einer Station | 799 |
| … davon frei im Stadtgebiet abgestellt | 1.423 |
| … davon außerhalb der Kölner Stadtgrenze | 45 |
| Fahrten heute | 2.058 |
| Bewegte Räder heute | 918 |
| Gefahrene Strecke heute (Luftlinie) | 2.952,6 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.435 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 6,9 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,6 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 165.011 |
| Abrufe des Live-Feeds | 3.559 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/beaac777f066922d15417fe9b29f7dd32fc8a150/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Do, 24. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223588` | 7 | 16,4 | 4,7 |
| 2 | `220281` | 4 | 16,4 | 6,7 |
| 3 | `224674` | 6 | 15,9 | 4,8 |
| 4 | `221968` | 4 | 15,5 | 8,2 |
| 5 | `221261` | 6 | 12,3 | 2,7 |
| 6 | `222003` | 5 | 12,0 | 5,1 |
| 7 | `221309` | 3 | 11,9 | 4,8 |
| 8 | `220558` | 6 | 11,7 | 2,6 |
| 9 | `224881` | 4 | 10,9 | 5,7 |
| 10 | `223924` | 7 | 10,8 | 2,9 |

</td>
<td valign="top">

<b>Diese Woche (KW 52)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224084` | 44 | 91,9 | 4,8 |
| 2 | `221479` | 43 | 88,0 | 5,5 |
| 3 | `223638` | 50 | 86,4 | 6,0 |
| 4 | `220213` | 43 | 82,5 | 4,8 |
| 5 | `224584` | 44 | 82,2 | 5,8 |
| 6 | `224411` | 55 | 82,1 | 4,2 |
| 7 | `224915` | 42 | 79,5 | 7,1 |
| 8 | `223946` | 50 | 79,3 | 7,0 |
| 9 | `223461` | 45 | 77,7 | 5,3 |
| 10 | `224886` | 54 | 77,6 | 5,2 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `225082` | 140 | 247,4 | 7,0 |
| 2 | `220213` | 135 | 244,8 | 6,8 |
| 3 | `221479` | 140 | 244,6 | 5,5 |
| 4 | `222641` | 139 | 242,3 | 6,5 |
| 5 | `221671` | 141 | 231,5 | 5,1 |
| 6 | `224084` | 122 | 230,7 | 5,2 |
| 7 | `222800` | 118 | 230,1 | 6,2 |
| 8 | `224249` | 141 | 229,5 | 5,7 |
| 9 | `223943` | 132 | 229,0 | 6,6 |
| 10 | `222712` | 132 | 228,5 | 8,4 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `225082` | 140 | 247,4 | 7,0 |
| 2 | `220213` | 135 | 244,8 | 6,8 |
| 3 | `221479` | 140 | 244,6 | 5,5 |
| 4 | `222641` | 139 | 242,3 | 6,5 |
| 5 | `221671` | 141 | 231,5 | 5,1 |
| 6 | `224084` | 122 | 230,7 | 5,2 |
| 7 | `222800` | 118 | 230,1 | 6,2 |
| 8 | `224249` | 141 | 229,5 | 5,7 |
| 9 | `223943` | 132 | 229,0 | 6,6 |
| 10 | `222712` | 132 | 228,5 | 8,4 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/beaac777f066922d15417fe9b29f7dd32fc8a150/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/beaac777f066922d15417fe9b29f7dd32fc8a150/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/beaac777f066922d15417fe9b29f7dd32fc8a150/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 176 | 71,3 |
| 2 | Ehrenfeld | Ehrenfeld | 137 | 36,2 |
| 3 | Mülheim | Mülheim | 115 | 16,1 |
| 4 | Niehl | Nippes | 103 | 8,6 |
| 5 | Deutz | Innenstadt | 80 | 15,1 |
| 6 | Ossendorf | Ehrenfeld | 77 | 11,3 |
| 7 | Poll | Porz | 68 | 13,1 |
| 8 | Sülz | Lindenthal | 66 | 12,8 |
| 9 | Kalk | Kalk | 66 | 22,7 |
| 10 | Neuehrenfeld | Ehrenfeld | 63 | 24,9 |
| 11 | Lindenthal | Lindenthal | 55 | 7,2 |
| 12 | Müngersdorf | Lindenthal | 53 | 10,5 |
| 13 | Zollstock | Rodenkirchen | 53 | 10,5 |
| 14 | Bickendorf | Ehrenfeld | 53 | 23,0 |
| 15 | Altstadt/Süd | Innenstadt | 49 | 21,2 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 394 | 18,1 % | 24,0 |
| Ehrenfeld | 368 | 16,9 % | 15,3 |
| Nippes | 290 | 13,3 % | 9,2 |
| Lindenthal | 284 | 13,0 % | 6,8 |
| Mülheim | 274 | 12,6 % | 5,2 |
| Kalk | 231 | 10,6 % | 6,1 |
| Rodenkirchen | 179 | 8,2 % | 3,3 |
| Porz | 112 | 5,1 % | 1,4 |
| Chorweiler | 45 | 2,1 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/beaac777f066922d15417fe9b29f7dd32fc8a150/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **11–12 Uhr** (393 Fahrten). Ø Strecke heute: **1.435 m** Luftlinie, Ø Geschwindigkeit: **6,9 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 12 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 209 | 275,4 | 1.804 | 1.813 | 6,1 | 7,3 |
| 01–02 Uhr | 186 | 183,8 | 1.841 | 1.942 | 7,4 | 7,8 |
| 02–03 Uhr | 129 | 118,1 | 2.144 | 2.038 | 9,0 | 7,1 |
| 03–04 Uhr | 69 | 89,4 | 1.931 | 1.983 | 8,3 | 7,8 |
| 04–05 Uhr | 55 | 71,7 | 1.815 | 1.872 | 7,2 | 7,3 |
| 05–06 Uhr | 39 | 89,8 | 1.904 | 1.655 | 9,5 | 6,6 |
| 06–07 Uhr | 41 | 201,2 | 1.333 | 1.487 | 10,8 | 6,8 |
| 07–08 Uhr | 73 | 506,0 | 1.218 | 1.595 | 7,3 | 8,1 |
| 08–09 Uhr | 111 | 615,6 | 1.103 | 1.642 | 5,4 | 7,2 |
| 09–10 Uhr | 190 | 620,0 | 1.310 | 1.611 | 6,6 | 7,6 |
| 10–11 Uhr | 204 | 540,4 | 1.262 | 1.558 | 5,8 | 7,3 |
| 11–12 Uhr | 393 | 669,6 | 1.200 | 1.524 | 6,2 | 6,7 |
| 12–13 Uhr | 359 | 773,3 | 1.129 | 1.489 | 7,5 | 6,9 |
| 13–14 Uhr | 0 | 906,8 | – | 1.501 | – | 6,6 |
| 14–15 Uhr | 0 | 856,3 | – | 1.551 | – | 6,7 |
| 15–16 Uhr | 0 | 963,2 | – | 1.565 | – | 6,5 |
| 16–17 Uhr | 0 | 1.041,9 | – | 1.619 | – | 6,4 |
| 17–18 Uhr | 0 | 1.111,8 | – | 1.684 | – | 6,3 |
| 18–19 Uhr | 0 | 1.028,8 | – | 1.620 | – | 6,7 |
| 19–20 Uhr | 0 | 875,4 | – | 1.566 | – | 6,3 |
| 20–21 Uhr | 0 | 706,9 | – | 1.606 | – | 6,6 |
| 21–22 Uhr | 0 | 567,8 | – | 1.604 | – | 6,7 |
| 22–23 Uhr | 0 | 481,6 | – | 1.673 | – | 7,0 |
| 23–24 Uhr | 0 | 370,5 | – | 1.688 | – | 6,7 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/beaac777f066922d15417fe9b29f7dd32fc8a150/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Altstadt/Nord ↔ Neustadt/Nord | 4442 | 1,1 |
| 2 | Lindenthal ↔ Neustadt/Süd | 4162 | 1,5 |
| 3 | Lindenthal ↔ Sülz | 4046 | 1,2 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 3974 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 3622 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 3178 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 3021 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 2768 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 2608 | 1,7 |
| 10 | Ehrenfeld ↔ Lindenthal | 2449 | 2,2 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `224993` | Buchforst | 12,2 Tage |
| 2 | `224946` | Birkenweg (H) | 12,2 Tage |
| 3 | `225092` | Teufelsbergstraße/Kallbergstraße | 12,2 Tage |
| 4 | `220059` | Birkenweg (H) | 12,2 Tage |
| 5 | `224994` | Bhf Stümpen - KVB | 12,2 Tage |
| 6 | `220190` | Birkenweg (H) | 12,2 Tage |
| 7 | `220996` | (H) Humboldtstr | 12,2 Tage |
| 8 | `221024` | Merkenich | 12,2 Tage |
| 9 | `224383` | Bhf Stümpen - KVB | 12,2 Tage |
| 10 | `224423` | Birkenweg (H) | 12,2 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/beaac777f066922d15417fe9b29f7dd32fc8a150/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Do 24.12. | 2.058 | 2.952,6 | 135 | 2.272 | 159 |
| Mi 23.12. | 9.658 | 14.618,5 | 142 | 2.231 | 291 |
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
