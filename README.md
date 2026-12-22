# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-22.%20Dezember%202026%2C%2014%3A32%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 22. Dezember 2026, 14:32 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.168-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.168"> <img src="https://img.shields.io/badge/Fahrten%20heute-6.370-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 6.370"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a62906fb2ec90516e43e1fa22ce98aef04660f4a/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.168 |
| … davon an einer Station | 736 |
| … davon frei im Stadtgebiet abgestellt | 1.432 |
| … davon außerhalb der Kölner Stadtgrenze | 48 |
| Fahrten heute | 6.370 |
| Bewegte Räder heute | 1.516 |
| Gefahrene Strecke heute (Luftlinie) | 9.646,7 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.514 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,1 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,7 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 145.112 |
| Abrufe des Live-Feeds | 2.994 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a62906fb2ec90516e43e1fa22ce98aef04660f4a/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Di, 22. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223151` | 13 | 28,1 | 3,9 |
| 2 | `222962` | 10 | 25,5 | 5,4 |
| 3 | `221653` | 5 | 25,3 | 6,8 |
| 4 | `222371` | 9 | 23,6 | 5,4 |
| 5 | `220822` | 13 | 23,1 | 4,8 |
| 6 | `225023` | 9 | 23,0 | 6,8 |
| 7 | `223005` | 9 | 22,9 | 4,3 |
| 8 | `223434` | 12 | 22,7 | 4,0 |
| 9 | `223663` | 13 | 22,0 | 3,6 |
| 10 | `222208` | 12 | 21,0 | 4,2 |

</td>
<td valign="top">

<b>Diese Woche (KW 52)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223638` | 30 | 53,9 | 3,6 |
| 2 | `223151` | 30 | 53,8 | 5,3 |
| 3 | `224982` | 21 | 51,0 | 6,9 |
| 4 | `225083` | 26 | 50,9 | 3,6 |
| 5 | `220213` | 26 | 50,7 | 4,8 |
| 6 | `224259` | 23 | 48,9 | 5,1 |
| 7 | `223124` | 20 | 46,9 | 6,5 |
| 8 | `225105` | 29 | 46,7 | 4,7 |
| 9 | `221653` | 14 | 45,7 | 8,4 |
| 10 | `221310` | 24 | 45,4 | 3,9 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222800` | 117 | 227,5 | 6,2 |
| 2 | `222641` | 126 | 219,6 | 6,5 |
| 3 | `220213` | 118 | 213,1 | 6,8 |
| 4 | `225082` | 124 | 209,7 | 5,1 |
| 5 | `220150` | 121 | 206,6 | 7,1 |
| 6 | `223943` | 119 | 206,2 | 6,6 |
| 7 | `221705` | 118 | 205,7 | 6,8 |
| 8 | `224120` | 120 | 204,7 | 5,3 |
| 9 | `224249` | 126 | 204,6 | 5,1 |
| 10 | `222178` | 118 | 203,2 | 5,2 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222800` | 117 | 227,5 | 6,2 |
| 2 | `222641` | 126 | 219,6 | 6,5 |
| 3 | `220213` | 118 | 213,1 | 6,8 |
| 4 | `225082` | 124 | 209,7 | 5,1 |
| 5 | `220150` | 121 | 206,6 | 7,1 |
| 6 | `223943` | 119 | 206,2 | 6,6 |
| 7 | `221705` | 118 | 205,7 | 6,8 |
| 8 | `224120` | 120 | 204,7 | 5,3 |
| 9 | `224249` | 126 | 204,6 | 5,1 |
| 10 | `222178` | 118 | 203,2 | 5,2 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a62906fb2ec90516e43e1fa22ce98aef04660f4a/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a62906fb2ec90516e43e1fa22ce98aef04660f4a/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a62906fb2ec90516e43e1fa22ce98aef04660f4a/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 9 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 168 | 68,1 |
| 2 | Mülheim | Mülheim | 119 | 16,6 |
| 3 | Ehrenfeld | Ehrenfeld | 111 | 29,3 |
| 4 | Niehl | Nippes | 86 | 7,2 |
| 5 | Deutz | Innenstadt | 82 | 15,5 |
| 6 | Neustadt/Süd | Innenstadt | 79 | 27,6 |
| 7 | Lindenthal | Lindenthal | 76 | 9,9 |
| 8 | Ossendorf | Ehrenfeld | 75 | 11,0 |
| 9 | Kalk | Kalk | 72 | 24,7 |
| 10 | Altstadt/Süd | Innenstadt | 66 | 28,5 |
| 11 | Neustadt/Nord | Innenstadt | 64 | 18,5 |
| 12 | Sülz | Lindenthal | 62 | 12,0 |
| 13 | Poll | Porz | 58 | 11,2 |
| 14 | Bickendorf | Ehrenfeld | 57 | 24,7 |
| 15 | Höhenhaus | Mülheim | 52 | 10,1 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 459 | 21,7 % | 28,0 |
| Ehrenfeld | 326 | 15,4 % | 13,5 |
| Mülheim | 293 | 13,8 % | 5,6 |
| Nippes | 258 | 12,2 % | 8,2 |
| Lindenthal | 248 | 11,7 % | 6,0 |
| Kalk | 233 | 11,0 % | 6,2 |
| Rodenkirchen | 158 | 7,5 % | 2,9 |
| Porz | 105 | 5,0 % | 1,3 |
| Chorweiler | 40 | 1,9 % | 0,6 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a62906fb2ec90516e43e1fa22ce98aef04660f4a/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **13–14 Uhr** (980 Fahrten). Ø Strecke heute: **1.514 m** Luftlinie, Ø Geschwindigkeit: **8,1 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 10 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 206 | 284,0 | 1.800 | 1.828 | 9,0 | 7,2 |
| 01–02 Uhr | 134 | 188,1 | 2.055 | 1.907 | 7,7 | 8,0 |
| 02–03 Uhr | 52 | 124,3 | 2.084 | 1.999 | 5,6 | 7,0 |
| 03–04 Uhr | 53 | 93,3 | 1.972 | 1.972 | 8,9 | 7,8 |
| 04–05 Uhr | 51 | 75,7 | 1.672 | 1.881 | 9,3 | 7,1 |
| 05–06 Uhr | 72 | 95,8 | 1.623 | 1.652 | 6,2 | 6,5 |
| 06–07 Uhr | 189 | 209,7 | 1.497 | 1.473 | 9,5 | 6,7 |
| 07–08 Uhr | 621 | 517,4 | 1.631 | 1.586 | 9,5 | 8,3 |
| 08–09 Uhr | 709 | 627,7 | 1.549 | 1.658 | 9,1 | 7,2 |
| 09–10 Uhr | 676 | 631,2 | 1.461 | 1.632 | 7,9 | 7,5 |
| 10–11 Uhr | 641 | 531,1 | 1.571 | 1.563 | 8,1 | 7,2 |
| 11–12 Uhr | 846 | 652,1 | 1.440 | 1.546 | 7,4 | 6,8 |
| 12–13 Uhr | 875 | 768,6 | 1.442 | 1.507 | 7,4 | 7,1 |
| 13–14 Uhr | 980 | 919,7 | 1.430 | 1.517 | 7,9 | 6,5 |
| 14–15 Uhr | 265 | 881,8 | 1.192 | 1.573 | 9,4 | 6,9 |
| 15–16 Uhr | 0 | 994,2 | – | 1.586 | – | 6,5 |
| 16–17 Uhr | 0 | 1.057,0 | – | 1.601 | – | 6,5 |
| 17–18 Uhr | 0 | 1.144,4 | – | 1.681 | – | 6,3 |
| 18–19 Uhr | 0 | 1.072,9 | – | 1.622 | – | 6,6 |
| 19–20 Uhr | 0 | 918,2 | – | 1.579 | – | 6,3 |
| 20–21 Uhr | 0 | 727,8 | – | 1.573 | – | 6,7 |
| 21–22 Uhr | 0 | 587,3 | – | 1.620 | – | 6,8 |
| 22–23 Uhr | 0 | 497,2 | – | 1.689 | – | 7,1 |
| 23–24 Uhr | 0 | 381,8 | – | 1.684 | – | 6,6 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a62906fb2ec90516e43e1fa22ce98aef04660f4a/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 3863 | 1,5 |
| 2 | Altstadt/Nord ↔ Neustadt/Nord | 3808 | 1,1 |
| 3 | Lindenthal ↔ Sülz | 3726 | 1,2 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 3548 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 3276 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 2743 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 2657 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 2423 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 2324 | 1,7 |
| 10 | Ehrenfeld ↔ Lindenthal | 2247 | 2,2 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `221024` | Merkenich | 10,3 Tage |
| 2 | `224538` | Longericher Str/Hansenstraße | 10,3 Tage |
| 3 | `224539` | Merkenich | 10,3 Tage |
| 4 | `221059` | Anna-Lindh-Str. | 10,3 Tage |
| 5 | `220687` | Waldbadviertel 3 (R) | 10,3 Tage |
| 6 | `220705` | Bhf Stümpen - KVB | 10,3 Tage |
| 7 | `220690` | Birkenweg (H) | 10,3 Tage |
| 8 | `220996` | (H) Humboldtstr | 10,3 Tage |
| 9 | `220625` | Bensberger Marktweg / Penningsfelder Weg | 10,3 Tage |
| 10 | `223620` | Teufelsbergstraße/Kallbergstraße | 10,3 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a62906fb2ec90516e43e1fa22ce98aef04660f4a/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Di 22.12. | 6.370 | 9.646,7 | 110 | 2.256 | 177 |
| Mo 21.12. | 13.803 | 21.361,7 | 125 | 2.235 | 291 |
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
