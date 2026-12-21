# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-21.%20Dezember%202026%2C%2011%3A35%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 21. Dezember 2026, 11:35 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.255-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.255"> <img src="https://img.shields.io/badge/Fahrten%20heute-3.326-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 3.326"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d3cde8bc288b0e4cb9f19ead22728dbb13bc6d9b/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.255 |
| … davon an einer Station | 765 |
| … davon frei im Stadtgebiet abgestellt | 1.490 |
| … davon außerhalb der Kölner Stadtgrenze | 49 |
| Fahrten heute | 3.326 |
| Bewegte Räder heute | 1.283 |
| Gefahrene Strecke heute (Luftlinie) | 5.261,2 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.582 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,8 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,8 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 128.263 |
| Abrufe des Live-Feeds | 2.667 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d3cde8bc288b0e4cb9f19ead22728dbb13bc6d9b/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Mo, 21. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221193` | 8 | 18,6 | 5,9 |
| 2 | `224259` | 5 | 16,6 | 5,1 |
| 3 | `221392` | 5 | 15,7 | 4,4 |
| 4 | `220401` | 6 | 15,2 | 4,8 |
| 5 | `221655` | 5 | 14,5 | 7,5 |
| 6 | `224335` | 6 | 14,3 | 5,2 |
| 7 | `222256` | 8 | 13,4 | 3,2 |
| 8 | `225086` | 6 | 13,1 | 4,8 |
| 9 | `223440` | 6 | 13,0 | 4,7 |
| 10 | `224030` | 4 | 12,8 | 4,8 |

</td>
<td valign="top">

<b>Diese Woche (KW 52)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221193` | 8 | 18,6 | 5,9 |
| 2 | `224259` | 5 | 16,6 | 5,1 |
| 3 | `221392` | 5 | 15,7 | 4,4 |
| 4 | `220401` | 6 | 15,2 | 4,8 |
| 5 | `221655` | 5 | 14,5 | 7,5 |
| 6 | `224335` | 6 | 14,3 | 5,2 |
| 7 | `222256` | 8 | 13,4 | 3,2 |
| 8 | `225086` | 6 | 13,1 | 4,8 |
| 9 | `223440` | 6 | 13,0 | 4,7 |
| 10 | `224030` | 4 | 12,8 | 4,8 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222800` | 105 | 204,0 | 6,2 |
| 2 | `221705` | 112 | 199,8 | 6,8 |
| 3 | `222641` | 111 | 194,7 | 6,5 |
| 4 | `224120` | 111 | 192,1 | 5,3 |
| 5 | `224249` | 114 | 191,5 | 5,0 |
| 6 | `224678` | 122 | 191,0 | 6,0 |
| 7 | `224962` | 104 | 189,0 | 10,8 |
| 8 | `220150` | 110 | 187,2 | 7,1 |
| 9 | `224047` | 101 | 186,5 | 5,9 |
| 10 | `222126` | 105 | 186,3 | 5,0 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222800` | 105 | 204,0 | 6,2 |
| 2 | `221705` | 112 | 199,8 | 6,8 |
| 3 | `222641` | 111 | 194,7 | 6,5 |
| 4 | `224120` | 111 | 192,1 | 5,3 |
| 5 | `224249` | 114 | 191,5 | 5,0 |
| 6 | `224678` | 122 | 191,0 | 6,0 |
| 7 | `224962` | 104 | 189,0 | 10,8 |
| 8 | `220150` | 110 | 187,2 | 7,1 |
| 9 | `224047` | 101 | 186,5 | 5,9 |
| 10 | `222126` | 105 | 186,3 | 5,0 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d3cde8bc288b0e4cb9f19ead22728dbb13bc6d9b/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d3cde8bc288b0e4cb9f19ead22728dbb13bc6d9b/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d3cde8bc288b0e4cb9f19ead22728dbb13bc6d9b/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 11 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 209 | 84,7 |
| 2 | Ehrenfeld | Ehrenfeld | 137 | 36,2 |
| 3 | Mülheim | Mülheim | 126 | 17,6 |
| 4 | Lindenthal | Lindenthal | 109 | 14,3 |
| 5 | Deutz | Innenstadt | 104 | 19,6 |
| 6 | Niehl | Nippes | 91 | 7,6 |
| 7 | Kalk | Kalk | 79 | 27,2 |
| 8 | Sülz | Lindenthal | 72 | 14,0 |
| 9 | Ossendorf | Ehrenfeld | 71 | 10,4 |
| 10 | Neustadt/Nord | Innenstadt | 70 | 20,2 |
| 11 | Altstadt/Süd | Innenstadt | 68 | 29,4 |
| 12 | Bickendorf | Ehrenfeld | 59 | 25,6 |
| 13 | Neustadt/Süd | Innenstadt | 51 | 17,8 |
| 14 | Nippes | Nippes | 50 | 16,7 |
| 15 | Poll | Porz | 47 | 9,1 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 502 | 22,8 % | 30,6 |
| Ehrenfeld | 325 | 14,7 % | 13,5 |
| Mülheim | 303 | 13,7 % | 5,7 |
| Lindenthal | 294 | 13,3 % | 7,1 |
| Nippes | 249 | 11,3 % | 7,9 |
| Kalk | 236 | 10,7 % | 6,3 |
| Rodenkirchen | 155 | 7,0 % | 2,8 |
| Porz | 93 | 4,2 % | 1,2 |
| Chorweiler | 49 | 2,2 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d3cde8bc288b0e4cb9f19ead22728dbb13bc6d9b/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **09–10 Uhr** (663 Fahrten). Ø Strecke heute: **1.582 m** Luftlinie, Ø Geschwindigkeit: **8,8 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 9 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 122 | 304,2 | 1.532 | 1.843 | 8,9 | 7,1 |
| 01–02 Uhr | 96 | 199,6 | 2.087 | 1.896 | 10,0 | 7,9 |
| 02–03 Uhr | 45 | 134,2 | 2.279 | 1.987 | 7,0 | 7,0 |
| 03–04 Uhr | 33 | 100,9 | 2.458 | 1.952 | 6,5 | 7,8 |
| 04–05 Uhr | 42 | 79,9 | 1.620 | 1.899 | 6,8 | 7,1 |
| 05–06 Uhr | 71 | 98,9 | 1.443 | 1.671 | 9,8 | 6,3 |
| 06–07 Uhr | 202 | 210,4 | 1.617 | 1.457 | 8,6 | 7,0 |
| 07–08 Uhr | 582 | 510,2 | 1.502 | 1.597 | 9,3 | 8,2 |
| 08–09 Uhr | 659 | 623,7 | 1.569 | 1.668 | 8,9 | 7,4 |
| 09–10 Uhr | 663 | 627,3 | 1.626 | 1.633 | 8,8 | 7,6 |
| 10–11 Uhr | 605 | 521,7 | 1.528 | 1.565 | 8,6 | 7,4 |
| 11–12 Uhr | 206 | 651,6 | 1.369 | 1.545 | 9,2 | 6,8 |
| 12–13 Uhr | 0 | 759,7 | – | 1.520 | – | 7,0 |
| 13–14 Uhr | 0 | 918,0 | – | 1.523 | – | 6,7 |
| 14–15 Uhr | 0 | 871,9 | – | 1.582 | – | 7,1 |
| 15–16 Uhr | 0 | 990,2 | – | 1.593 | – | 6,6 |
| 16–17 Uhr | 0 | 1.044,0 | – | 1.610 | – | 6,6 |
| 17–18 Uhr | 0 | 1.144,9 | – | 1.686 | – | 6,5 |
| 18–19 Uhr | 0 | 1.070,4 | – | 1.630 | – | 6,7 |
| 19–20 Uhr | 0 | 924,4 | – | 1.591 | – | 6,4 |
| 20–21 Uhr | 0 | 737,7 | – | 1.577 | – | 6,7 |
| 21–22 Uhr | 0 | 594,4 | – | 1.626 | – | 6,7 |
| 22–23 Uhr | 0 | 501,8 | – | 1.687 | – | 7,0 |
| 23–24 Uhr | 0 | 387,2 | – | 1.684 | – | 6,5 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d3cde8bc288b0e4cb9f19ead22728dbb13bc6d9b/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 3457 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 3321 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 3259 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 3089 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 2914 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 2431 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 2367 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 2091 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 2046 | 1,7 |
| 10 | Ehrenfeld ↔ Lindenthal | 2016 | 2,2 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `224708` | (H) Auguste-Kowalski-Str. | 9,2 Tage |
| 2 | `224697` | Bensberger Marktweg / Penningsfelder Weg | 9,2 Tage |
| 3 | `222706` | Breslauer Str./Benfleetstraße | 9,2 Tage |
| 4 | `220059` | Birkenweg (H) | 9,2 Tage |
| 5 | `220052` | Longericher Str/Hansenstraße | 9,2 Tage |
| 6 | `222762` | (H) Humboldtstr | 9,2 Tage |
| 7 | `222842` | (H) Auguste-Kowalski-Str. | 9,2 Tage |
| 8 | `222819` | Bhf Stümpen - KVB | 9,2 Tage |
| 9 | `222891` | Bhf Stümpen - KVB | 9,2 Tage |
| 10 | `222744` | Klettenberg | 9,2 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d3cde8bc288b0e4cb9f19ead22728dbb13bc6d9b/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Mo 21.12. | 3.326 | 5.261,2 | 92 | 2.325 | 141 |
| So 20.12. | 10.581 | 18.290,3 | 120 | 2.271 | 293 |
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
