# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-19.%20Dezember%202026%2C%2020%3A27%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 19. Dezember 2026, 20:27 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.184-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.184"> <img src="https://img.shields.io/badge/Fahrten%20heute-10.245-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 10.245"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/0defa335cde98071a1b83ff5e63a580fca716420/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.184 |
| … davon an einer Station | 695 |
| … davon frei im Stadtgebiet abgestellt | 1.489 |
| … davon außerhalb der Kölner Stadtgrenze | 47 |
| Fahrten heute | 10.245 |
| Bewegte Räder heute | 1.616 |
| Gefahrene Strecke heute (Luftlinie) | 16.241,3 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.585 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,4 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,8 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 111.969 |
| Abrufe des Live-Feeds | 2.190 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/0defa335cde98071a1b83ff5e63a580fca716420/docs/images/top-raeder.svg" width="800"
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
| 1 | `224031` | 19 | 37,3 | 5,4 |
| 2 | `224249` | 19 | 35,4 | 3,5 |
| 3 | `224209` | 15 | 32,4 | 4,0 |
| 4 | `224802` | 13 | 32,1 | 4,8 |
| 5 | `224979` | 22 | 31,9 | 2,4 |
| 6 | `222800` | 17 | 31,4 | 3,8 |
| 7 | `222641` | 14 | 30,8 | 5,3 |
| 8 | `224480` | 15 | 30,2 | 4,8 |
| 9 | `224838` | 14 | 29,4 | 4,1 |
| 10 | `220137` | 19 | 28,8 | 4,0 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221993` | 92 | 159,1 | 5,7 |
| 2 | `222800` | 82 | 150,6 | 5,2 |
| 3 | `224962` | 84 | 148,3 | 4,8 |
| 4 | `222238` | 77 | 146,3 | 7,3 |
| 5 | `222178` | 82 | 143,6 | 5,2 |
| 6 | `222225` | 83 | 141,8 | 5,4 |
| 7 | `221705` | 82 | 140,1 | 6,8 |
| 8 | `223251` | 81 | 136,8 | 4,8 |
| 9 | `221946` | 83 | 136,0 | 5,0 |
| 10 | `220810` | 79 | 134,3 | 5,1 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222641` | 100 | 180,2 | 6,5 |
| 2 | `221705` | 99 | 171,8 | 6,8 |
| 3 | `224962` | 94 | 171,1 | 10,8 |
| 4 | `224497` | 94 | 168,0 | 8,0 |
| 5 | `223009` | 104 | 167,2 | 5,0 |
| 6 | `222800` | 90 | 166,8 | 6,2 |
| 7 | `224678` | 106 | 166,3 | 4,8 |
| 8 | `221471` | 99 | 165,4 | 4,8 |
| 9 | `224249` | 99 | 164,6 | 5,0 |
| 10 | `223896` | 102 | 163,0 | 4,9 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222641` | 100 | 180,2 | 6,5 |
| 2 | `221705` | 99 | 171,8 | 6,8 |
| 3 | `224962` | 94 | 171,1 | 10,8 |
| 4 | `224497` | 94 | 168,0 | 8,0 |
| 5 | `223009` | 104 | 167,2 | 5,0 |
| 6 | `222800` | 90 | 166,8 | 6,2 |
| 7 | `224678` | 106 | 166,3 | 4,8 |
| 8 | `221471` | 99 | 165,4 | 4,8 |
| 9 | `224249` | 99 | 164,6 | 5,0 |
| 10 | `223896` | 102 | 163,0 | 4,9 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/0defa335cde98071a1b83ff5e63a580fca716420/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/0defa335cde98071a1b83ff5e63a580fca716420/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/0defa335cde98071a1b83ff5e63a580fca716420/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 12 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 156 | 63,2 |
| 2 | Mülheim | Mülheim | 135 | 18,8 |
| 3 | Neustadt/Süd | Innenstadt | 120 | 41,9 |
| 4 | Neustadt/Nord | Innenstadt | 101 | 29,2 |
| 5 | Deutz | Innenstadt | 84 | 15,8 |
| 6 | Altstadt/Süd | Innenstadt | 84 | 36,3 |
| 7 | Niehl | Nippes | 83 | 6,9 |
| 8 | Ossendorf | Ehrenfeld | 79 | 11,6 |
| 9 | Sülz | Lindenthal | 71 | 13,8 |
| 10 | Nippes | Nippes | 65 | 21,7 |
| 11 | Kalk | Kalk | 65 | 22,3 |
| 12 | Humboldt/Gremberg | Kalk | 57 | 20,0 |
| 13 | Ehrenfeld | Ehrenfeld | 57 | 15,1 |
| 14 | Poll | Porz | 56 | 10,8 |
| 15 | Bilderstöckchen | Nippes | 46 | 12,3 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 545 | 25,5 % | 33,2 |
| Nippes | 295 | 13,8 % | 9,3 |
| Mülheim | 294 | 13,8 % | 5,6 |
| Ehrenfeld | 248 | 11,6 % | 10,3 |
| Kalk | 238 | 11,1 % | 6,3 |
| Lindenthal | 218 | 10,2 % | 5,2 |
| Rodenkirchen | 155 | 7,3 % | 2,8 |
| Porz | 102 | 4,8 % | 1,3 |
| Chorweiler | 42 | 2,0 % | 0,6 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/0defa335cde98071a1b83ff5e63a580fca716420/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **18–19 Uhr** (988 Fahrten). Ø Strecke heute: **1.585 m** Luftlinie, Ø Geschwindigkeit: **7,4 km/h**.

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
| 07–08 Uhr | 126 | 627,4 | 1.660 | 1.597 | 6,6 | 8,2 |
| 08–09 Uhr | 233 | 744,9 | 1.560 | 1.674 | 7,7 | 7,6 |
| 09–10 Uhr | 328 | 715,1 | 1.490 | 1.641 | 8,0 | 7,8 |
| 10–11 Uhr | 443 | 540,6 | 1.554 | 1.549 | 8,2 | 7,3 |
| 11–12 Uhr | 448 | 693,9 | 1.435 | 1.540 | 7,6 | 6,7 |
| 12–13 Uhr | 554 | 801,1 | 1.506 | 1.495 | 7,3 | 7,0 |
| 13–14 Uhr | 712 | 976,9 | 1.527 | 1.492 | 6,7 | 6,6 |
| 14–15 Uhr | 876 | 875,6 | 1.559 | 1.569 | 7,1 | 7,0 |
| 15–16 Uhr | 908 | 1.026,6 | 1.545 | 1.586 | 7,1 | 6,6 |
| 16–17 Uhr | 916 | 1.093,3 | 1.525 | 1.604 | 6,9 | 6,5 |
| 17–18 Uhr | 912 | 1.225,0 | 1.538 | 1.702 | 7,2 | 6,5 |
| 18–19 Uhr | 988 | 1.136,3 | 1.595 | 1.627 | 7,4 | 6,6 |
| 19–20 Uhr | 898 | 970,6 | 1.628 | 1.581 | 7,8 | 6,4 |
| 20–21 Uhr | 183 | 762,4 | 1.128 | 1.573 | 9,2 | 6,5 |
| 21–22 Uhr | 0 | 623,4 | – | 1.624 | – | 6,7 |
| 22–23 Uhr | 0 | 517,6 | – | 1.706 | – | 7,0 |
| 23–24 Uhr | 0 | 379,9 | – | 1.670 | – | 6,3 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/0defa335cde98071a1b83ff5e63a580fca716420/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 3094 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 2985 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 2827 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 2695 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 2518 | 1,5 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 2112 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 1998 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 1856 | 1,2 |
| 9 | Ehrenfeld ↔ Lindenthal | 1821 | 2,1 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 1763 | 1,6 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `221687` | S Volkhovener Weg (R) | 7,5 Tage |
| 2 | `221880` | Klettenberg | 7,5 Tage |
| 3 | `221817` | Rath/Heumar | 7,5 Tage |
| 4 | `221415` | (H) Auguste-Kowalski-Str. | 7,5 Tage |
| 5 | `221917` | Rodenkirchenbad (R) | 7,5 Tage |
| 6 | `221889` | Birkenweg (H) | 7,5 Tage |
| 7 | `224848` | Teufelsbergstraße/Kallbergstraße | 7,5 Tage |
| 8 | `224853` | Ossendorf | 7,5 Tage |
| 9 | `224842` | Niehl | 7,5 Tage |
| 10 | `224857` | Longericher Str/Hansenstraße | 7,5 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/0defa335cde98071a1b83ff5e63a580fca716420/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Sa 19.12. | 10.245 | 16.241,3 | 68 | 2.246 | 251 |
| Fr 18.12. | 16.802 | 26.845,6 | 99 | 2.271 | 291 |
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
