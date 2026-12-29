# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-29.%20Dezember%202026%2C%2004%3A58%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 29. Dezember 2026, 04:58 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.236-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.236"> <img src="https://img.shields.io/badge/Fahrten%20heute-549-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 549"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/5a926ec07ac1521a7401ad38a1940e0f13011dfb/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.236 |
| … davon an einer Station | 688 |
| … davon frei im Stadtgebiet abgestellt | 1.548 |
| … davon außerhalb der Kölner Stadtgrenze | 48 |
| Fahrten heute | 549 |
| Bewegte Räder heute | 416 |
| Gefahrene Strecke heute (Luftlinie) | 1.104,4 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 2.012 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 9,0 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,8 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 189.269 |
| Abrufe des Live-Feeds | 4.919 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/5a926ec07ac1521a7401ad38a1940e0f13011dfb/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Di, 29. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223193` | 2 | 9,7 | 7,0 |
| 2 | `224682` | 3 | 9,1 | 5,6 |
| 3 | `221486` | 3 | 9,1 | 4,1 |
| 4 | `223502` | 3 | 9,1 | 4,4 |
| 5 | `224240` | 2 | 8,7 | 4,6 |
| 6 | `224457` | 1 | 8,5 | 8,5 |
| 7 | `224559` | 2 | 8,5 | 7,4 |
| 8 | `220093` | 2 | 8,2 | 6,7 |
| 9 | `223060` | 2 | 8,1 | 7,0 |
| 10 | `220833` | 3 | 8,0 | 4,2 |

</td>
<td valign="top">

<b>Diese Woche (KW 53)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224826` | 18 | 36,4 | 6,3 |
| 2 | `224065` | 13 | 31,8 | 6,8 |
| 3 | `224885` | 18 | 30,9 | 3,9 |
| 4 | `222701` | 11 | 30,2 | 4,4 |
| 5 | `220056` | 12 | 30,0 | 4,4 |
| 6 | `221899` | 9 | 28,9 | 4,9 |
| 7 | `220093` | 11 | 28,2 | 6,7 |
| 8 | `222178` | 16 | 28,0 | 3,5 |
| 9 | `222145` | 16 | 27,0 | 4,5 |
| 10 | `220177` | 15 | 26,9 | 4,6 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221479` | 156 | 275,1 | 5,5 |
| 2 | `222225` | 158 | 266,9 | 6,4 |
| 3 | `223351` | 163 | 265,0 | 6,9 |
| 4 | `222126` | 152 | 263,7 | 5,3 |
| 5 | `225082` | 146 | 261,0 | 7,0 |
| 6 | `221993` | 151 | 260,8 | 5,7 |
| 7 | `224087` | 161 | 259,9 | 6,9 |
| 8 | `222712` | 148 | 259,6 | 8,4 |
| 9 | `222641` | 155 | 259,1 | 6,5 |
| 10 | `221899` | 150 | 259,0 | 7,9 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221479` | 156 | 275,1 | 5,5 |
| 2 | `222225` | 158 | 266,9 | 6,4 |
| 3 | `223351` | 163 | 265,0 | 6,9 |
| 4 | `222126` | 152 | 263,7 | 5,3 |
| 5 | `225082` | 146 | 261,0 | 7,0 |
| 6 | `221993` | 151 | 260,8 | 5,7 |
| 7 | `224087` | 161 | 259,9 | 6,9 |
| 8 | `222712` | 148 | 259,6 | 8,4 |
| 9 | `222641` | 155 | 259,1 | 6,5 |
| 10 | `221899` | 150 | 259,0 | 7,9 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/5a926ec07ac1521a7401ad38a1940e0f13011dfb/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/5a926ec07ac1521a7401ad38a1940e0f13011dfb/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/5a926ec07ac1521a7401ad38a1940e0f13011dfb/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 9 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Mülheim | Mülheim | 131 | 18,3 |
| 2 | Altstadt/Nord | Innenstadt | 101 | 40,9 |
| 3 | Niehl | Nippes | 100 | 8,4 |
| 4 | Ossendorf | Ehrenfeld | 90 | 13,2 |
| 5 | Ehrenfeld | Ehrenfeld | 80 | 21,1 |
| 6 | Zollstock | Rodenkirchen | 74 | 14,7 |
| 7 | Sülz | Lindenthal | 74 | 14,3 |
| 8 | Deutz | Innenstadt | 73 | 13,8 |
| 9 | Poll | Porz | 73 | 14,1 |
| 10 | Neuehrenfeld | Ehrenfeld | 72 | 28,4 |
| 11 | Altstadt/Süd | Innenstadt | 69 | 29,8 |
| 12 | Lindenthal | Lindenthal | 68 | 8,9 |
| 13 | Kalk | Kalk | 64 | 22,0 |
| 14 | Müngersdorf | Lindenthal | 61 | 12,0 |
| 15 | Bickendorf | Ehrenfeld | 58 | 25,1 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Lindenthal | 343 | 15,7 % | 8,2 |
| Innenstadt | 339 | 15,5 % | 20,7 |
| Mülheim | 337 | 15,4 % | 6,4 |
| Ehrenfeld | 323 | 14,8 % | 13,4 |
| Nippes | 288 | 13,2 % | 9,1 |
| Rodenkirchen | 205 | 9,4 % | 3,8 |
| Kalk | 195 | 8,9 % | 5,2 |
| Porz | 116 | 5,3 % | 1,5 |
| Chorweiler | 42 | 1,9 % | 0,6 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/5a926ec07ac1521a7401ad38a1940e0f13011dfb/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **00–01 Uhr** (204 Fahrten). Ø Strecke heute: **2.012 m** Luftlinie, Ø Geschwindigkeit: **9,0 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 17 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 204 | 236,8 | 1.736 | 1.788 | 8,8 | 7,2 |
| 01–02 Uhr | 132 | 160,8 | 1.949 | 1.895 | 8,8 | 7,5 |
| 02–03 Uhr | 102 | 108,1 | 2.351 | 2.052 | 9,3 | 6,6 |
| 03–04 Uhr | 68 | 77,7 | 2.372 | 1.969 | 9,0 | 7,3 |
| 04–05 Uhr | 43 | 62,9 | 2.137 | 1.849 | 10,0 | 7,1 |
| 05–06 Uhr | 0 | 76,4 | – | 1.658 | – | 6,8 |
| 06–07 Uhr | 0 | 154,8 | – | 1.493 | – | 6,7 |
| 07–08 Uhr | 0 | 381,5 | – | 1.584 | – | 8,1 |
| 08–09 Uhr | 0 | 464,9 | – | 1.627 | – | 7,2 |
| 09–10 Uhr | 0 | 485,6 | – | 1.595 | – | 7,6 |
| 10–11 Uhr | 0 | 442,2 | – | 1.556 | – | 7,2 |
| 11–12 Uhr | 0 | 560,6 | – | 1.516 | – | 6,7 |
| 12–13 Uhr | 0 | 646,9 | – | 1.483 | – | 6,9 |
| 13–14 Uhr | 0 | 750,3 | – | 1.495 | – | 6,6 |
| 14–15 Uhr | 0 | 716,3 | – | 1.551 | – | 6,7 |
| 15–16 Uhr | 0 | 792,1 | – | 1.569 | – | 6,5 |
| 16–17 Uhr | 0 | 853,2 | – | 1.603 | – | 6,5 |
| 17–18 Uhr | 0 | 894,4 | – | 1.662 | – | 6,4 |
| 18–19 Uhr | 0 | 825,6 | – | 1.603 | – | 6,7 |
| 19–20 Uhr | 0 | 708,1 | – | 1.560 | – | 6,4 |
| 20–21 Uhr | 0 | 576,1 | – | 1.589 | – | 6,6 |
| 21–22 Uhr | 0 | 467,3 | – | 1.601 | – | 6,8 |
| 22–23 Uhr | 0 | 397,0 | – | 1.663 | – | 7,1 |
| 23–24 Uhr | 0 | 313,2 | – | 1.700 | – | 6,8 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/5a926ec07ac1521a7401ad38a1940e0f13011dfb/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Altstadt/Nord ↔ Neustadt/Nord | 5162 | 1,1 |
| 2 | Lindenthal ↔ Neustadt/Süd | 4496 | 1,6 |
| 3 | Lindenthal ↔ Sülz | 4439 | 1,2 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 4436 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 4115 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 3788 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 3476 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 3181 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 2940 | 1,7 |
| 10 | Ehrenfeld ↔ Lindenthal | 2714 | 2,2 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `220028` | Aldi Flittard | 16,9 Tage |
| 2 | `29852` | Bickendorf | 16,9 Tage |
| 3 | `221415` | (H) Auguste-Kowalski-Str. | 16,9 Tage |
| 4 | `221889` | Birkenweg (H) | 16,9 Tage |
| 5 | `224746` | Worringen | 16,9 Tage |
| 6 | `220190` | Birkenweg (H) | 16,9 Tage |
| 7 | `220210` | Fühlinger See/Stallagsbergweg | 16,9 Tage |
| 8 | `221245` | Teufelsbergstraße/Kallbergstraße | 16,9 Tage |
| 9 | `220195` | außerhalb Kölns | 16,9 Tage |
| 10 | `224572` | Mengenich, Heinrich-Mann-Straße | 16,9 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/5a926ec07ac1521a7401ad38a1940e0f13011dfb/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Di 29.12. | 549 | 1.104,4 | 9 | 2.215 | 60 |
| Mo 28.12. | 7.782 | 11.733,3 | 184 | 2.181 | 291 |
| So 27.12. | 5.718 | 9.234,6 | 62 | 2.153 | 292 |
| Sa 26.12. | 4.436 | 7.226,3 | 32 | 2.201 | 292 |
| Fr 25.12. | 3.345 | 5.166,7 | 22 | 2.251 | 292 |
| Do 24.12. | 4.483 | 6.446,4 | 154 | 2.275 | 292 |
| Mi 23.12. | 9.661 | 14.622,2 | 142 | 2.231 | 291 |
| Di 22.12. | 14.543 | 23.376,5 | 169 | 2.216 | 292 |
| Mo 21.12. | 13.813 | 21.385,8 | 125 | 2.235 | 291 |
| So 20.12. | 10.583 | 18.294,2 | 120 | 2.271 | 293 |
| Sa 19.12. | 12.631 | 20.274,4 | 90 | 2.242 | 294 |
| Fr 18.12. | 16.803 | 26.846,2 | 99 | 2.271 | 291 |
| Do 17.12. | 16.775 | 26.683,3 | 154 | 2.303 | 293 |
| Mi 16.12. | 16.948 | 27.260,8 | 77 | 2.275 | 289 |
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
