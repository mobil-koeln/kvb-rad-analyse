# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-17.%20Dezember%202026%2C%2009%3A02%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 17. Dezember 2026, 09:02 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.293-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.293"> <img src="https://img.shields.io/badge/Fahrten%20heute-2.548-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 2.548"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f382165b3b44aad91e9df84372d79c8f1651c79b/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.293 |
| … davon an einer Station | 713 |
| … davon frei im Stadtgebiet abgestellt | 1.580 |
| … davon außerhalb der Kölner Stadtgrenze | 77 |
| Fahrten heute | 2.548 |
| Bewegte Räder heute | 1.252 |
| Gefahrene Strecke heute (Luftlinie) | 4.079,7 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.601 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 9,2 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,2 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 70.675 |
| Abrufe des Live-Feeds | 1.466 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f382165b3b44aad91e9df84372d79c8f1651c79b/docs/images/top-raeder.svg" width="800"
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
| 1 | `224097` | 7 | 18,7 | 5,3 |
| 2 | `220658` | 7 | 15,2 | 4,6 |
| 3 | `221460` | 8 | 14,5 | 3,1 |
| 4 | `224728` | 5 | 13,7 | 4,9 |
| 5 | `223060` | 5 | 12,8 | 6,7 |
| 6 | `224415` | 5 | 12,3 | 4,8 |
| 7 | `220251` | 5 | 12,2 | 4,2 |
| 8 | `224847` | 5 | 12,2 | 3,6 |
| 9 | `223005` | 5 | 12,0 | 4,9 |
| 10 | `222361` | 9 | 11,9 | 2,5 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223990` | 52 | 92,9 | 4,8 |
| 2 | `223469` | 49 | 92,0 | 5,5 |
| 3 | `224008` | 55 | 89,8 | 5,9 |
| 4 | `222178` | 46 | 89,7 | 5,2 |
| 5 | `223351` | 52 | 87,8 | 4,8 |
| 6 | `222225` | 52 | 87,4 | 5,4 |
| 7 | `224943` | 49 | 86,6 | 4,2 |
| 8 | `224302` | 41 | 86,2 | 6,0 |
| 9 | `222200` | 44 | 85,4 | 6,3 |
| 10 | `220042` | 47 | 85,2 | 5,1 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 66 | 134,0 | 6,0 |
| 2 | `223924` | 77 | 123,7 | 5,3 |
| 3 | `224098` | 69 | 121,1 | 7,3 |
| 4 | `222676` | 56 | 116,1 | 8,6 |
| 5 | `224678` | 71 | 115,9 | 4,8 |
| 6 | `223009` | 71 | 114,1 | 5,0 |
| 7 | `223990` | 68 | 113,6 | 4,8 |
| 8 | `224696` | 61 | 111,0 | 13,4 |
| 9 | `222200` | 59 | 110,2 | 6,3 |
| 10 | `222740` | 68 | 109,9 | 4,3 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 66 | 134,0 | 6,0 |
| 2 | `223924` | 77 | 123,7 | 5,3 |
| 3 | `224098` | 69 | 121,1 | 7,3 |
| 4 | `222676` | 56 | 116,1 | 8,6 |
| 5 | `224678` | 71 | 115,9 | 4,8 |
| 6 | `223009` | 71 | 114,1 | 5,0 |
| 7 | `223990` | 68 | 113,6 | 4,8 |
| 8 | `224696` | 61 | 111,0 | 13,4 |
| 9 | `222200` | 59 | 110,2 | 6,3 |
| 10 | `222740` | 68 | 109,9 | 4,3 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f382165b3b44aad91e9df84372d79c8f1651c79b/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f382165b3b44aad91e9df84372d79c8f1651c79b/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f382165b3b44aad91e9df84372d79c8f1651c79b/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Lindenthal | Lindenthal | 132 | 17,3 |
| 2 | Mülheim | Mülheim | 132 | 18,4 |
| 3 | Altstadt/Nord | Innenstadt | 97 | 39,3 |
| 4 | Deutz | Innenstadt | 94 | 17,7 |
| 5 | Ehrenfeld | Ehrenfeld | 89 | 23,5 |
| 6 | Sülz | Lindenthal | 89 | 17,3 |
| 7 | Niehl | Nippes | 89 | 7,4 |
| 8 | Nippes | Nippes | 78 | 26,0 |
| 9 | Bickendorf | Ehrenfeld | 78 | 33,8 |
| 10 | Ossendorf | Ehrenfeld | 71 | 10,4 |
| 11 | Zollstock | Rodenkirchen | 68 | 13,5 |
| 12 | Müngersdorf | Lindenthal | 65 | 12,8 |
| 13 | Poll | Porz | 62 | 12,0 |
| 14 | Altstadt/Süd | Innenstadt | 57 | 24,6 |
| 15 | Neustadt/Nord | Innenstadt | 55 | 15,9 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Lindenthal | 416 | 18,8 % | 10,0 |
| Innenstadt | 349 | 15,7 % | 21,3 |
| Ehrenfeld | 313 | 14,1 % | 13,0 |
| Nippes | 295 | 13,3 % | 9,3 |
| Mülheim | 292 | 13,2 % | 5,5 |
| Rodenkirchen | 222 | 10,0 % | 4,1 |
| Kalk | 182 | 8,2 % | 4,8 |
| Porz | 103 | 4,6 % | 1,3 |
| Chorweiler | 44 | 2,0 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f382165b3b44aad91e9df84372d79c8f1651c79b/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **07–08 Uhr** (801 Fahrten). Ø Strecke heute: **1.601 m** Luftlinie, Ø Geschwindigkeit: **9,2 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 5 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 218 | 230,2 | 1.741 | 1.803 | 9,8 | 7,3 |
| 01–02 Uhr | 118 | 159,0 | 1.955 | 1.939 | 9,8 | 8,4 |
| 02–03 Uhr | 82 | 92,2 | 2.210 | 1.944 | 6,8 | 6,5 |
| 03–04 Uhr | 60 | 74,5 | 2.048 | 1.935 | 9,7 | 8,4 |
| 04–05 Uhr | 73 | 64,0 | 1.874 | 1.919 | 7,8 | 6,7 |
| 05–06 Uhr | 96 | 96,0 | 1.566 | 1.625 | 7,3 | 5,7 |
| 06–07 Uhr | 305 | 230,8 | 1.552 | 1.459 | 9,3 | 7,1 |
| 07–08 Uhr | 801 | 561,0 | 1.491 | 1.648 | 9,6 | 8,4 |
| 08–09 Uhr | 795 | 677,0 | 1.523 | 1.674 | 9,6 | 7,3 |
| 09–10 Uhr | 0 | 658,6 | – | 1.645 | – | 7,7 |
| 10–11 Uhr | 0 | 509,6 | – | 1.547 | – | 7,4 |
| 11–12 Uhr | 0 | 657,8 | – | 1.554 | – | 7,2 |
| 12–13 Uhr | 0 | 763,0 | – | 1.526 | – | 7,1 |
| 13–14 Uhr | 0 | 920,0 | – | 1.521 | – | 6,9 |
| 14–15 Uhr | 0 | 820,2 | – | 1.612 | – | 7,3 |
| 15–16 Uhr | 0 | 944,8 | – | 1.600 | – | 6,3 |
| 16–17 Uhr | 0 | 1.035,4 | – | 1.591 | – | 6,9 |
| 17–18 Uhr | 0 | 1.170,0 | – | 1.732 | – | 7,1 |
| 18–19 Uhr | 0 | 1.072,4 | – | 1.619 | – | 7,2 |
| 19–20 Uhr | 0 | 925,6 | – | 1.571 | – | 6,8 |
| 20–21 Uhr | 0 | 728,4 | – | 1.564 | – | 6,9 |
| 21–22 Uhr | 0 | 605,0 | – | 1.595 | – | 7,0 |
| 22–23 Uhr | 0 | 490,4 | – | 1.690 | – | 7,5 |
| 23–24 Uhr | 0 | 328,8 | – | 1.632 | – | 6,7 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f382165b3b44aad91e9df84372d79c8f1651c79b/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 2073 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 1931 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 1702 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 1636 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 1592 | 1,5 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 1251 | 1,1 |
| 7 | Ehrenfeld ↔ Lindenthal | 1194 | 2,2 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 1185 | 1,2 |
| 9 | Ehrenfeld ↔ Neustadt/Nord | 1134 | 1,8 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 1085 | 1,6 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `220035` | Rösrather Str./Gröppersgasse | 5,1 Tage |
| 2 | `220028` | Aldi Flittard | 5,1 Tage |
| 3 | `29852` | Bickendorf | 5,1 Tage |
| 4 | `220000` | außerhalb Kölns | 5,1 Tage |
| 5 | `220024` | Klinik Merheim | 5,1 Tage |
| 6 | `220059` | Birkenweg (H) | 5,1 Tage |
| 7 | `222325` | Müngersdorf | 5,1 Tage |
| 8 | `222115` | Weidenpesch | 5,1 Tage |
| 9 | `220113` | Goffineweg   | 5,1 Tage |
| 10 | `220149` | (H) Auguste-Kowalski-Str. | 5,1 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f382165b3b44aad91e9df84372d79c8f1651c79b/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Do 17.12. | 2.548 | 4.079,7 | 67 | 2.370 | 111 |
| Mi 16.12. | 16.928 | 27.195,2 | 77 | 2.275 | 289 |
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
