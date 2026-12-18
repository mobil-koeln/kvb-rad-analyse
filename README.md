# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-18.%20Dezember%202026%2C%2016%3A49%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 18. Dezember 2026, 16:49 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.078-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.078"> <img src="https://img.shields.io/badge/Fahrten%20heute-9.919-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 9.919"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8cde4579a9b2324f8c01b870bd7451fb69d26a7c/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.078 |
| … davon an einer Station | 705 |
| … davon frei im Stadtgebiet abgestellt | 1.373 |
| … davon außerhalb der Kölner Stadtgrenze | 53 |
| Fahrten heute | 9.919 |
| Bewegte Räder heute | 1.804 |
| Gefahrene Strecke heute (Luftlinie) | 15.299,4 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.542 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,7 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,0 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 94.841 |
| Abrufe des Live-Feeds | 1.853 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8cde4579a9b2324f8c01b870bd7451fb69d26a7c/docs/images/top-raeder.svg" width="800"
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
| 1 | `220617` | 17 | 32,1 | 5,1 |
| 2 | `223184` | 15 | 31,6 | 4,9 |
| 3 | `222126` | 12 | 30,4 | 5,0 |
| 4 | `220672` | 13 | 28,4 | 4,9 |
| 5 | `224661` | 14 | 27,4 | 4,2 |
| 6 | `224357` | 7 | 25,3 | 7,8 |
| 7 | `224866` | 11 | 25,3 | 3,5 |
| 8 | `222469` | 14 | 24,8 | 5,1 |
| 9 | `223675` | 13 | 24,4 | 4,8 |
| 10 | `224863` | 14 | 24,2 | 5,3 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222178` | 73 | 131,0 | 5,2 |
| 2 | `221993` | 69 | 120,3 | 5,7 |
| 3 | `222200` | 65 | 119,0 | 6,3 |
| 4 | `221198` | 65 | 117,4 | 4,8 |
| 5 | `222116` | 63 | 116,8 | 6,2 |
| 6 | `224696` | 64 | 115,8 | 13,4 |
| 7 | `222238` | 62 | 113,4 | 7,3 |
| 8 | `222225` | 69 | 112,2 | 5,4 |
| 9 | `224678` | 69 | 111,0 | 4,8 |
| 10 | `223009` | 68 | 110,7 | 4,1 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 74 | 151,4 | 6,0 |
| 2 | `223009` | 93 | 151,3 | 5,0 |
| 3 | `222178` | 87 | 146,4 | 5,2 |
| 4 | `224098` | 84 | 145,5 | 7,3 |
| 5 | `224678` | 91 | 143,9 | 4,8 |
| 6 | `222200` | 80 | 143,8 | 6,3 |
| 7 | `224696` | 80 | 142,8 | 13,4 |
| 8 | `222712` | 79 | 140,1 | 5,5 |
| 9 | `222641` | 80 | 139,9 | 6,5 |
| 10 | `221198` | 78 | 138,2 | 4,8 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 74 | 151,4 | 6,0 |
| 2 | `223009` | 93 | 151,3 | 5,0 |
| 3 | `222178` | 87 | 146,4 | 5,2 |
| 4 | `224098` | 84 | 145,5 | 7,3 |
| 5 | `224678` | 91 | 143,9 | 4,8 |
| 6 | `222200` | 80 | 143,8 | 6,3 |
| 7 | `224696` | 80 | 142,8 | 13,4 |
| 8 | `222712` | 79 | 140,1 | 5,5 |
| 9 | `222641` | 80 | 139,9 | 6,5 |
| 10 | `221198` | 78 | 138,2 | 4,8 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8cde4579a9b2324f8c01b870bd7451fb69d26a7c/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8cde4579a9b2324f8c01b870bd7451fb69d26a7c/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8cde4579a9b2324f8c01b870bd7451fb69d26a7c/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 13 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 178 | 72,1 |
| 2 | Mülheim | Mülheim | 118 | 16,5 |
| 3 | Niehl | Nippes | 95 | 7,9 |
| 4 | Deutz | Innenstadt | 84 | 15,8 |
| 5 | Ehrenfeld | Ehrenfeld | 82 | 21,7 |
| 6 | Sülz | Lindenthal | 80 | 15,5 |
| 7 | Ossendorf | Ehrenfeld | 77 | 11,3 |
| 8 | Kalk | Kalk | 76 | 26,1 |
| 9 | Neustadt/Nord | Innenstadt | 69 | 19,9 |
| 10 | Altstadt/Süd | Innenstadt | 62 | 26,8 |
| 11 | Nippes | Nippes | 61 | 20,3 |
| 12 | Neustadt/Süd | Innenstadt | 59 | 20,6 |
| 13 | Zollstock | Rodenkirchen | 51 | 10,1 |
| 14 | Poll | Porz | 48 | 9,3 |
| 15 | Neuehrenfeld | Ehrenfeld | 44 | 17,4 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 452 | 22,3 % | 27,5 |
| Mülheim | 277 | 13,7 % | 5,3 |
| Nippes | 272 | 13,4 % | 8,6 |
| Ehrenfeld | 271 | 13,4 % | 11,3 |
| Lindenthal | 250 | 12,3 % | 6,0 |
| Kalk | 213 | 10,5 % | 5,6 |
| Rodenkirchen | 153 | 7,6 % | 2,8 |
| Porz | 91 | 4,5 % | 1,2 |
| Chorweiler | 46 | 2,3 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8cde4579a9b2324f8c01b870bd7451fb69d26a7c/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **15–16 Uhr** (1.204 Fahrten). Ø Strecke heute: **1.542 m** Luftlinie, Ø Geschwindigkeit: **7,7 km/h**.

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
| 11–12 Uhr | 782 | 678,5 | 1.574 | 1.534 | 6,6 | 7,0 |
| 12–13 Uhr | 972 | 772,5 | 1.412 | 1.513 | 6,7 | 7,0 |
| 13–14 Uhr | 1.201 | 938,3 | 1.454 | 1.500 | 7,7 | 6,7 |
| 14–15 Uhr | 1.012 | 852,0 | 1.492 | 1.584 | 7,9 | 7,3 |
| 15–16 Uhr | 1.204 | 995,2 | 1.538 | 1.594 | 7,9 | 6,5 |
| 16–17 Uhr | 644 | 1.086,0 | 1.363 | 1.605 | 8,6 | 6,5 |
| 17–18 Uhr | 0 | 1.223,7 | – | 1.711 | – | 6,6 |
| 18–19 Uhr | 0 | 1.132,0 | – | 1.626 | – | 6,6 |
| 19–20 Uhr | 0 | 961,3 | – | 1.581 | – | 6,5 |
| 20–21 Uhr | 0 | 737,0 | – | 1.558 | – | 6,6 |
| 21–22 Uhr | 0 | 608,2 | – | 1.605 | – | 6,9 |
| 22–23 Uhr | 0 | 495,5 | – | 1.703 | – | 7,1 |
| 23–24 Uhr | 0 | 333,5 | – | 1.650 | – | 6,7 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8cde4579a9b2324f8c01b870bd7451fb69d26a7c/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 2736 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 2686 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 2389 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 2205 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 2064 | 1,5 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 1707 | 1,1 |
| 7 | Ehrenfeld ↔ Lindenthal | 1639 | 2,2 |
| 8 | Ehrenfeld ↔ Neustadt/Nord | 1605 | 1,8 |
| 9 | Altstadt/Nord ↔ Altstadt/Süd | 1565 | 1,2 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 1435 | 1,6 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225092` | Teufelsbergstraße/Kallbergstraße | 6,4 Tage |
| 2 | `220028` | Aldi Flittard | 6,4 Tage |
| 3 | `223953` | Teufelsbergstraße/Kallbergstraße | 6,4 Tage |
| 4 | `220893` | Birkenweg (H) | 6,4 Tage |
| 5 | `220855` | Aldi Flittard | 6,4 Tage |
| 6 | `223995` | Fühlinger See/Stallagsbergweg | 6,4 Tage |
| 7 | `224071` | DLR | 6,4 Tage |
| 8 | `224082` | (H) Merkenich Mitte (R) | 6,4 Tage |
| 9 | `224142` | Mengenich, Heinrich-Mann-Straße | 6,4 Tage |
| 10 | `224144` | Lindweiler | 6,4 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8cde4579a9b2324f8c01b870bd7451fb69d26a7c/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Fr 18.12. | 9.919 | 15.299,4 | 85 | 2.318 | 205 |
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
