# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-19.%20Dezember%202026%2C%2006%3A36%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 19. Dezember 2026, 06:36 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.327-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.327"> <img src="https://img.shields.io/badge/Fahrten%20heute-1.652-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 1.652"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/189f307deb07d74e1a69e4b86a2616fa3f7e3eb1/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.327 |
| … davon an einer Station | 637 |
| … davon frei im Stadtgebiet abgestellt | 1.690 |
| … davon außerhalb der Kölner Stadtgrenze | 50 |
| Fahrten heute | 1.652 |
| Bewegte Räder heute | 853 |
| Gefahrene Strecke heute (Luftlinie) | 3.001,6 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.817 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 9,1 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,9 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 103.350 |
| Abrufe des Live-Feeds | 2.021 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/189f307deb07d74e1a69e4b86a2616fa3f7e3eb1/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Sa, 19. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221708` | 8 | 16,1 | 3,1 |
| 2 | `220223` | 7 | 13,8 | 3,1 |
| 3 | `222267` | 5 | 13,7 | 6,3 |
| 4 | `223831` | 6 | 13,5 | 3,3 |
| 5 | `220139` | 4 | 12,9 | 5,9 |
| 6 | `222126` | 5 | 12,9 | 4,2 |
| 7 | `224979` | 8 | 12,5 | 2,2 |
| 8 | `224293` | 7 | 12,1 | 4,5 |
| 9 | `222052` | 7 | 11,4 | 1,9 |
| 10 | `222359` | 3 | 11,4 | 4,4 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222178` | 75 | 136,1 | 5,2 |
| 2 | `224962` | 74 | 132,1 | 4,8 |
| 3 | `221993` | 74 | 131,3 | 5,7 |
| 4 | `222238` | 68 | 129,9 | 7,3 |
| 5 | `222225` | 75 | 129,2 | 5,4 |
| 6 | `221198` | 69 | 126,2 | 4,8 |
| 7 | `224271` | 78 | 125,3 | 4,9 |
| 8 | `222116` | 71 | 125,3 | 6,2 |
| 9 | `221899` | 61 | 125,2 | 7,9 |
| 10 | `220387` | 70 | 124,6 | 7,4 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223009` | 99 | 162,4 | 5,0 |
| 2 | `222641` | 90 | 156,0 | 6,5 |
| 3 | `224962` | 84 | 154,9 | 10,8 |
| 4 | `221705` | 89 | 153,6 | 5,5 |
| 5 | `224302` | 75 | 153,1 | 6,0 |
| 6 | `224678` | 95 | 151,7 | 4,8 |
| 7 | `222178` | 89 | 151,6 | 5,2 |
| 8 | `222126` | 83 | 151,1 | 5,0 |
| 9 | `221899` | 80 | 149,3 | 7,9 |
| 10 | `224696` | 86 | 148,5 | 13,4 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223009` | 99 | 162,4 | 5,0 |
| 2 | `222641` | 90 | 156,0 | 6,5 |
| 3 | `224962` | 84 | 154,9 | 10,8 |
| 4 | `221705` | 89 | 153,6 | 5,5 |
| 5 | `224302` | 75 | 153,1 | 6,0 |
| 6 | `224678` | 95 | 151,7 | 4,8 |
| 7 | `222178` | 89 | 151,6 | 5,2 |
| 8 | `222126` | 83 | 151,1 | 5,0 |
| 9 | `221899` | 80 | 149,3 | 7,9 |
| 10 | `224696` | 86 | 148,5 | 13,4 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/189f307deb07d74e1a69e4b86a2616fa3f7e3eb1/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/189f307deb07d74e1a69e4b86a2616fa3f7e3eb1/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/189f307deb07d74e1a69e4b86a2616fa3f7e3eb1/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 11 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Mülheim | Mülheim | 129 | 18,0 |
| 2 | Sülz | Lindenthal | 120 | 23,3 |
| 3 | Nippes | Nippes | 120 | 40,0 |
| 4 | Zollstock | Rodenkirchen | 112 | 22,2 |
| 5 | Niehl | Nippes | 109 | 9,1 |
| 6 | Neuehrenfeld | Ehrenfeld | 94 | 37,1 |
| 7 | Ossendorf | Ehrenfeld | 90 | 13,2 |
| 8 | Lindenthal | Lindenthal | 79 | 10,3 |
| 9 | Kalk | Kalk | 76 | 26,1 |
| 10 | Humboldt/Gremberg | Kalk | 71 | 24,9 |
| 11 | Altstadt/Nord | Innenstadt | 64 | 25,9 |
| 12 | Ehrenfeld | Ehrenfeld | 63 | 16,6 |
| 13 | Altstadt/Süd | Innenstadt | 62 | 26,8 |
| 14 | Deutz | Innenstadt | 61 | 11,5 |
| 15 | Bickendorf | Ehrenfeld | 56 | 24,3 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Nippes | 388 | 17,0 % | 12,3 |
| Lindenthal | 352 | 15,5 % | 8,5 |
| Ehrenfeld | 334 | 14,7 % | 13,9 |
| Mülheim | 285 | 12,5 % | 5,4 |
| Rodenkirchen | 269 | 11,8 % | 4,9 |
| Kalk | 265 | 11,6 % | 7,0 |
| Innenstadt | 248 | 10,9 % | 15,1 |
| Porz | 92 | 4,0 % | 1,2 |
| Chorweiler | 43 | 1,9 % | 0,6 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/189f307deb07d74e1a69e4b86a2616fa3f7e3eb1/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **00–01 Uhr** (543 Fahrten). Ø Strecke heute: **1.817 m** Luftlinie, Ø Geschwindigkeit: **9,1 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 7 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 543 | 233,0 | 1.872 | 1.767 | 8,9 | 7,3 |
| 01–02 Uhr | 400 | 149,3 | 1.831 | 1.957 | 8,9 | 8,2 |
| 02–03 Uhr | 241 | 93,8 | 1.771 | 2.047 | 8,9 | 6,9 |
| 03–04 Uhr | 180 | 73,2 | 1.786 | 2.015 | 9,6 | 8,8 |
| 04–05 Uhr | 121 | 65,8 | 2.064 | 1.908 | 9,7 | 6,2 |
| 05–06 Uhr | 120 | 95,0 | 1.723 | 1.592 | 9,6 | 5,4 |
| 06–07 Uhr | 47 | 248,3 | 1.026 | 1.463 | 9,0 | 6,9 |
| 07–08 Uhr | 0 | 627,4 | – | 1.597 | – | 8,2 |
| 08–09 Uhr | 0 | 744,7 | – | 1.674 | – | 7,7 |
| 09–10 Uhr | 0 | 715,1 | – | 1.641 | – | 7,8 |
| 10–11 Uhr | 0 | 540,6 | – | 1.549 | – | 7,3 |
| 11–12 Uhr | 0 | 693,7 | – | 1.540 | – | 6,9 |
| 12–13 Uhr | 0 | 801,1 | – | 1.495 | – | 7,0 |
| 13–14 Uhr | 0 | 976,7 | – | 1.492 | – | 6,7 |
| 14–15 Uhr | 0 | 875,1 | – | 1.569 | – | 7,3 |
| 15–16 Uhr | 0 | 1.026,6 | – | 1.586 | – | 6,6 |
| 16–17 Uhr | 0 | 1.093,1 | – | 1.603 | – | 6,6 |
| 17–18 Uhr | 0 | 1.224,4 | – | 1.702 | – | 6,7 |
| 18–19 Uhr | 0 | 1.136,1 | – | 1.627 | – | 6,7 |
| 19–20 Uhr | 0 | 970,4 | – | 1.581 | – | 6,5 |
| 20–21 Uhr | 0 | 762,1 | – | 1.574 | – | 6,7 |
| 21–22 Uhr | 0 | 623,0 | – | 1.624 | – | 7,0 |
| 22–23 Uhr | 0 | 517,3 | – | 1.706 | – | 7,2 |
| 23–24 Uhr | 0 | 379,0 | – | 1.668 | – | 7,0 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/189f307deb07d74e1a69e4b86a2616fa3f7e3eb1/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 2930 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 2838 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 2582 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 2442 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 2300 | 1,5 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 1941 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 1817 | 1,8 |
| 8 | Ehrenfeld ↔ Lindenthal | 1732 | 2,2 |
| 9 | Altstadt/Nord ↔ Altstadt/Süd | 1686 | 1,2 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 1619 | 1,7 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `223386` | Mengenich, Heinrich-Mann-Straße | 7,0 Tage |
| 2 | `225039` | Lindenthal | 7,0 Tage |
| 3 | `224697` | Bensberger Marktweg / Penningsfelder Weg | 7,0 Tage |
| 4 | `224692` | Heinrich-Rohlmann-Str. | 7,0 Tage |
| 5 | `220806` | außerhalb Kölns | 7,0 Tage |
| 6 | `222744` | Klettenberg | 7,0 Tage |
| 7 | `223736` | (H) Rheinbergstr. (R) | 7,0 Tage |
| 8 | `223692` | Fühlinger See/Stallagsbergweg | 7,0 Tage |
| 9 | `223743` | Birkenweg (H) | 7,0 Tage |
| 10 | `222762` | (H) Humboldtstr | 7,0 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/189f307deb07d74e1a69e4b86a2616fa3f7e3eb1/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Sa 19.12. | 1.652 | 3.001,6 | 22 | 2.290 | 82 |
| Fr 18.12. | 16.776 | 26.794,8 | 99 | 2.271 | 291 |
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
