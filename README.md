# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-19.%20Dezember%202026%2C%2011%3A36%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 19. Dezember 2026, 11:36 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.286-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.286"> <img src="https://img.shields.io/badge/Fahrten%20heute-3.034-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 3.034"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/75dc2bf972d397859cd3a39124cb4addd7369f73/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.286 |
| … davon an einer Station | 750 |
| … davon frei im Stadtgebiet abgestellt | 1.536 |
| … davon außerhalb der Kölner Stadtgrenze | 50 |
| Fahrten heute | 3.034 |
| Bewegte Räder heute | 1.184 |
| Gefahrene Strecke heute (Luftlinie) | 5.095,5 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.679 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,1 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,9 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 104.744 |
| Abrufe des Live-Feeds | 2.081 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/75dc2bf972d397859cd3a39124cb4addd7369f73/docs/images/top-raeder.svg" width="800"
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
| 1 | `224979` | 12 | 17,2 | 2,2 |
| 2 | `224097` | 7 | 16,3 | 3,8 |
| 3 | `222126` | 6 | 16,2 | 4,2 |
| 4 | `221708` | 8 | 16,1 | 3,1 |
| 5 | `222052` | 8 | 15,2 | 3,8 |
| 6 | `223180` | 9 | 15,1 | 4,5 |
| 7 | `220358` | 5 | 14,7 | 6,2 |
| 8 | `224480` | 5 | 14,5 | 4,8 |
| 9 | `224951` | 4 | 14,3 | 5,2 |
| 10 | `224415` | 4 | 14,2 | 4,4 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221993` | 78 | 140,9 | 5,7 |
| 2 | `222178` | 78 | 140,0 | 5,2 |
| 3 | `222238` | 69 | 135,0 | 7,3 |
| 4 | `222800` | 71 | 132,1 | 5,2 |
| 5 | `224962` | 74 | 132,1 | 4,8 |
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
| 3 | `222178` | 92 | 155,5 | 5,2 |
| 4 | `224962` | 84 | 154,9 | 10,8 |
| 5 | `224497` | 86 | 154,8 | 8,0 |
| 6 | `221705` | 90 | 154,5 | 5,5 |
| 7 | `222126` | 84 | 154,4 | 5,0 |
| 8 | `221471` | 91 | 154,1 | 4,8 |
| 9 | `224678` | 96 | 154,0 | 4,8 |
| 10 | `222712` | 90 | 153,4 | 5,5 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223009` | 99 | 162,4 | 5,0 |
| 2 | `222641` | 92 | 162,3 | 6,5 |
| 3 | `222178` | 92 | 155,5 | 5,2 |
| 4 | `224962` | 84 | 154,9 | 10,8 |
| 5 | `224497` | 86 | 154,8 | 8,0 |
| 6 | `221705` | 90 | 154,5 | 5,5 |
| 7 | `222126` | 84 | 154,4 | 5,0 |
| 8 | `221471` | 91 | 154,1 | 4,8 |
| 9 | `224678` | 96 | 154,0 | 4,8 |
| 10 | `222712` | 90 | 153,4 | 5,5 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/75dc2bf972d397859cd3a39124cb4addd7369f73/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/75dc2bf972d397859cd3a39124cb4addd7369f73/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/75dc2bf972d397859cd3a39124cb4addd7369f73/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 11 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 156 | 63,2 |
| 2 | Mülheim | Mülheim | 124 | 17,3 |
| 3 | Niehl | Nippes | 105 | 8,8 |
| 4 | Nippes | Nippes | 98 | 32,7 |
| 5 | Sülz | Lindenthal | 93 | 18,0 |
| 6 | Ossendorf | Ehrenfeld | 91 | 13,4 |
| 7 | Zollstock | Rodenkirchen | 87 | 17,3 |
| 8 | Kalk | Kalk | 82 | 28,2 |
| 9 | Deutz | Innenstadt | 77 | 14,5 |
| 10 | Ehrenfeld | Ehrenfeld | 76 | 20,1 |
| 11 | Lindenthal | Lindenthal | 70 | 9,2 |
| 12 | Neustadt/Süd | Innenstadt | 60 | 21,0 |
| 13 | Neuehrenfeld | Ehrenfeld | 56 | 22,1 |
| 14 | Humboldt/Gremberg | Kalk | 55 | 19,3 |
| 15 | Bickendorf | Ehrenfeld | 52 | 22,5 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 370 | 16,6 % | 22,6 |
| Nippes | 352 | 15,7 % | 11,2 |
| Ehrenfeld | 306 | 13,7 % | 12,7 |
| Lindenthal | 301 | 13,5 % | 7,2 |
| Mülheim | 275 | 12,3 % | 5,2 |
| Kalk | 260 | 11,6 % | 6,9 |
| Rodenkirchen | 234 | 10,5 % | 4,3 |
| Porz | 94 | 4,2 % | 1,2 |
| Chorweiler | 43 | 1,9 % | 0,6 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/75dc2bf972d397859cd3a39124cb4addd7369f73/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **00–01 Uhr** (546 Fahrten). Ø Strecke heute: **1.679 m** Luftlinie, Ø Geschwindigkeit: **8,1 km/h**.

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
| 08–09 Uhr | 233 | 744,9 | 1.560 | 1.674 | 7,7 | 7,6 |
| 09–10 Uhr | 328 | 715,1 | 1.490 | 1.641 | 8,0 | 7,8 |
| 10–11 Uhr | 442 | 540,6 | 1.550 | 1.549 | 8,2 | 7,3 |
| 11–12 Uhr | 186 | 693,9 | 1.266 | 1.540 | 9,1 | 6,7 |
| 12–13 Uhr | 0 | 801,1 | – | 1.495 | – | 7,0 |
| 13–14 Uhr | 0 | 976,7 | – | 1.492 | – | 6,7 |
| 14–15 Uhr | 0 | 875,3 | – | 1.569 | – | 7,2 |
| 15–16 Uhr | 0 | 1.026,6 | – | 1.586 | – | 6,6 |
| 16–17 Uhr | 0 | 1.093,1 | – | 1.603 | – | 6,6 |
| 17–18 Uhr | 0 | 1.224,9 | – | 1.702 | – | 6,5 |
| 18–19 Uhr | 0 | 1.136,1 | – | 1.627 | – | 6,7 |
| 19–20 Uhr | 0 | 970,4 | – | 1.581 | – | 6,5 |
| 20–21 Uhr | 0 | 762,3 | – | 1.573 | – | 6,6 |
| 21–22 Uhr | 0 | 623,1 | – | 1.624 | – | 7,0 |
| 22–23 Uhr | 0 | 517,4 | – | 1.706 | – | 7,1 |
| 23–24 Uhr | 0 | 379,4 | – | 1.670 | – | 6,7 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/75dc2bf972d397859cd3a39124cb4addd7369f73/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 2965 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 2868 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 2610 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 2468 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 2329 | 1,5 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 1977 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 1842 | 1,8 |
| 8 | Ehrenfeld ↔ Lindenthal | 1740 | 2,2 |
| 9 | Altstadt/Nord ↔ Altstadt/Süd | 1729 | 1,2 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 1644 | 1,7 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `29852` | Bickendorf | 7,2 Tage |
| 2 | `225092` | Teufelsbergstraße/Kallbergstraße | 7,2 Tage |
| 3 | `224095` | Adolf-Menzel-Str./Lukas-Cranach-Str. | 7,2 Tage |
| 4 | `224090` | Teufelsbergstraße/Kallbergstraße | 7,2 Tage |
| 5 | `220976` | Adolf-Menzel-Str./Lukas-Cranach-Str. | 7,2 Tage |
| 6 | `220956` | Birkenweg (H) | 7,2 Tage |
| 7 | `224219` | Teufelsbergstraße/Kallbergstraße | 7,2 Tage |
| 8 | `224208` | Flittard (H) | 7,2 Tage |
| 9 | `224205` | Flittard (H) | 7,2 Tage |
| 10 | `224182` | Mülheim | 7,2 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/75dc2bf972d397859cd3a39124cb4addd7369f73/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Sa 19.12. | 3.034 | 5.095,5 | 26 | 2.297 | 142 |
| Fr 18.12. | 16.788 | 26.818,7 | 99 | 2.271 | 291 |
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
