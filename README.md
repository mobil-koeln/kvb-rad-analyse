# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-21.%20Dezember%202026%2C%2013%3A55%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 21. Dezember 2026, 13:55 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.145-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.145"> <img src="https://img.shields.io/badge/Fahrten%20heute-5.258-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 5.258"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/89fa675b286c434c2d4550773c4e5f780a93e2dc/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.145 |
| … davon an einer Station | 763 |
| … davon frei im Stadtgebiet abgestellt | 1.382 |
| … davon außerhalb der Kölner Stadtgrenze | 49 |
| Fahrten heute | 5.258 |
| Bewegte Räder heute | 1.436 |
| Gefahrene Strecke heute (Luftlinie) | 8.038,3 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.529 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,4 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,9 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 130.196 |
| Abrufe des Live-Feeds | 2.695 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/89fa675b286c434c2d4550773c4e5f780a93e2dc/docs/images/top-raeder.svg" width="800"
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
| 1 | `224259` | 9 | 22,9 | 5,1 |
| 2 | `221193` | 11 | 21,9 | 5,9 |
| 3 | `224562` | 9 | 21,6 | 4,8 |
| 4 | `224982` | 6 | 20,6 | 6,9 |
| 5 | `221110` | 8 | 20,1 | 5,9 |
| 6 | `224865` | 8 | 20,1 | 4,0 |
| 7 | `223638` | 12 | 19,9 | 3,3 |
| 8 | `225086` | 9 | 19,8 | 4,8 |
| 9 | `220758` | 10 | 19,7 | 3,9 |
| 10 | `224335` | 8 | 19,0 | 5,2 |

</td>
<td valign="top">

