# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-17.%20Dezember%202026%2C%2023%3A53%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 17. Dezember 2026, 23:53 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.369-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.369"> <img src="https://img.shields.io/badge/Fahrten%20heute-16.643-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 16.643"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ced6772b9c6f0bdfee7351325ea0caf86501126e/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.369 |
| … davon an einer Station | 626 |
| … davon frei im Stadtgebiet abgestellt | 1.743 |
| … davon außerhalb der Kölner Stadtgrenze | 74 |
| Fahrten heute | 16.643 |
| Bewegte Räder heute | 1.958 |
| Gefahrene Strecke heute (Luftlinie) | 26.395,6 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.586 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,6 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,0 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 84.790 |
| Abrufe des Live-Feeds | 1.647 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ced6772b9c6f0bdfee7351325ea0caf86501126e/docs/images/top-raeder.svg" width="800"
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
| 2 | `222465` | 19 | 43,3 | 5,2 |
| 3 | `224316` | 20 | 41,3 | 4,4 |
| 4 | `221198` | 20 | 39,9 | 4,1 |
| 5 | `220616` | 21 | 39,8 | 4,1 |
| 6 | `225014` | 15 | 38,8 | 4,2 |
| 7 | `220857` | 20 | 38,7 | 5,8 |
| 8 | `223954` | 13 | 38,0 | 6,0 |
| 9 | `221281` | 24 | 37,0 | 3,9 |
| 10 | `224728` | 16 | 37,0 | 5,9 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222178` | 63 | 113,8 | 5,2 |
| 2 | `221993` | 60 | 105,0 | 5,7 |
| 3 | `222116` | 56 | 105,0 | 6,2 |
| 4 | `223990` | 61 | 104,6 | 4,8 |
| 5 | `222200` | 54 | 104,4 | 6,3 |
| 6 | `221198` | 58 | 104,1 | 4,8 |
| 7 | `220387` | 58 | 103,4 | 7,4 |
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
| 6 | `223009` | 80 | 131,0 | 5,0 |
| 7 | `222178` | 77 | 129,2 | 5,2 |
| 8 | `222200` | 69 | 129,2 | 6,3 |
| 9 | `224696` | 73 | 129,0 | 13,4 |
| 10 | `223924` | 81 | 127,3 | 5,3 |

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
| 6 | `223009` | 80 | 131,0 | 5,0 |
| 7 | `222178` | 77 | 129,2 | 5,2 |
| 8 | `222200` | 69 | 129,2 | 6,3 |
| 9 | `224696` | 73 | 129,0 | 13,4 |
| 10 | `223924` | 81 | 127,3 | 5,3 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ced6772b9c6f0bdfee7351325ea0caf86501126e/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ced6772b9c6f0bdfee7351325ea0caf86501126e/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ced6772b9c6f0bdfee7351325ea0caf86501126e/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 11 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Nippes | Nippes | 151 | 50,3 |
| 2 | Mülheim | Mülheim | 140 | 19,5 |
| 3 | Ehrenfeld | Ehrenfeld | 129 | 34,1 |
| 4 | Sülz | Lindenthal | 109 | 21,1 |
| 5 | Ossendorf | Ehrenfeld | 87 | 12,8 |
| 6 | Niehl | Nippes | 83 | 6,9 |
| 7 | Neuehrenfeld | Ehrenfeld | 83 | 32,7 |
| 8 | Lindenthal | Lindenthal | 82 | 10,7 |
| 9 | Neustadt/Nord | Innenstadt | 74 | 21,4 |
| 10 | Neustadt/Süd | Innenstadt | 70 | 24,4 |
| 11 | Deutz | Innenstadt | 67 | 12,6 |
| 12 | Altstadt/Nord | Innenstadt | 65 | 26,3 |
| 13 | Bickendorf | Ehrenfeld | 63 | 27,3 |
| 14 | Zollstock | Rodenkirchen | 58 | 11,5 |
| 15 | Humboldt/Gremberg | Kalk | 57 | 20,0 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Ehrenfeld | 387 | 16,9 % | 16,1 |
| Nippes | 375 | 16,3 % | 11,9 |
| Innenstadt | 333 | 14,5 % | 20,3 |
| Lindenthal | 324 | 14,1 % | 7,8 |
| Mülheim | 296 | 12,9 % | 5,6 |
| Kalk | 219 | 9,5 % | 5,8 |
| Rodenkirchen | 218 | 9,5 % | 4,0 |
| Porz | 97 | 4,2 % | 1,2 |
| Chorweiler | 46 | 2,0 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ced6772b9c6f0bdfee7351325ea0caf86501126e/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **17–18 Uhr** (1.484 Fahrten). Ø Strecke heute: **1.586 m** Luftlinie, Ø Geschwindigkeit: **7,6 km/h**.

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
| 19–20 Uhr | 1.134 | 926,4 | 1.607 | 1.575 | 7,9 | 6,3 |
| 20–21 Uhr | 775 | 729,0 | 1.529 | 1.565 | 8,1 | 6,5 |
| 21–22 Uhr | 619 | 605,4 | 1.649 | 1.595 | 9,1 | 6,7 |
| 22–23 Uhr | 513 | 490,6 | 1.759 | 1.690 | 9,0 | 7,3 |
| 23–24 Uhr | 257 | 328,8 | 1.545 | 1.632 | 9,5 | 6,7 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ced6772b9c6f0bdfee7351325ea0caf86501126e/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 2469 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 2378 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 2113 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 1977 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 1859 | 1,5 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 1527 | 1,1 |
| 7 | Ehrenfeld ↔ Lindenthal | 1448 | 2,2 |
| 8 | Ehrenfeld ↔ Neustadt/Nord | 1427 | 1,8 |
| 9 | Altstadt/Nord ↔ Altstadt/Süd | 1414 | 1,2 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 1307 | 1,6 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `220066` | Niehl | 5,7 Tage |
| 2 | `220059` | Birkenweg (H) | 5,7 Tage |
| 3 | `220052` | Longericher Str/Hansenstraße | 5,7 Tage |
| 4 | `220048` | (H) Widdersdorf | 5,7 Tage |
| 5 | `223995` | Fühlinger See/Stallagsbergweg | 5,7 Tage |
| 6 | `220224` | Birkenweg (H) | 5,7 Tage |
| 7 | `224046` | Klinik Merheim | 5,7 Tage |
| 8 | `221814` | Bhf Stümpen - KVB | 5,7 Tage |
| 9 | `221880` | Klettenberg | 5,7 Tage |
| 10 | `223980` | Anna-Lindh-Str. | 5,7 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ced6772b9c6f0bdfee7351325ea0caf86501126e/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Do 17.12. | 16.643 | 26.395,6 | 154 | 2.303 | 292 |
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
