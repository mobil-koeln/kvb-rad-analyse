# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-17.%20Dezember%202026%2C%2003%3A21%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 17. Dezember 2026, 03:21 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.405-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.405"> <img src="https://img.shields.io/badge/Fahrten%20heute-421-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 421"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/23745b6b0d60e38b285fadfed2a5d799d8e4486f/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.405 |
| … davon an einer Station | 607 |
| … davon frei im Stadtgebiet abgestellt | 1.798 |
| … davon außerhalb der Kölner Stadtgrenze | 76 |
| Fahrten heute | 421 |
| Bewegte Räder heute | 320 |
| Gefahrene Strecke heute (Luftlinie) | 792,8 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.883 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 9,7 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,1 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 68.540 |
| Abrufe des Live-Feeds | 1.397 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/23745b6b0d60e38b285fadfed2a5d799d8e4486f/docs/images/top-raeder.svg" width="800"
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
| 1 | `224791` | 4 | 11,3 | 7,1 |
| 2 | `223745` | 2 | 9,3 | 7,7 |
| 3 | `222225` | 2 | 8,0 | 5,4 |
| 4 | `220116` | 3 | 8,0 | 4,2 |
| 5 | `223622` | 1 | 7,7 | 7,7 |
| 6 | `220658` | 3 | 7,3 | 3,6 |
| 7 | `222034` | 1 | 7,3 | 7,3 |
| 8 | `220267` | 2 | 7,3 | 4,5 |
| 9 | `222375` | 3 | 7,3 | 3,0 |
| 10 | `221082` | 3 | 7,2 | 3,4 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223990` | 52 | 92,9 | 4,8 |
| 2 | `223351` | 52 | 87,8 | 4,8 |
| 3 | `222178` | 43 | 85,5 | 5,2 |
| 4 | `222200` | 44 | 85,4 | 6,3 |
| 5 | `224008` | 53 | 85,2 | 5,9 |
| 6 | `220042` | 46 | 84,7 | 5,1 |
| 7 | `222225` | 51 | 84,4 | 5,4 |
| 8 | `224943` | 47 | 84,2 | 4,2 |
| 9 | `224550` | 47 | 84,1 | 5,5 |
| 10 | `223469` | 44 | 84,1 | 5,5 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 65 | 129,6 | 6,0 |
| 2 | `223924` | 75 | 121,1 | 5,3 |
| 3 | `224098` | 66 | 114,8 | 7,3 |
| 4 | `222676` | 55 | 114,7 | 8,6 |
| 5 | `224678` | 69 | 114,0 | 4,8 |
| 6 | `223990` | 68 | 113,6 | 4,8 |
| 7 | `222200` | 59 | 110,2 | 6,3 |
| 8 | `223009` | 68 | 108,6 | 5,0 |
| 9 | `221918` | 69 | 108,5 | 5,2 |
| 10 | `220080` | 64 | 107,2 | 5,5 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 65 | 129,6 | 6,0 |
| 2 | `223924` | 75 | 121,1 | 5,3 |
| 3 | `224098` | 66 | 114,8 | 7,3 |
| 4 | `222676` | 55 | 114,7 | 8,6 |
| 5 | `224678` | 69 | 114,0 | 4,8 |
| 6 | `223990` | 68 | 113,6 | 4,8 |
| 7 | `222200` | 59 | 110,2 | 6,3 |
| 8 | `223009` | 68 | 108,6 | 5,0 |
| 9 | `221918` | 69 | 108,5 | 5,2 |
| 10 | `220080` | 64 | 107,2 | 5,5 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/23745b6b0d60e38b285fadfed2a5d799d8e4486f/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/23745b6b0d60e38b285fadfed2a5d799d8e4486f/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/23745b6b0d60e38b285fadfed2a5d799d8e4486f/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 11 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Nippes | Nippes | 135 | 45,0 |
| 2 | Mülheim | Mülheim | 132 | 18,4 |
| 3 | Zollstock | Rodenkirchen | 119 | 23,6 |
| 4 | Sülz | Lindenthal | 113 | 21,9 |
| 5 | Lindenthal | Lindenthal | 97 | 12,7 |
| 6 | Ehrenfeld | Ehrenfeld | 95 | 25,1 |
| 7 | Niehl | Nippes | 88 | 7,4 |
| 8 | Neuehrenfeld | Ehrenfeld | 88 | 34,7 |
| 9 | Ossendorf | Ehrenfeld | 81 | 11,9 |
| 10 | Poll | Porz | 70 | 13,5 |
| 11 | Kalk | Kalk | 69 | 23,7 |
| 12 | Deutz | Innenstadt | 66 | 12,4 |
| 13 | Humboldt/Gremberg | Kalk | 66 | 23,2 |
| 14 | Bickendorf | Ehrenfeld | 57 | 24,7 |
| 15 | Altstadt/Süd | Innenstadt | 57 | 24,6 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Lindenthal | 392 | 16,8 % | 9,4 |
| Nippes | 362 | 15,5 % | 11,5 |
| Ehrenfeld | 356 | 15,3 % | 14,8 |
| Rodenkirchen | 304 | 13,1 % | 5,6 |
| Mülheim | 289 | 12,4 % | 5,5 |
| Kalk | 245 | 10,5 % | 6,5 |
| Innenstadt | 228 | 9,8 % | 13,9 |
| Porz | 110 | 4,7 % | 1,4 |
| Chorweiler | 43 | 1,8 % | 0,6 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/23745b6b0d60e38b285fadfed2a5d799d8e4486f/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **00–01 Uhr** (218 Fahrten). Ø Strecke heute: **1.883 m** Luftlinie, Ø Geschwindigkeit: **9,7 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 5 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 218 | 230,2 | 1.741 | 1.803 | 9,8 | 7,3 |
| 01–02 Uhr | 118 | 159,0 | 1.955 | 1.939 | 9,8 | 8,4 |
| 02–03 Uhr | 80 | 92,2 | 2.198 | 1.944 | 9,1 | 6,5 |
| 03–04 Uhr | 5 | 74,5 | 1.352 | 1.935 | 10,1 | 8,4 |
| 04–05 Uhr | 0 | 64,0 | – | 1.919 | – | 6,7 |
| 05–06 Uhr | 0 | 96,0 | – | 1.625 | – | 5,7 |
| 06–07 Uhr | 0 | 230,8 | – | 1.459 | – | 7,1 |
| 07–08 Uhr | 0 | 561,0 | – | 1.648 | – | 8,4 |
| 08–09 Uhr | 0 | 676,8 | – | 1.674 | – | 7,5 |
| 09–10 Uhr | 0 | 658,6 | – | 1.645 | – | 7,7 |
| 10–11 Uhr | 0 | 509,6 | – | 1.547 | – | 7,4 |
| 11–12 Uhr | 0 | 657,8 | – | 1.554 | – | 7,2 |
| 12–13 Uhr | 0 | 763,0 | – | 1.526 | – | 7,1 |
| 13–14 Uhr | 0 | 920,0 | – | 1.521 | – | 6,9 |
| 14–15 Uhr | 0 | 820,2 | – | 1.612 | – | 7,3 |
| 15–16 Uhr | 0 | 944,8 | – | 1.600 | – | 6,3 |
| 16–17 Uhr | 0 | 1.035,4 | – | 1.591 | – | 6,9 |
| 17–18 Uhr | 0 | 1.170,0 | – | 1.732 | – | 7,1 |
| 18–19 Uhr | 0 | 1.072,2 | – | 1.619 | – | 7,2 |
| 19–20 Uhr | 0 | 925,4 | – | 1.571 | – | 6,9 |
| 20–21 Uhr | 0 | 728,4 | – | 1.564 | – | 6,9 |
| 21–22 Uhr | 0 | 604,8 | – | 1.595 | – | 7,1 |
| 22–23 Uhr | 0 | 490,0 | – | 1.691 | – | 7,7 |
| 23–24 Uhr | 0 | 328,4 | – | 1.631 | – | 6,9 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/23745b6b0d60e38b285fadfed2a5d799d8e4486f/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 2033 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 1886 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 1655 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 1597 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 1570 | 1,5 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 1205 | 1,1 |
| 7 | Ehrenfeld ↔ Lindenthal | 1163 | 2,2 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 1159 | 1,2 |
| 9 | Ehrenfeld ↔ Neustadt/Nord | 1117 | 1,8 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 1075 | 1,6 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `224994` | Bhf Stümpen - KVB | 4,8 Tage |
| 2 | `220000` | außerhalb Kölns | 4,8 Tage |
| 3 | `225039` | Lindenthal | 4,8 Tage |
| 4 | `223386` | Mengenich, Heinrich-Mann-Straße | 4,8 Tage |
| 5 | `221113` | Altstadt/Nord | 4,8 Tage |
| 6 | `221245` | Teufelsbergstraße/Kallbergstraße | 4,8 Tage |
| 7 | `220048` | (H) Widdersdorf | 4,8 Tage |
| 8 | `221334` | Diepeschrather Str. (H) | 4,8 Tage |
| 9 | `220617` | Longericher Str/Hansenstraße | 4,8 Tage |
| 10 | `220625` | Bensberger Marktweg / Penningsfelder Weg | 4,8 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/23745b6b0d60e38b285fadfed2a5d799d8e4486f/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Do 17.12. | 421 | 792,8 | 1 | 2.387 | 42 |
| Mi 16.12. | 16.920 | 27.183,7 | 77 | 2.275 | 289 |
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