<b>Diese Woche (KW 52)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224259` | 9 | 22,9 | 5,1 |
| 2 | `221193` | 11 | 21,9 | 5,9 |
| 3 | `224562` | 9 | 21,6 | 4,8 |
| 4 | `224982` | 6 | 20,6 | 6,9 |
| 5 | `221110` | 8 | 20,1 | 5,9 |
| 6 | `224865` | 8 | 20,1 | 4,0 |
| 7 | `223638` | 12 | 19,9 | 3,3 |
| 8 | `225086` | 9 | 19,8 | 4,8 |
| 9 | `220758` | 10 | 19,7 | 3,9 |
| 10 | `224335` | 8 | 19,0 | 5,2 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222800` | 109 | 210,3 | 6,2 |
| 2 | `222641` | 114 | 203,3 | 6,5 |
| 3 | `221705` | 112 | 199,8 | 6,8 |
| 4 | `224120` | 112 | 193,0 | 5,3 |
| 5 | `224678` | 123 | 191,6 | 6,0 |
| 6 | `224249` | 114 | 191,5 | 5,0 |
| 7 | `222126` | 107 | 191,2 | 5,0 |
| 8 | `224962` | 106 | 190,3 | 10,8 |
| 9 | `220150` | 111 | 188,2 | 7,1 |
| 10 | `224047` | 101 | 186,5 | 5,9 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222800` | 109 | 210,3 | 6,2 |
| 2 | `222641` | 114 | 203,3 | 6,5 |
| 3 | `221705` | 112 | 199,8 | 6,8 |
| 4 | `224120` | 112 | 193,0 | 5,3 |
| 5 | `224678` | 123 | 191,6 | 6,0 |
| 6 | `224249` | 114 | 191,5 | 5,0 |
| 7 | `222126` | 107 | 191,2 | 5,0 |
| 8 | `224962` | 106 | 190,3 | 10,8 |
| 9 | `220150` | 111 | 188,2 | 7,1 |
| 10 | `224047` | 101 | 186,5 | 5,9 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/89fa675b286c434c2d4550773c4e5f780a93e2dc/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/89fa675b286c434c2d4550773c4e5f780a93e2dc/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/89fa675b286c434c2d4550773c4e5f780a93e2dc/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 11 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 180 | 72,9 |
| 2 | Ehrenfeld | Ehrenfeld | 125 | 33,0 |
| 3 | Mülheim | Mülheim | 116 | 16,2 |
| 4 | Deutz | Innenstadt | 102 | 19,2 |
| 5 | Niehl | Nippes | 90 | 7,5 |
| 6 | Neustadt/Nord | Innenstadt | 82 | 23,7 |
| 7 | Lindenthal | Lindenthal | 82 | 10,7 |
| 8 | Ossendorf | Ehrenfeld | 79 | 11,6 |
| 9 | Altstadt/Süd | Innenstadt | 77 | 33,3 |
| 10 | Kalk | Kalk | 72 | 24,7 |
| 11 | Sülz | Lindenthal | 63 | 12,2 |
| 12 | Bickendorf | Ehrenfeld | 58 | 25,1 |
| 13 | Neustadt/Süd | Innenstadt | 53 | 18,5 |
| 14 | Höhenhaus | Mülheim | 48 | 9,3 |
| 15 | Poll | Porz | 47 | 9,1 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 494 | 23,6 % | 30,1 |
| Ehrenfeld | 325 | 15,5 % | 13,5 |
| Mülheim | 289 | 13,8 % | 5,5 |
| Lindenthal | 250 | 11,9 % | 6,0 |
| Nippes | 243 | 11,6 % | 7,7 |
| Kalk | 222 | 10,6 % | 5,9 |
| Rodenkirchen | 132 | 6,3 % | 2,4 |
| Porz | 92 | 4,4 % | 1,2 |
| Chorweiler | 49 | 2,3 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/89fa675b286c434c2d4550773c4e5f780a93e2dc/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **12–13 Uhr** (847 Fahrten). Ø Strecke heute: **1.529 m** Luftlinie, Ø Geschwindigkeit: **8,4 km/h**.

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
| 09–10 Uhr | 664 | 627,3 | 1.626 | 1.633 | 8,6 | 7,6 |
| 10–11 Uhr | 609 | 521,7 | 1.535 | 1.565 | 8,3 | 7,4 |
| 11–12 Uhr | 655 | 651,6 | 1.556 | 1.545 | 8,0 | 6,8 |
| 12–13 Uhr | 847 | 759,7 | 1.395 | 1.520 | 7,7 | 7,0 |
| 13–14 Uhr | 631 | 918,0 | 1.342 | 1.523 | 8,3 | 6,7 |
| 14–15 Uhr | 0 | 872,0 | – | 1.582 | – | 7,0 |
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/89fa675b286c434c2d4550773c4e5f780a93e2dc/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 3529 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 3376 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 3327 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 3143 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 2958 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 2453 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 2413 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 2141 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 2066 | 1,7 |
| 10 | Ehrenfeld ↔ Lindenthal | 2049 | 2,2 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225039` | Lindenthal | 9,3 Tage |
| 2 | `225035` | (H) Humboldtstr | 9,3 Tage |
| 3 | `225010` | Klettenberg | 9,3 Tage |
| 4 | `220052` | Longericher Str/Hansenstraße | 9,3 Tage |
| 5 | `220059` | Birkenweg (H) | 9,3 Tage |
| 6 | `224996` | Rodenkirchenbad (R) | 9,3 Tage |
| 7 | `224994` | Bhf Stümpen - KVB | 9,3 Tage |
| 8 | `224993` | Buchforst | 9,3 Tage |
| 9 | `221024` | Merkenich | 9,3 Tage |
| 10 | `223880` | (H) Auguste-Kowalski-Str. | 9,3 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/89fa675b286c434c2d4550773c4e5f780a93e2dc/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Mo 21.12. | 5.258 | 8.038,3 | 98 | 2.307 | 169 |
| So 20.12. | 10.582 | 18.291,0 | 120 | 2.271 | 293 |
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
