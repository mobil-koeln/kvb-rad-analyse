# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-18.%20Dezember%202026%2C%2018%3A25%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 18. Dezember 2026, 18:25 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.100-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.100"> <img src="https://img.shields.io/badge/Fahrten%20heute-11.894-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 11.894"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/516a053de6e052f504ed8f55e36901d26b5e6045/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.100 |
| … davon an einer Station | 729 |
| … davon frei im Stadtgebiet abgestellt | 1.371 |
| … davon außerhalb der Kölner Stadtgrenze | 52 |
| Fahrten heute | 11.894 |
| Bewegte Räder heute | 1.855 |
| Gefahrene Strecke heute (Luftlinie) | 18.548,8 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.560 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,6 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,0 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 96.816 |
| Abrufe des Live-Feeds | 1.873 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/516a053de6e052f504ed8f55e36901d26b5e6045/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Fr, 18. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220617` | 19 | 33,9 | 5,1 |
| 2 | `223184` | 15 | 31,6 | 4,9 |
| 3 | `221283` | 13 | 30,8 | 4,7 |
| 4 | `222126` | 13 | 30,8 | 5,0 |
| 5 | `224863` | 17 | 30,1 | 5,3 |
| 6 | `223884` | 15 | 29,2 | 4,5 |
| 7 | `220672` | 14 | 29,0 | 4,9 |
| 8 | `224661` | 15 | 28,8 | 4,2 |
| 9 | `223930` | 12 | 28,7 | 3,8 |
| 10 | `224584` | 16 | 28,2 | 5,0 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222178` | 74 | 131,6 | 5,2 |
| 2 | `221993` | 70 | 124,4 | 5,7 |
| 3 | `222200` | 66 | 120,8 | 6,3 |
| 4 | `222116` | 66 | 120,7 | 6,2 |
| 5 | `221198` | 66 | 119,7 | 4,8 |
| 6 | `224962` | 65 | 119,2 | 4,8 |
| 7 | `224696` | 66 | 117,7 | 13,4 |
| 8 | `222225` | 71 | 117,3 | 5,4 |
| 9 | `222238` | 63 | 116,6 | 7,3 |
| 10 | `222834` | 66 | 114,9 | 6,7 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 75 | 153,1 | 6,0 |
| 2 | `223009` | 93 | 151,3 | 5,0 |
| 3 | `222178` | 88 | 147,0 | 5,2 |
| 4 | `222200` | 81 | 145,6 | 6,3 |
| 5 | `224098` | 84 | 145,5 | 7,3 |
| 6 | `224696` | 82 | 144,8 | 13,4 |
| 7 | `222641` | 82 | 144,2 | 6,5 |
| 8 | `224678` | 91 | 143,9 | 4,8 |
| 9 | `224962` | 75 | 142,0 | 10,8 |
| 10 | `222712` | 80 | 140,6 | 5,5 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 75 | 153,1 | 6,0 |
| 2 | `223009` | 93 | 151,3 | 5,0 |
| 3 | `222178` | 88 | 147,0 | 5,2 |
| 4 | `222200` | 81 | 145,6 | 6,3 |
| 5 | `224098` | 84 | 145,5 | 7,3 |
| 6 | `224696` | 82 | 144,8 | 13,4 |
| 7 | `222641` | 82 | 144,2 | 6,5 |
| 8 | `224678` | 91 | 143,9 | 4,8 |
| 9 | `224962` | 75 | 142,0 | 10,8 |
| 10 | `222712` | 80 | 140,6 | 5,5 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/516a053de6e052f504ed8f55e36901d26b5e6045/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/516a053de6e052f504ed8f55e36901d26b5e6045/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/516a053de6e052f504ed8f55e36901d26b5e6045/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 13 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 191 | 77,4 |
| 2 | Mülheim | Mülheim | 127 | 17,7 |
| 3 | Niehl | Nippes | 86 | 7,2 |
| 4 | Sülz | Lindenthal | 83 | 16,1 |
| 5 | Deutz | Innenstadt | 81 | 15,3 |
| 6 | Ehrenfeld | Ehrenfeld | 81 | 21,4 |
| 7 | Kalk | Kalk | 79 | 27,2 |
| 8 | Ossendorf | Ehrenfeld | 77 | 11,3 |
| 9 | Neustadt/Süd | Innenstadt | 75 | 26,2 |
| 10 | Neustadt/Nord | Innenstadt | 68 | 19,7 |
| 11 | Altstadt/Süd | Innenstadt | 68 | 29,4 |
| 12 | Neuehrenfeld | Ehrenfeld | 59 | 23,3 |
| 13 | Nippes | Nippes | 56 | 18,7 |
| 14 | Poll | Porz | 53 | 10,2 |
| 15 | Zollstock | Rodenkirchen | 52 | 10,3 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 483 | 23,6 % | 29,4 |
| Ehrenfeld | 287 | 14,0 % | 11,9 |
| Mülheim | 274 | 13,4 % | 5,2 |
| Nippes | 261 | 12,7 % | 8,3 |
| Lindenthal | 226 | 11,0 % | 5,4 |
| Kalk | 224 | 10,9 % | 5,9 |
| Rodenkirchen | 153 | 7,5 % | 2,8 |
| Porz | 96 | 4,7 % | 1,2 |
| Chorweiler | 44 | 2,1 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/516a053de6e052f504ed8f55e36901d26b5e6045/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **15–16 Uhr** (1.212 Fahrten). Ø Strecke heute: **1.560 m** Luftlinie, Ø Geschwindigkeit: **7,6 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 6 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 258 | 228,0 | 1.657 | 1.792 | 7,6 | 7,2 |
| 01–02 Uhr | 141 | 151,0 | 2.040 | 1.941 | 9,0 | 8,1 |
| 02–03 Uhr | 112 | 90,2 | 2.265 | 1.992 | 8,4 | 6,6 |
| 03–04 Uhr | 81 | 71,6 | 2.288 | 1.954 | 9,7 | 8,6 |
| 04–05 Uhr | 65 | 66,0 | 1.909 | 1.908 | 6,6 | 6,2 |
| 05–06 Uhr | 88 | 96,4 | 1.450 | 1.618 | 7,8 | 5,2 |
| 06–07 Uhr | 259 | 246,0 | 1.355 | 1.483 | 8,0 | 7,1 |
| 07–08 Uhr | 779 | 602,2 | 1.521 | 1.614 | 7,6 | 8,3 |
| 08–09 Uhr | 872 | 723,5 | 1.686 | 1.672 | 8,7 | 7,5 |
| 09–10 Uhr | 811 | 699,0 | 1.643 | 1.641 | 7,7 | 7,9 |
| 10–11 Uhr | 638 | 524,3 | 1.518 | 1.555 | 7,6 | 7,2 |
| 11–12 Uhr | 784 | 678,5 | 1.573 | 1.534 | 6,2 | 7,0 |
| 12–13 Uhr | 973 | 772,5 | 1.411 | 1.513 | 6,6 | 7,0 |
| 13–14 Uhr | 1.204 | 938,3 | 1.455 | 1.500 | 7,3 | 6,7 |
| 14–15 Uhr | 1.012 | 852,0 | 1.492 | 1.584 | 7,9 | 7,3 |
| 15–16 Uhr | 1.212 | 995,2 | 1.543 | 1.594 | 7,6 | 6,5 |
| 16–17 Uhr | 1.127 | 1.086,0 | 1.596 | 1.605 | 7,5 | 6,5 |
| 17–18 Uhr | 1.210 | 1.223,7 | 1.643 | 1.711 | 8,2 | 6,6 |
| 18–19 Uhr | 268 | 1.132,0 | 1.165 | 1.626 | 9,0 | 6,6 |
| 19–20 Uhr | 0 | 961,3 | – | 1.581 | – | 6,5 |
| 20–21 Uhr | 0 | 737,0 | – | 1.558 | – | 6,6 |
| 21–22 Uhr | 0 | 608,2 | – | 1.605 | – | 6,9 |
| 22–23 Uhr | 0 | 495,5 | – | 1.703 | – | 7,1 |
| 23–24 Uhr | 0 | 333,5 | – | 1.650 | – | 6,7 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/516a053de6e052f504ed8f55e36901d26b5e6045/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 2781 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 2715 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 2453 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 2255 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 2111 | 1,5 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 1755 | 1,1 |
| 7 | Ehrenfeld ↔ Lindenthal | 1658 | 2,2 |
| 8 | Ehrenfeld ↔ Neustadt/Nord | 1651 | 1,8 |
| 9 | Altstadt/Nord ↔ Altstadt/Süd | 1596 | 1,2 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 1469 | 1,7 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225092` | Teufelsbergstraße/Kallbergstraße | 6,5 Tage |
| 2 | `220096` | Westend - Clemens-Hastrich-Straße | 6,5 Tage |
| 3 | `220095` | (H) Immendorf (R) | 6,5 Tage |
| 4 | `29852` | Bickendorf | 6,5 Tage |
| 5 | `221817` | Rath/Heumar | 6,5 Tage |
| 6 | `223692` | Fühlinger See/Stallagsbergweg | 6,5 Tage |
| 7 | `220976` | Adolf-Menzel-Str./Lukas-Cranach-Str. | 6,5 Tage |
| 8 | `220893` | Birkenweg (H) | 6,5 Tage |
| 9 | `223743` | Birkenweg (H) | 6,5 Tage |
| 10 | `223748` | Raderthal | 6,5 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/516a053de6e052f504ed8f55e36901d26b5e6045/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Fr 18.12. | 11.894 | 18.548,8 | 88 | 2.299 | 225 |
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
