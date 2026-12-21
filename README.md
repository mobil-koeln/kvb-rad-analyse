# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-21.%20Dezember%202026%2C%2007%3A50%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 21. Dezember 2026, 07:50 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.241-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.241"> <img src="https://img.shields.io/badge/Fahrten%20heute-929-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 929"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/7128cbbf49e065f7168d7a0de2952424049d2f72/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.241 |
| … davon an einer Station | 665 |
| … davon frei im Stadtgebiet abgestellt | 1.576 |
| … davon außerhalb der Kölner Stadtgrenze | 49 |
| Fahrten heute | 929 |
| Bewegte Räder heute | 628 |
| Gefahrene Strecke heute (Luftlinie) | 1.488,6 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.602 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 9,0 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,8 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 125.860 |
| Abrufe des Live-Feeds | 2.622 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/7128cbbf49e065f7168d7a0de2952424049d2f72/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Mo, 21. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223588` | 2 | 10,7 | 6,2 |
| 2 | `222984` | 2 | 10,3 | 7,9 |
| 3 | `224335` | 3 | 9,4 | 5,2 |
| 4 | `220719` | 1 | 9,3 | 9,3 |
| 5 | `221362` | 3 | 9,0 | 4,2 |
| 6 | `223416` | 2 | 8,8 | 4,6 |
| 7 | `220401` | 2 | 8,6 | 4,8 |
| 8 | `221653` | 1 | 8,4 | 8,4 |
| 9 | `224924` | 2 | 8,2 | 7,2 |
| 10 | `221305` | 3 | 7,9 | 3,9 |

</td>
<td valign="top">

<b>Diese Woche (KW 52)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223588` | 2 | 10,7 | 6,2 |
| 2 | `222984` | 2 | 10,3 | 7,9 |
| 3 | `224335` | 3 | 9,4 | 5,2 |
| 4 | `220719` | 1 | 9,3 | 9,3 |
| 5 | `221362` | 3 | 9,0 | 4,2 |
| 6 | `223416` | 2 | 8,8 | 4,6 |
| 7 | `220401` | 2 | 8,6 | 4,8 |
| 8 | `221653` | 1 | 8,4 | 8,4 |
| 9 | `224924` | 2 | 8,2 | 7,2 |
| 10 | `221305` | 3 | 7,9 | 3,9 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222800` | 103 | 199,3 | 6,2 |
| 2 | `221705` | 109 | 193,7 | 6,8 |
| 3 | `224120` | 111 | 192,1 | 5,3 |
| 4 | `224678` | 121 | 190,1 | 6,0 |
| 5 | `224249` | 113 | 189,9 | 5,0 |
| 6 | `224962` | 104 | 189,0 | 10,8 |
| 7 | `222641` | 107 | 188,3 | 6,5 |
| 8 | `224302` | 90 | 183,1 | 6,0 |
| 9 | `220150` | 106 | 183,0 | 7,1 |
| 10 | `224047` | 99 | 182,7 | 5,9 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222800` | 103 | 199,3 | 6,2 |
| 2 | `221705` | 109 | 193,7 | 6,8 |
| 3 | `224120` | 111 | 192,1 | 5,3 |
| 4 | `224678` | 121 | 190,1 | 6,0 |
| 5 | `224249` | 113 | 189,9 | 5,0 |
| 6 | `224962` | 104 | 189,0 | 10,8 |
| 7 | `222641` | 107 | 188,3 | 6,5 |
| 8 | `224302` | 90 | 183,1 | 6,0 |
| 9 | `220150` | 106 | 183,0 | 7,1 |
| 10 | `224047` | 99 | 182,7 | 5,9 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/7128cbbf49e065f7168d7a0de2952424049d2f72/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/7128cbbf49e065f7168d7a0de2952424049d2f72/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/7128cbbf49e065f7168d7a0de2952424049d2f72/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 11 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 124 | 50,2 |
| 2 | Mülheim | Mülheim | 122 | 17,0 |
| 3 | Niehl | Nippes | 95 | 7,9 |
| 4 | Nippes | Nippes | 95 | 31,7 |
| 5 | Ehrenfeld | Ehrenfeld | 92 | 24,3 |
| 6 | Sülz | Lindenthal | 89 | 17,3 |
| 7 | Lindenthal | Lindenthal | 87 | 11,4 |
| 8 | Ossendorf | Ehrenfeld | 85 | 12,5 |
| 9 | Kalk | Kalk | 84 | 28,9 |
| 10 | Deutz | Innenstadt | 80 | 15,1 |
| 11 | Bickendorf | Ehrenfeld | 76 | 32,9 |
| 12 | Zollstock | Rodenkirchen | 65 | 12,9 |
| 13 | Poll | Porz | 53 | 10,2 |
| 14 | Humboldt/Gremberg | Kalk | 51 | 17,9 |
| 15 | Höhenhaus | Mülheim | 49 | 9,5 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 344 | 15,7 % | 21,0 |
| Nippes | 329 | 15,0 % | 10,4 |
| Ehrenfeld | 321 | 14,6 % | 13,3 |
| Lindenthal | 300 | 13,7 % | 7,2 |
| Mülheim | 293 | 13,4 % | 5,6 |
| Kalk | 255 | 11,6 % | 6,8 |
| Rodenkirchen | 205 | 9,4 % | 3,8 |
| Porz | 97 | 4,4 % | 1,2 |
| Chorweiler | 48 | 2,2 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/7128cbbf49e065f7168d7a0de2952424049d2f72/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **07–08 Uhr** (319 Fahrten). Ø Strecke heute: **1.602 m** Luftlinie, Ø Geschwindigkeit: **9,0 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 9 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 122 | 304,2 | 1.532 | 1.843 | 8,9 | 7,1 |
| 01–02 Uhr | 96 | 199,6 | 2.087 | 1.896 | 10,0 | 7,9 |
| 02–03 Uhr | 45 | 134,2 | 2.279 | 1.987 | 7,0 | 7,0 |
| 03–04 Uhr | 33 | 100,9 | 2.458 | 1.952 | 6,5 | 7,8 |
| 04–05 Uhr | 42 | 79,9 | 1.620 | 1.899 | 6,8 | 7,1 |
| 05–06 Uhr | 71 | 98,9 | 1.443 | 1.671 | 9,8 | 6,3 |
| 06–07 Uhr | 201 | 210,4 | 1.622 | 1.457 | 9,7 | 7,0 |
| 07–08 Uhr | 319 | 510,2 | 1.320 | 1.597 | 9,7 | 8,2 |
| 08–09 Uhr | 0 | 623,7 | – | 1.668 | – | 7,4 |
| 09–10 Uhr | 0 | 627,2 | – | 1.632 | – | 7,8 |
| 10–11 Uhr | 0 | 521,7 | – | 1.565 | – | 7,4 |
| 11–12 Uhr | 0 | 651,6 | – | 1.545 | – | 6,8 |
| 12–13 Uhr | 0 | 759,7 | – | 1.520 | – | 7,0 |
| 13–14 Uhr | 0 | 918,0 | – | 1.523 | – | 6,7 |
| 14–15 Uhr | 0 | 871,9 | – | 1.582 | – | 7,1 |
| 15–16 Uhr | 0 | 990,1 | – | 1.593 | – | 6,7 |
| 16–17 Uhr | 0 | 1.044,0 | – | 1.610 | – | 6,6 |
| 17–18 Uhr | 0 | 1.144,7 | – | 1.687 | – | 6,6 |
| 18–19 Uhr | 0 | 1.070,4 | – | 1.630 | – | 6,7 |
| 19–20 Uhr | 0 | 924,3 | – | 1.591 | – | 6,4 |
| 20–21 Uhr | 0 | 737,7 | – | 1.577 | – | 6,7 |
| 21–22 Uhr | 0 | 594,4 | – | 1.626 | – | 6,7 |
| 22–23 Uhr | 0 | 501,8 | – | 1.687 | – | 7,0 |
| 23–24 Uhr | 0 | 387,1 | – | 1.684 | – | 6,6 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/7128cbbf49e065f7168d7a0de2952424049d2f72/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 3389 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 3254 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 3177 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 3048 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 2881 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 2383 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 2335 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 2049 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 2018 | 1,7 |
| 10 | Ehrenfeld ↔ Lindenthal | 1982 | 2,2 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `220028` | Aldi Flittard | 9,0 Tage |
| 2 | `225092` | Teufelsbergstraße/Kallbergstraße | 9,0 Tage |
| 3 | `221505` | (H) Merkenich Mitte (R) | 9,0 Tage |
| 4 | `29852` | Bickendorf | 9,0 Tage |
| 5 | `221687` | S Volkhovener Weg (R) | 9,0 Tage |
| 6 | `221207` | (H) Humboldtstr | 9,0 Tage |
| 7 | `224697` | Bensberger Marktweg / Penningsfelder Weg | 9,0 Tage |
| 8 | `224708` | (H) Auguste-Kowalski-Str. | 9,0 Tage |
| 9 | `221817` | Rath/Heumar | 9,0 Tage |
| 10 | `221059` | Anna-Lindh-Str. | 9,0 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/7128cbbf49e065f7168d7a0de2952424049d2f72/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Mo 21.12. | 929 | 1.488,6 | 24 | 2.349 | 96 |
| So 20.12. | 10.575 | 18.280,5 | 120 | 2.271 | 293 |
| Sa 19.12. | 12.631 | 20.274,4 | 90 | 2.242 | 294 |
| Fr 18.12. | 16.803 | 26.846,2 | 99 | 2.271 | 291 |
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
