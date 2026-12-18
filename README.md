# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-18.%20Dezember%202026%2C%2016%3A14%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 18. Dezember 2026, 16:14 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.149-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.149"> <img src="https://img.shields.io/badge/Fahrten%20heute-9.227-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 9.227"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/b92fbeecf3ec3cdce2caf52395f50cb8df940eea/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.149 |
| … davon an einer Station | 727 |
| … davon frei im Stadtgebiet abgestellt | 1.422 |
| … davon außerhalb der Kölner Stadtgrenze | 56 |
| Fahrten heute | 9.227 |
| Bewegte Räder heute | 1.769 |
| Gefahrene Strecke heute (Luftlinie) | 14.235,9 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.543 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,8 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,0 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 94.149 |
| Abrufe des Live-Feeds | 1.846 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/b92fbeecf3ec3cdce2caf52395f50cb8df940eea/docs/images/top-raeder.svg" width="800"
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
| 2 | `223184` | 13 | 28,9 | 4,9 |
| 3 | `220672` | 12 | 26,0 | 4,9 |
| 4 | `222126` | 10 | 25,6 | 5,0 |
| 5 | `224357` | 7 | 25,3 | 7,8 |
| 6 | `224866` | 11 | 25,3 | 3,5 |
| 7 | `224661` | 13 | 24,8 | 4,2 |
| 8 | `222469` | 14 | 24,8 | 5,1 |
| 9 | `223792` | 10 | 24,0 | 5,0 |
| 10 | `224728` | 11 | 23,9 | 4,9 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222178` | 72 | 130,0 | 5,2 |
| 2 | `221993` | 69 | 120,3 | 5,7 |
| 3 | `222200` | 64 | 118,3 | 6,3 |
| 4 | `222116` | 63 | 116,8 | 6,2 |
| 5 | `221198` | 64 | 116,0 | 4,8 |
| 6 | `224696` | 63 | 114,4 | 13,4 |
| 7 | `222238` | 61 | 112,4 | 7,3 |
| 8 | `224678` | 69 | 111,0 | 4,8 |
| 9 | `223009` | 68 | 110,7 | 4,1 |
| 10 | `222225` | 68 | 110,3 | 5,4 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 74 | 151,4 | 6,0 |
| 2 | `223009` | 93 | 151,3 | 5,0 |
| 3 | `224098` | 84 | 145,5 | 7,3 |
| 4 | `222178` | 86 | 145,4 | 5,2 |
| 5 | `224678` | 91 | 143,9 | 4,8 |
| 6 | `222200` | 79 | 143,1 | 6,3 |
| 7 | `224696` | 79 | 141,5 | 13,4 |
| 8 | `222712` | 78 | 139,7 | 5,5 |
| 9 | `222348` | 83 | 137,3 | 7,8 |
| 10 | `222641` | 79 | 136,8 | 6,5 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 74 | 151,4 | 6,0 |
| 2 | `223009` | 93 | 151,3 | 5,0 |
| 3 | `224098` | 84 | 145,5 | 7,3 |
| 4 | `222178` | 86 | 145,4 | 5,2 |
| 5 | `224678` | 91 | 143,9 | 4,8 |
| 6 | `222200` | 79 | 143,1 | 6,3 |
| 7 | `224696` | 79 | 141,5 | 13,4 |
| 8 | `222712` | 78 | 139,7 | 5,5 |
| 9 | `222348` | 83 | 137,3 | 7,8 |
| 10 | `222641` | 79 | 136,8 | 6,5 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/b92fbeecf3ec3cdce2caf52395f50cb8df940eea/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/b92fbeecf3ec3cdce2caf52395f50cb8df940eea/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/b92fbeecf3ec3cdce2caf52395f50cb8df940eea/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 13 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 179 | 72,5 |
| 2 | Mülheim | Mülheim | 121 | 16,9 |
| 3 | Ehrenfeld | Ehrenfeld | 97 | 25,6 |
| 4 | Niehl | Nippes | 95 | 7,9 |
| 5 | Deutz | Innenstadt | 84 | 15,8 |
| 6 | Neustadt/Nord | Innenstadt | 83 | 24,0 |
| 7 | Ossendorf | Ehrenfeld | 79 | 11,6 |
| 8 | Neustadt/Süd | Innenstadt | 77 | 26,9 |
| 9 | Kalk | Kalk | 71 | 24,4 |
| 10 | Sülz | Lindenthal | 70 | 13,6 |
| 11 | Nippes | Nippes | 68 | 22,7 |
| 12 | Poll | Porz | 51 | 9,9 |
| 13 | Lindenthal | Lindenthal | 50 | 6,5 |
| 14 | Altstadt/Süd | Innenstadt | 49 | 21,2 |
| 15 | Bickendorf | Ehrenfeld | 48 | 20,8 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 472 | 22,6 % | 28,8 |
| Ehrenfeld | 289 | 13,8 % | 12,0 |
| Mülheim | 282 | 13,5 % | 5,3 |
| Nippes | 273 | 13,0 % | 8,7 |
| Lindenthal | 260 | 12,4 % | 6,2 |
| Kalk | 211 | 10,1 % | 5,6 |
| Rodenkirchen | 166 | 7,9 % | 3,0 |
| Porz | 94 | 4,5 % | 1,2 |
| Chorweiler | 46 | 2,2 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/b92fbeecf3ec3cdce2caf52395f50cb8df940eea/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **13–14 Uhr** (1.200 Fahrten). Ø Strecke heute: **1.543 m** Luftlinie, Ø Geschwindigkeit: **7,8 km/h**.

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
| 09–10 Uhr | 810 | 699,0 | 1.645 | 1.641 | 8,0 | 7,9 |
| 10–11 Uhr | 638 | 524,3 | 1.518 | 1.555 | 7,6 | 7,2 |
| 11–12 Uhr | 782 | 678,5 | 1.574 | 1.534 | 6,6 | 7,0 |
| 12–13 Uhr | 966 | 772,5 | 1.407 | 1.513 | 7,5 | 7,0 |
| 13–14 Uhr | 1.200 | 938,3 | 1.453 | 1.500 | 7,7 | 6,7 |
| 14–15 Uhr | 1.012 | 852,0 | 1.492 | 1.584 | 7,9 | 7,3 |
| 15–16 Uhr | 1.128 | 995,2 | 1.468 | 1.594 | 8,2 | 6,5 |
| 16–17 Uhr | 36 | 1.086,0 | 694 | 1.605 | 11,8 | 6,5 |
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/b92fbeecf3ec3cdce2caf52395f50cb8df940eea/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 2724 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 2674 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 2374 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 2187 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 2055 | 1,5 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 1698 | 1,1 |
| 7 | Ehrenfeld ↔ Lindenthal | 1631 | 2,2 |
| 8 | Ehrenfeld ↔ Neustadt/Nord | 1590 | 1,8 |
| 9 | Altstadt/Nord ↔ Altstadt/Süd | 1555 | 1,2 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 1423 | 1,6 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `221028` | Bensberger Marktweg / Penningsfelder Weg | 6,4 Tage |
| 2 | `221059` | Anna-Lindh-Str. | 6,4 Tage |
| 3 | `220956` | Birkenweg (H) | 6,4 Tage |
| 4 | `220976` | Adolf-Menzel-Str./Lukas-Cranach-Str. | 6,4 Tage |
| 5 | `221024` | Merkenich | 6,4 Tage |
| 6 | `224640` | Bhf Stümpen - KVB | 6,4 Tage |
| 7 | `220749` | Zollstock | 6,4 Tage |
| 8 | `220625` | Bensberger Marktweg / Penningsfelder Weg | 6,4 Tage |
| 9 | `220592` | Immendorf | 6,4 Tage |
| 10 | `224593` | (H) Refrath 1 (R) | 6,4 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/b92fbeecf3ec3cdce2caf52395f50cb8df940eea/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Fr 18.12. | 9.227 | 14.235,9 | 85 | 2.325 | 198 |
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
