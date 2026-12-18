# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-18.%20Dezember%202026%2C%2015%3A24%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 18. Dezember 2026, 15:24 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.181-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.181"> <img src="https://img.shields.io/badge/Fahrten%20heute-8.307-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 8.307"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/1d95a980352705dd529455d6ea0b876a84bdb1e2/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.181 |
| … davon an einer Station | 706 |
| … davon frei im Stadtgebiet abgestellt | 1.475 |
| … davon außerhalb der Kölner Stadtgrenze | 57 |
| Fahrten heute | 8.307 |
| Bewegte Räder heute | 1.730 |
| Gefahrene Strecke heute (Luftlinie) | 12.809,4 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.542 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,0 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,0 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 93.228 |
| Abrufe des Live-Feeds | 1.836 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/1d95a980352705dd529455d6ea0b876a84bdb1e2/docs/images/top-raeder.svg" width="800"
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
| 1 | `220617` | 15 | 28,9 | 5,1 |
| 2 | `223184` | 12 | 27,8 | 4,9 |
| 3 | `224357` | 7 | 25,3 | 7,8 |
| 4 | `224866` | 11 | 25,3 | 3,5 |
| 5 | `224661` | 11 | 23,8 | 4,2 |
| 6 | `221948` | 8 | 23,2 | 4,9 |
| 7 | `220672` | 11 | 22,7 | 4,9 |
| 8 | `220691` | 14 | 22,3 | 4,0 |
| 9 | `221558` | 12 | 21,7 | 6,2 |
| 10 | `222809` | 15 | 21,6 | 2,4 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222178` | 71 | 129,2 | 5,2 |
| 2 | `221993` | 69 | 120,3 | 5,7 |
| 3 | `222200` | 63 | 118,0 | 6,3 |
| 4 | `222116` | 62 | 116,2 | 6,2 |
| 5 | `221198` | 64 | 116,0 | 4,8 |
| 6 | `224696` | 63 | 114,4 | 13,4 |
| 7 | `223009` | 68 | 110,7 | 4,1 |
| 8 | `223966` | 80 | 110,1 | 4,7 |
| 9 | `224678` | 68 | 110,1 | 4,8 |
| 10 | `222225` | 67 | 109,6 | 5,4 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 74 | 151,4 | 6,0 |
| 2 | `223009` | 93 | 151,3 | 5,0 |
| 3 | `224098` | 82 | 144,8 | 7,3 |
| 4 | `222178` | 85 | 144,6 | 5,2 |
| 5 | `224678` | 90 | 143,0 | 4,8 |
| 6 | `222200` | 78 | 142,8 | 6,3 |
| 7 | `224696` | 79 | 141,5 | 13,4 |
| 8 | `222348` | 83 | 137,3 | 7,8 |
| 9 | `221198` | 77 | 136,7 | 4,8 |
| 10 | `222712` | 74 | 136,0 | 5,5 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 74 | 151,4 | 6,0 |
| 2 | `223009` | 93 | 151,3 | 5,0 |
| 3 | `224098` | 82 | 144,8 | 7,3 |
| 4 | `222178` | 85 | 144,6 | 5,2 |
| 5 | `224678` | 90 | 143,0 | 4,8 |
| 6 | `222200` | 78 | 142,8 | 6,3 |
| 7 | `224696` | 79 | 141,5 | 13,4 |
| 8 | `222348` | 83 | 137,3 | 7,8 |
| 9 | `221198` | 77 | 136,7 | 4,8 |
| 10 | `222712` | 74 | 136,0 | 5,5 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/1d95a980352705dd529455d6ea0b876a84bdb1e2/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/1d95a980352705dd529455d6ea0b876a84bdb1e2/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/1d95a980352705dd529455d6ea0b876a84bdb1e2/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 13 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 166 | 67,2 |
| 2 | Ehrenfeld | Ehrenfeld | 122 | 32,2 |
| 3 | Mülheim | Mülheim | 119 | 16,6 |
| 4 | Niehl | Nippes | 95 | 7,9 |
| 5 | Sülz | Lindenthal | 83 | 16,1 |
| 6 | Ossendorf | Ehrenfeld | 82 | 12,0 |
| 7 | Deutz | Innenstadt | 78 | 14,7 |
| 8 | Neustadt/Nord | Innenstadt | 75 | 21,7 |
| 9 | Nippes | Nippes | 74 | 24,7 |
| 10 | Lindenthal | Lindenthal | 69 | 9,0 |
| 11 | Kalk | Kalk | 60 | 20,6 |
| 12 | Neustadt/Süd | Innenstadt | 56 | 19,6 |
| 13 | Bickendorf | Ehrenfeld | 55 | 23,8 |
| 14 | Altstadt/Süd | Innenstadt | 53 | 22,9 |
| 15 | Poll | Porz | 50 | 9,7 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 428 | 20,2 % | 26,1 |
| Ehrenfeld | 326 | 15,3 % | 13,5 |
| Lindenthal | 293 | 13,8 % | 7,0 |
| Nippes | 288 | 13,6 % | 9,1 |
| Mülheim | 280 | 13,2 % | 5,3 |
| Kalk | 203 | 9,6 % | 5,4 |
| Rodenkirchen | 168 | 7,9 % | 3,1 |
| Porz | 92 | 4,3 % | 1,2 |
| Chorweiler | 46 | 2,2 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/1d95a980352705dd529455d6ea0b876a84bdb1e2/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **13–14 Uhr** (1.198 Fahrten). Ø Strecke heute: **1.542 m** Luftlinie, Ø Geschwindigkeit: **8,0 km/h**.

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
| 09–10 Uhr | 809 | 699,0 | 1.645 | 1.641 | 8,3 | 7,9 |
| 10–11 Uhr | 637 | 524,3 | 1.518 | 1.555 | 7,9 | 7,2 |
| 11–12 Uhr | 780 | 678,5 | 1.574 | 1.534 | 6,9 | 7,0 |
| 12–13 Uhr | 965 | 772,5 | 1.407 | 1.513 | 7,6 | 7,0 |
| 13–14 Uhr | 1.198 | 938,3 | 1.454 | 1.500 | 7,9 | 6,7 |
| 14–15 Uhr | 995 | 852,0 | 1.474 | 1.584 | 8,3 | 7,3 |
| 15–16 Uhr | 268 | 995,2 | 1.146 | 1.594 | 9,4 | 6,5 |
| 16–17 Uhr | 0 | 1.086,0 | – | 1.605 | – | 6,5 |
| 17–18 Uhr | 0 | 1.223,7 | – | 1.711 | – | 6,6 |
| 18–19 Uhr | 0 | 1.132,0 | – | 1.626 | – | 6,6 |
| 19–20 Uhr | 0 | 961,2 | – | 1.581 | – | 6,6 |
| 20–21 Uhr | 0 | 737,0 | – | 1.558 | – | 6,6 |
| 21–22 Uhr | 0 | 608,2 | – | 1.605 | – | 6,9 |
| 22–23 Uhr | 0 | 495,5 | – | 1.703 | – | 7,1 |
| 23–24 Uhr | 0 | 333,5 | – | 1.650 | – | 6,7 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/1d95a980352705dd529455d6ea0b876a84bdb1e2/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 2697 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 2656 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 2344 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 2165 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 2039 | 1,5 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 1675 | 1,1 |
| 7 | Ehrenfeld ↔ Lindenthal | 1616 | 2,2 |
| 8 | Ehrenfeld ↔ Neustadt/Nord | 1572 | 1,8 |
| 9 | Altstadt/Nord ↔ Altstadt/Süd | 1541 | 1,2 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 1408 | 1,6 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `224996` | Rodenkirchenbad (R) | 6,3 Tage |
| 2 | `225039` | Lindenthal | 6,3 Tage |
| 3 | `225010` | Klettenberg | 6,3 Tage |
| 4 | `224994` | Bhf Stümpen - KVB | 6,3 Tage |
| 5 | `29852` | Bickendorf | 6,3 Tage |
| 6 | `224993` | Buchforst | 6,3 Tage |
| 7 | `225035` | (H) Humboldtstr | 6,3 Tage |
| 8 | `223098` | Raderthal | 6,3 Tage |
| 9 | `220096` | Westend - Clemens-Hastrich-Straße | 6,3 Tage |
| 10 | `222891` | Bhf Stümpen - KVB | 6,3 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/1d95a980352705dd529455d6ea0b876a84bdb1e2/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Fr 18.12. | 8.307 | 12.809,4 | 84 | 2.334 | 188 |
| Do 17.12. | 16.774 | 26.682,1 | 154 | 2.303 | 293 |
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
