# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-20.%20Dezember%202026%2C%2017%3A14%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 20. Dezember 2026, 17:14 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.204-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.204"> <img src="https://img.shields.io/badge/Fahrten%20heute-6.952-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 6.952"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d7d46b1e53efc38df7e8439e75029c9f43043953/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.204 |
| … davon an einer Station | 728 |
| … davon frei im Stadtgebiet abgestellt | 1.476 |
| … davon außerhalb der Kölner Stadtgrenze | 49 |
| Fahrten heute | 6.952 |
| Bewegte Räder heute | 1.539 |
| Gefahrene Strecke heute (Luftlinie) | 12.167,9 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.750 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,0 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,8 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 121.308 |
| Abrufe des Live-Feeds | 2.443 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d7d46b1e53efc38df7e8439e75029c9f43043953/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (So, 20. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220485` | 14 | 28,4 | 3,7 |
| 2 | `224899` | 12 | 28,1 | 4,2 |
| 3 | `220436` | 15 | 26,7 | 5,7 |
| 4 | `220504` | 14 | 26,0 | 3,5 |
| 5 | `223691` | 12 | 25,5 | 4,0 |
| 6 | `221584` | 12 | 24,8 | 7,7 |
| 7 | `220613` | 12 | 24,7 | 3,2 |
| 8 | `223499` | 10 | 24,4 | 7,2 |
| 9 | `222363` | 7 | 23,9 | 7,8 |
| 10 | `224668` | 12 | 23,9 | 4,3 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222800` | 91 | 175,4 | 5,2 |
| 2 | `221993` | 94 | 161,1 | 5,7 |
| 3 | `224962` | 92 | 158,9 | 4,8 |
| 4 | `221705` | 90 | 158,0 | 6,8 |
| 5 | `224120` | 90 | 157,2 | 5,3 |
| 6 | `222225` | 88 | 154,9 | 6,4 |
| 7 | `224678` | 96 | 154,2 | 6,0 |
| 8 | `220485` | 84 | 152,8 | 4,6 |
| 9 | `222178` | 86 | 150,9 | 5,2 |
| 10 | `224047` | 84 | 150,9 | 5,2 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222800` | 99 | 191,6 | 6,2 |
| 2 | `221705` | 107 | 189,7 | 6,8 |
| 3 | `224120` | 108 | 188,1 | 5,3 |
| 4 | `224678` | 118 | 187,2 | 6,0 |
| 5 | `224249` | 110 | 185,9 | 5,0 |
| 6 | `222641` | 101 | 182,7 | 6,5 |
| 7 | `224962` | 102 | 181,8 | 10,8 |
| 8 | `222126` | 100 | 179,6 | 5,0 |
| 9 | `223009` | 110 | 175,5 | 5,0 |
| 10 | `222712` | 103 | 175,2 | 5,5 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222800` | 99 | 191,6 | 6,2 |
| 2 | `221705` | 107 | 189,7 | 6,8 |
| 3 | `224120` | 108 | 188,1 | 5,3 |
| 4 | `224678` | 118 | 187,2 | 6,0 |
| 5 | `224249` | 110 | 185,9 | 5,0 |
| 6 | `222641` | 101 | 182,7 | 6,5 |
| 7 | `224962` | 102 | 181,8 | 10,8 |
| 8 | `222126` | 100 | 179,6 | 5,0 |
| 9 | `223009` | 110 | 175,5 | 5,0 |
| 10 | `222712` | 103 | 175,2 | 5,5 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d7d46b1e53efc38df7e8439e75029c9f43043953/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d7d46b1e53efc38df7e8439e75029c9f43043953/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d7d46b1e53efc38df7e8439e75029c9f43043953/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 169 | 68,5 |
| 2 | Mülheim | Mülheim | 124 | 17,3 |
| 3 | Neustadt/Nord | Innenstadt | 108 | 31,2 |
| 4 | Ehrenfeld | Ehrenfeld | 106 | 28,0 |
| 5 | Deutz | Innenstadt | 95 | 17,9 |
| 6 | Sülz | Lindenthal | 89 | 17,3 |
| 7 | Altstadt/Süd | Innenstadt | 79 | 34,1 |
| 8 | Ossendorf | Ehrenfeld | 79 | 11,6 |
| 9 | Niehl | Nippes | 78 | 6,5 |
| 10 | Kalk | Kalk | 65 | 22,3 |
| 11 | Neustadt/Süd | Innenstadt | 63 | 22,0 |
| 12 | Poll | Porz | 57 | 11,0 |
| 13 | Nippes | Nippes | 52 | 17,3 |
| 14 | Bickendorf | Ehrenfeld | 51 | 22,1 |
| 15 | Höhenhaus | Mülheim | 48 | 9,3 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 514 | 23,9 % | 31,3 |
| Mülheim | 296 | 13,7 % | 5,6 |
| Ehrenfeld | 291 | 13,5 % | 12,1 |
| Lindenthal | 275 | 12,8 % | 6,6 |
| Nippes | 260 | 12,1 % | 8,2 |
| Kalk | 232 | 10,8 % | 6,2 |
| Rodenkirchen | 139 | 6,5 % | 2,6 |
| Porz | 100 | 4,6 % | 1,3 |
| Chorweiler | 48 | 2,2 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d7d46b1e53efc38df7e8439e75029c9f43043953/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **14–15 Uhr** (840 Fahrten). Ø Strecke heute: **1.750 m** Luftlinie, Ø Geschwindigkeit: **8,0 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 8 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 489 | 277,9 | 2.026 | 1.797 | 7,3 | 7,1 |
| 01–02 Uhr | 300 | 185,3 | 1.801 | 1.918 | 6,6 | 8,2 |
| 02–03 Uhr | 268 | 115,1 | 2.062 | 1.963 | 6,8 | 7,0 |
| 03–04 Uhr | 187 | 88,6 | 1.972 | 1.946 | 6,0 | 8,6 |
| 04–05 Uhr | 123 | 73,7 | 1.707 | 1.944 | 8,6 | 6,8 |
| 05–06 Uhr | 101 | 98,6 | 2.055 | 1.615 | 10,1 | 5,9 |
| 06–07 Uhr | 85 | 228,3 | 1.436 | 1.458 | 8,0 | 7,0 |
| 07–08 Uhr | 74 | 564,8 | 1.475 | 1.599 | 9,8 | 8,1 |
| 08–09 Uhr | 164 | 681,0 | 1.628 | 1.669 | 7,6 | 7,4 |
| 09–10 Uhr | 311 | 666,8 | 1.640 | 1.632 | 8,1 | 7,8 |
| 10–11 Uhr | 467 | 528,4 | 1.705 | 1.549 | 8,3 | 7,4 |
| 11–12 Uhr | 558 | 663,1 | 1.673 | 1.532 | 7,6 | 6,8 |
| 12–13 Uhr | 673 | 770,4 | 1.741 | 1.496 | 8,4 | 6,9 |
| 13–14 Uhr | 712 | 943,8 | 1.814 | 1.495 | 8,4 | 6,6 |
| 14–15 Uhr | 840 | 875,8 | 1.707 | 1.568 | 8,5 | 7,0 |
| 15–16 Uhr | 813 | 1.011,8 | 1.708 | 1.582 | 8,6 | 6,6 |
| 16–17 Uhr | 757 | 1.071,4 | 1.658 | 1.595 | 8,8 | 6,5 |
| 17–18 Uhr | 30 | 1.186,2 | 640 | 1.686 | 9,3 | 6,5 |
| 18–19 Uhr | 0 | 1.118,2 | – | 1.624 | – | 6,6 |
| 19–20 Uhr | 0 | 963,9 | – | 1.588 | – | 6,4 |
| 20–21 Uhr | 0 | 767,8 | – | 1.578 | – | 6,6 |
| 21–22 Uhr | 0 | 623,4 | – | 1.622 | – | 6,6 |
| 22–23 Uhr | 0 | 521,6 | – | 1.697 | – | 6,9 |
| 23–24 Uhr | 0 | 402,4 | – | 1.682 | – | 6,4 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d7d46b1e53efc38df7e8439e75029c9f43043953/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 3311 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 3167 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 3067 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 2928 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 2757 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 2294 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 2238 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 1980 | 1,2 |
| 9 | Ehrenfeld ↔ Lindenthal | 1937 | 2,2 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 1934 | 1,7 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225035` | (H) Humboldtstr | 8,4 Tage |
| 2 | `225092` | Teufelsbergstraße/Kallbergstraße | 8,4 Tage |
| 3 | `221889` | Birkenweg (H) | 8,4 Tage |
| 4 | `221880` | Klettenberg | 8,4 Tage |
| 5 | `223995` | Fühlinger See/Stallagsbergweg | 8,4 Tage |
| 6 | `220149` | (H) Auguste-Kowalski-Str. | 8,4 Tage |
| 7 | `221917` | Rodenkirchenbad (R) | 8,4 Tage |
| 8 | `224007` | (H) Flehbachstraße (R) | 8,4 Tage |
| 9 | `223176` | Anna-Lindh-Str. | 8,4 Tage |
| 10 | `220224` | Birkenweg (H) | 8,4 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d7d46b1e53efc38df7e8439e75029c9f43043953/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| So 20.12. | 6.952 | 12.167,9 | 99 | 2.275 | 210 |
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
