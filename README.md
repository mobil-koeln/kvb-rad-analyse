# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-17.%20Dezember%202026%2C%2022%3A58%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 17. Dezember 2026, 22:58 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.334-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.334"> <img src="https://img.shields.io/badge/Fahrten%20heute-16.249-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 16.249"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/bb4afe13c88901338bb61d7b19d12d0621421d74/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.334 |
| … davon an einer Station | 616 |
| … davon frei im Stadtgebiet abgestellt | 1.718 |
| … davon außerhalb der Kölner Stadtgrenze | 74 |
| Fahrten heute | 16.249 |
| Bewegte Räder heute | 1.951 |
| Gefahrene Strecke heute (Luftlinie) | 25.658,5 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.579 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,6 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,0 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 84.396 |
| Abrufe des Live-Feeds | 1.636 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/bb4afe13c88901338bb61d7b19d12d0621421d74/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Do, 17. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223333` | 20 | 48,0 | 4,6 |
| 2 | `222465` | 18 | 40,8 | 5,2 |
| 3 | `221198` | 20 | 39,9 | 4,1 |
| 4 | `220616` | 21 | 39,8 | 4,1 |
| 5 | `225014` | 15 | 38,8 | 4,2 |
| 6 | `223954` | 13 | 38,0 | 6,0 |
| 7 | `224316` | 18 | 37,3 | 4,4 |
| 8 | `221281` | 24 | 37,0 | 3,9 |
| 9 | `220249` | 12 | 36,7 | 10,2 |
| 10 | `224962` | 19 | 36,3 | 4,7 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222178` | 62 | 109,3 | 5,2 |
| 2 | `223990` | 61 | 104,6 | 4,8 |
| 3 | `221198` | 58 | 104,1 | 4,8 |
| 4 | `221993` | 59 | 103,8 | 5,7 |
| 5 | `220387` | 58 | 103,4 | 7,4 |
| 6 | `222116` | 55 | 102,7 | 6,2 |
| 7 | `222200` | 53 | 102,3 | 6,3 |
| 8 | `224696` | 57 | 102,0 | 13,4 |
| 9 | `225014` | 54 | 101,6 | 4,2 |
| 10 | `220042` | 58 | 101,5 | 5,1 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 72 | 146,7 | 6,0 |
| 2 | `224098` | 77 | 140,2 | 7,3 |
| 3 | `222712` | 73 | 134,5 | 5,5 |
| 4 | `224678` | 82 | 133,8 | 4,8 |
| 5 | `222676` | 63 | 132,2 | 8,6 |
| 6 | `224696` | 73 | 129,0 | 13,4 |
| 7 | `223009` | 78 | 127,3 | 5,0 |
| 8 | `223924` | 81 | 127,3 | 5,3 |
| 9 | `222200` | 68 | 127,1 | 6,3 |
| 10 | `222348` | 77 | 127,0 | 7,8 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 72 | 146,7 | 6,0 |
| 2 | `224098` | 77 | 140,2 | 7,3 |
| 3 | `222712` | 73 | 134,5 | 5,5 |
| 4 | `224678` | 82 | 133,8 | 4,8 |
| 5 | `222676` | 63 | 132,2 | 8,6 |
| 6 | `224696` | 73 | 129,0 | 13,4 |
| 7 | `223009` | 78 | 127,3 | 5,0 |
| 8 | `223924` | 81 | 127,3 | 5,3 |
| 9 | `222200` | 68 | 127,1 | 6,3 |
| 10 | `222348` | 77 | 127,0 | 7,8 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/bb4afe13c88901338bb61d7b19d12d0621421d74/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/bb4afe13c88901338bb61d7b19d12d0621421d74/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/bb4afe13c88901338bb61d7b19d12d0621421d74/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 11 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Mülheim | Mülheim | 145 | 20,2 |
| 2 | Ehrenfeld | Ehrenfeld | 141 | 37,3 |
| 3 | Nippes | Nippes | 128 | 42,7 |
| 4 | Sülz | Lindenthal | 96 | 18,6 |
| 5 | Neustadt/Nord | Innenstadt | 91 | 26,3 |
| 6 | Ossendorf | Ehrenfeld | 85 | 12,5 |
| 7 | Neuehrenfeld | Ehrenfeld | 82 | 32,4 |
| 8 | Altstadt/Nord | Innenstadt | 80 | 32,4 |
| 9 | Neustadt/Süd | Innenstadt | 80 | 27,9 |
| 10 | Niehl | Nippes | 78 | 6,5 |
| 11 | Altstadt/Süd | Innenstadt | 73 | 31,5 |
| 12 | Bickendorf | Ehrenfeld | 63 | 27,3 |
| 13 | Lindenthal | Lindenthal | 63 | 8,2 |
| 14 | Deutz | Innenstadt | 61 | 11,5 |
| 15 | Poll | Porz | 57 | 11,0 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Ehrenfeld | 394 | 17,4 % | 16,4 |
| Innenstadt | 385 | 17,0 % | 23,5 |
| Nippes | 343 | 15,2 % | 10,9 |
| Mülheim | 302 | 13,4 % | 5,7 |
| Lindenthal | 284 | 12,6 % | 6,8 |
| Kalk | 204 | 9,0 % | 5,4 |
| Rodenkirchen | 201 | 8,9 % | 3,7 |
| Porz | 101 | 4,5 % | 1,3 |
| Chorweiler | 46 | 2,0 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/bb4afe13c88901338bb61d7b19d12d0621421d74/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **17–18 Uhr** (1.484 Fahrten). Ø Strecke heute: **1.579 m** Luftlinie, Ø Geschwindigkeit: **7,6 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 5 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 219 | 230,2 | 1.745 | 1.803 | 6,8 | 7,3 |
| 01–02 Uhr | 119 | 159,0 | 1.953 | 1.939 | 6,7 | 8,4 |
| 02–03 Uhr | 82 | 92,2 | 2.210 | 1.944 | 6,8 | 6,5 |
| 03–04 Uhr | 60 | 74,5 | 2.048 | 1.935 | 9,7 | 8,4 |
| 04–05 Uhr | 74 | 64,0 | 1.869 | 1.919 | 4,9 | 6,7 |
| 05–06 Uhr | 98 | 96,0 | 1.593 | 1.625 | 3,8 | 5,7 |
| 06–07 Uhr | 307 | 230,8 | 1.558 | 1.459 | 7,3 | 7,1 |
| 07–08 Uhr | 808 | 561,0 | 1.494 | 1.648 | 8,2 | 8,4 |
| 08–09 Uhr | 956 | 677,0 | 1.666 | 1.674 | 8,6 | 7,3 |
| 09–10 Uhr | 901 | 658,6 | 1.627 | 1.645 | 8,5 | 7,7 |
| 10–11 Uhr | 597 | 509,6 | 1.590 | 1.547 | 7,4 | 7,4 |
| 11–12 Uhr | 781 | 657,8 | 1.451 | 1.554 | 7,1 | 7,2 |
| 12–13 Uhr | 820 | 763,0 | 1.449 | 1.526 | 6,9 | 7,1 |
| 13–14 Uhr | 1.028 | 920,2 | 1.404 | 1.522 | 7,0 | 6,8 |
| 14–15 Uhr | 1.011 | 820,2 | 1.468 | 1.612 | 7,4 | 7,3 |
| 15–16 Uhr | 1.246 | 945,0 | 1.573 | 1.600 | 7,5 | 6,2 |
| 16–17 Uhr | 1.333 | 1.035,4 | 1.653 | 1.591 | 7,6 | 6,9 |
| 17–18 Uhr | 1.484 | 1.171,0 | 1.625 | 1.732 | 7,7 | 6,6 |
| 18–19 Uhr | 1.421 | 1.073,0 | 1.644 | 1.621 | 7,1 | 6,8 |
| 19–20 Uhr | 1.132 | 926,4 | 1.607 | 1.575 | 8,1 | 6,3 |
| 20–21 Uhr | 773 | 729,0 | 1.523 | 1.565 | 8,4 | 6,5 |
| 21–22 Uhr | 619 | 605,4 | 1.649 | 1.595 | 9,1 | 6,7 |
| 22–23 Uhr | 380 | 490,6 | 1.507 | 1.690 | 9,3 | 7,3 |
| 23–24 Uhr | 0 | 328,8 | – | 1.632 | – | 6,7 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/bb4afe13c88901338bb61d7b19d12d0621421d74/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 2462 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 2369 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 2106 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 1968 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 1849 | 1,5 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 1521 | 1,1 |
| 7 | Ehrenfeld ↔ Lindenthal | 1444 | 2,2 |
| 8 | Ehrenfeld ↔ Neustadt/Nord | 1414 | 1,8 |
| 9 | Altstadt/Nord ↔ Altstadt/Süd | 1406 | 1,2 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 1298 | 1,6 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225092` | Teufelsbergstraße/Kallbergstraße | 5,6 Tage |
| 2 | `221207` | (H) Humboldtstr | 5,6 Tage |
| 3 | `221245` | Teufelsbergstraße/Kallbergstraße | 5,6 Tage |
| 4 | `221277` | Goffineweg   | 5,6 Tage |
| 5 | `220956` | Birkenweg (H) | 5,6 Tage |
| 6 | `221334` | Diepeschrather Str. (H) | 5,6 Tage |
| 7 | `224939` | Embergweg / Oderweg | 5,6 Tage |
| 8 | `224940` | Dellbrück | 5,6 Tage |
| 9 | `224946` | Birkenweg (H) | 5,6 Tage |
| 10 | `220048` | (H) Widdersdorf | 5,6 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/bb4afe13c88901338bb61d7b19d12d0621421d74/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Do 17.12. | 16.249 | 25.658,5 | 154 | 2.301 | 281 |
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
