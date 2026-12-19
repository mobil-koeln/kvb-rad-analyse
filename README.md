# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-19.%20Dezember%202026%2C%2010%3A31%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 19. Dezember 2026, 10:31 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.274-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.274"> <img src="https://img.shields.io/badge/Fahrten%20heute-2.523-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 2.523"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/056a5fd3754afff8d4171f5ed55b2827d8cbde00/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.274 |
| … davon an einer Station | 720 |
| … davon frei im Stadtgebiet abgestellt | 1.554 |
| … davon außerhalb der Kölner Stadtgrenze | 50 |
| Fahrten heute | 2.523 |
| Bewegte Räder heute | 1.090 |
| Gefahrene Strecke heute (Luftlinie) | 4.327,0 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.715 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,2 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,9 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 104.230 |
| Abrufe des Live-Feeds | 2.068 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/056a5fd3754afff8d4171f5ed55b2827d8cbde00/docs/images/top-raeder.svg" width="800"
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
| 2 | `224979` | 10 | 15,8 | 2,2 |
| 3 | `222052` | 8 | 15,2 | 3,8 |
| 4 | `224415` | 4 | 14,2 | 4,4 |
| 5 | `224097` | 6 | 13,9 | 3,8 |
| 6 | `220223` | 7 | 13,8 | 3,1 |
| 7 | `220137` | 9 | 13,8 | 4,0 |
| 8 | `222267` | 5 | 13,7 | 6,3 |
| 9 | `220139` | 5 | 13,5 | 5,9 |
| 10 | `222214` | 6 | 13,5 | 4,2 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222178` | 77 | 138,6 | 5,2 |
| 2 | `221993` | 76 | 137,2 | 5,7 |
| 3 | `222238` | 69 | 135,0 | 7,3 |
| 4 | `224962` | 74 | 132,1 | 4,8 |
| 5 | `222800` | 70 | 129,4 | 5,2 |
| 6 | `222225` | 75 | 129,2 | 5,4 |
| 7 | `221198` | 69 | 126,2 | 4,8 |
| 8 | `224271` | 78 | 125,3 | 4,9 |
| 9 | `222116` | 71 | 125,3 | 6,2 |
| 10 | `221899` | 61 | 125,2 | 7,9 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223009` | 99 | 162,4 | 5,0 |
| 2 | `222641` | 92 | 162,3 | 6,5 |
| 3 | `224962` | 84 | 154,9 | 10,8 |
| 4 | `222178` | 91 | 154,1 | 5,2 |
| 5 | `221471` | 91 | 154,1 | 4,8 |
| 6 | `224678` | 96 | 154,0 | 4,8 |
| 7 | `224497` | 85 | 153,6 | 8,0 |
| 8 | `221705` | 89 | 153,6 | 5,5 |
| 9 | `222712` | 90 | 153,4 | 5,5 |
| 10 | `224302` | 75 | 153,1 | 6,0 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223009` | 99 | 162,4 | 5,0 |
| 2 | `222641` | 92 | 162,3 | 6,5 |
| 3 | `224962` | 84 | 154,9 | 10,8 |
| 4 | `222178` | 91 | 154,1 | 5,2 |
| 5 | `221471` | 91 | 154,1 | 4,8 |
| 6 | `224678` | 96 | 154,0 | 4,8 |
| 7 | `224497` | 85 | 153,6 | 8,0 |
| 8 | `221705` | 89 | 153,6 | 5,5 |
| 9 | `222712` | 90 | 153,4 | 5,5 |
| 10 | `224302` | 75 | 153,1 | 6,0 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/056a5fd3754afff8d4171f5ed55b2827d8cbde00/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/056a5fd3754afff8d4171f5ed55b2827d8cbde00/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/056a5fd3754afff8d4171f5ed55b2827d8cbde00/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 11 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 131 | 53,1 |
| 2 | Mülheim | Mülheim | 128 | 17,9 |
| 3 | Nippes | Nippes | 105 | 35,0 |
| 4 | Sülz | Lindenthal | 105 | 20,4 |
| 5 | Niehl | Nippes | 101 | 8,4 |
| 6 | Zollstock | Rodenkirchen | 92 | 18,3 |
| 7 | Ossendorf | Ehrenfeld | 88 | 12,9 |
| 8 | Kalk | Kalk | 83 | 28,5 |
| 9 | Ehrenfeld | Ehrenfeld | 75 | 19,8 |
| 10 | Deutz | Innenstadt | 69 | 13,0 |
| 11 | Neustadt/Süd | Innenstadt | 61 | 21,3 |
| 12 | Lindenthal | Lindenthal | 61 | 8,0 |
| 13 | Humboldt/Gremberg | Kalk | 57 | 20,0 |
| 14 | Neuehrenfeld | Ehrenfeld | 57 | 22,5 |
| 15 | Bickendorf | Ehrenfeld | 54 | 23,4 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Nippes | 356 | 16,0 % | 11,3 |
| Innenstadt | 334 | 15,0 % | 20,4 |
| Lindenthal | 308 | 13,9 % | 7,4 |
| Ehrenfeld | 303 | 13,6 % | 12,6 |
| Mülheim | 283 | 12,7 % | 5,4 |
| Kalk | 262 | 11,8 % | 6,9 |
| Rodenkirchen | 240 | 10,8 % | 4,4 |
| Porz | 94 | 4,2 % | 1,2 |
| Chorweiler | 43 | 1,9 % | 0,6 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/056a5fd3754afff8d4171f5ed55b2827d8cbde00/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **00–01 Uhr** (546 Fahrten). Ø Strecke heute: **1.715 m** Luftlinie, Ø Geschwindigkeit: **8,2 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 7 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 546 | 233,0 | 1.875 | 1.767 | 7,6 | 7,3 |
| 01–02 Uhr | 401 | 149,3 | 1.830 | 1.957 | 8,3 | 8,2 |
| 02–03 Uhr | 243 | 93,8 | 1.768 | 2.047 | 7,2 | 6,9 |
| 03–04 Uhr | 181 | 73,2 | 1.778 | 2.015 | 8,0 | 8,8 |
| 04–05 Uhr | 121 | 65,8 | 2.064 | 1.908 | 9,7 | 6,2 |
| 05–06 Uhr | 120 | 95,0 | 1.723 | 1.592 | 9,6 | 5,4 |
| 06–07 Uhr | 108 | 248,3 | 1.383 | 1.463 | 7,2 | 6,9 |
| 07–08 Uhr | 125 | 627,4 | 1.663 | 1.597 | 9,3 | 8,2 |
| 08–09 Uhr | 231 | 744,9 | 1.562 | 1.674 | 8,6 | 7,6 |
| 09–10 Uhr | 323 | 715,1 | 1.490 | 1.641 | 8,8 | 7,8 |
| 10–11 Uhr | 124 | 540,6 | 1.306 | 1.549 | 9,8 | 7,3 |
| 11–12 Uhr | 0 | 693,7 | – | 1.540 | – | 6,9 |
| 12–13 Uhr | 0 | 801,1 | – | 1.495 | – | 7,0 |
| 13–14 Uhr | 0 | 976,7 | – | 1.492 | – | 6,7 |
| 14–15 Uhr | 0 | 875,3 | – | 1.569 | – | 7,2 |
| 15–16 Uhr | 0 | 1.026,6 | – | 1.586 | – | 6,6 |
| 16–17 Uhr | 0 | 1.093,1 | – | 1.603 | – | 6,6 |
| 17–18 Uhr | 0 | 1.224,7 | – | 1.702 | – | 6,6 |
| 18–19 Uhr | 0 | 1.136,1 | – | 1.627 | – | 6,7 |
| 19–20 Uhr | 0 | 970,4 | – | 1.581 | – | 6,5 |
| 20–21 Uhr | 0 | 762,3 | – | 1.573 | – | 6,6 |
| 21–22 Uhr | 0 | 623,0 | – | 1.624 | – | 7,0 |
| 22–23 Uhr | 0 | 517,4 | – | 1.706 | – | 7,1 |
| 23–24 Uhr | 0 | 379,4 | – | 1.670 | – | 6,7 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/056a5fd3754afff8d4171f5ed55b2827d8cbde00/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 2954 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 2861 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 2593 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 2456 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 2320 | 1,5 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 1968 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 1830 | 1,8 |
| 8 | Ehrenfeld ↔ Lindenthal | 1735 | 2,2 |
| 9 | Altstadt/Nord ↔ Altstadt/Süd | 1714 | 1,2 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 1631 | 1,7 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `29852` | Bickendorf | 7,1 Tage |
| 2 | `220996` | (H) Humboldtstr | 7,1 Tage |
| 3 | `221024` | Merkenich | 7,1 Tage |
| 4 | `221028` | Bensberger Marktweg / Penningsfelder Weg | 7,1 Tage |
| 5 | `221059` | Anna-Lindh-Str. | 7,1 Tage |
| 6 | `221170` | Niehl | 7,1 Tage |
| 7 | `220746` | Bensberger Marktweg / Penningsfelder Weg | 7,1 Tage |
| 8 | `221207` | (H) Humboldtstr | 7,1 Tage |
| 9 | `221245` | Teufelsbergstraße/Kallbergstraße | 7,1 Tage |
| 10 | `224857` | Longericher Str/Hansenstraße | 7,1 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/056a5fd3754afff8d4171f5ed55b2827d8cbde00/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Sa 19.12. | 2.523 | 4.327,0 | 26 | 2.300 | 129 |
| Fr 18.12. | 16.785 | 26.813,3 | 99 | 2.271 | 291 |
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
