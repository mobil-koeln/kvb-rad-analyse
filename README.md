# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-20.%20Dezember%202026%2C%2001%3A42%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 20. Dezember 2026, 01:42 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.286-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.286"> <img src="https://img.shields.io/badge/Fahrten%20heute-639-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 639"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/e1ee9a530c437a6fd247044b91c9ef48f7ab3d75/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.286 |
| … davon an einer Station | 649 |
| … davon frei im Stadtgebiet abgestellt | 1.637 |
| … davon außerhalb der Kölner Stadtgrenze | 49 |
| Fahrten heute | 639 |
| Bewegte Räder heute | 474 |
| Gefahrene Strecke heute (Luftlinie) | 1.225,8 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.918 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 9,4 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,8 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 114.981 |
| Abrufe des Live-Feeds | 2.254 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/e1ee9a530c437a6fd247044b91c9ef48f7ab3d75/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (So, 20. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221508` | 2 | 9,4 | 6,3 |
| 2 | `221741` | 2 | 8,8 | 5,7 |
| 3 | `222336` | 3 | 8,3 | 4,9 |
| 4 | `220711` | 3 | 8,2 | 3,9 |
| 5 | `224576` | 1 | 8,0 | 8,0 |
| 6 | `220011` | 2 | 8,0 | 4,4 |
| 7 | `223515` | 2 | 7,8 | 4,3 |
| 8 | `220272` | 2 | 7,5 | 6,2 |
| 9 | `224584` | 1 | 7,4 | 7,4 |
| 10 | `220321` | 3 | 7,3 | 3,2 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221993` | 92 | 159,1 | 5,7 |
| 2 | `222800` | 83 | 152,6 | 5,2 |
| 3 | `224962` | 86 | 149,8 | 4,8 |
| 4 | `222225` | 85 | 149,5 | 6,4 |
| 5 | `222238` | 77 | 146,3 | 7,3 |
| 6 | `221705` | 84 | 145,1 | 6,8 |
| 7 | `222178` | 82 | 143,6 | 5,2 |
| 8 | `224678` | 89 | 142,0 | 4,8 |
| 9 | `220810` | 82 | 141,5 | 5,7 |
| 10 | `223251` | 82 | 139,4 | 4,8 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222641` | 100 | 180,2 | 6,5 |
| 2 | `221705` | 101 | 176,8 | 6,8 |
| 3 | `224678` | 111 | 174,9 | 4,8 |
| 4 | `224962` | 96 | 172,6 | 10,8 |
| 5 | `224249` | 103 | 170,9 | 5,0 |
| 6 | `221471` | 102 | 169,3 | 4,8 |
| 7 | `222800` | 91 | 168,8 | 6,2 |
| 8 | `224497` | 94 | 168,0 | 8,0 |
| 9 | `224120` | 99 | 168,0 | 5,3 |
| 10 | `223009` | 104 | 167,2 | 5,0 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222641` | 100 | 180,2 | 6,5 |
| 2 | `221705` | 101 | 176,8 | 6,8 |
| 3 | `224678` | 111 | 174,9 | 4,8 |
| 4 | `224962` | 96 | 172,6 | 10,8 |
| 5 | `224249` | 103 | 170,9 | 5,0 |
| 6 | `221471` | 102 | 169,3 | 4,8 |
| 7 | `222800` | 91 | 168,8 | 6,2 |
| 8 | `224497` | 94 | 168,0 | 8,0 |
| 9 | `224120` | 99 | 168,0 | 5,3 |
| 10 | `223009` | 104 | 167,2 | 5,0 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/e1ee9a530c437a6fd247044b91c9ef48f7ab3d75/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/e1ee9a530c437a6fd247044b91c9ef48f7ab3d75/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/e1ee9a530c437a6fd247044b91c9ef48f7ab3d75/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 11 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Mülheim | Mülheim | 129 | 18,0 |
| 2 | Ehrenfeld | Ehrenfeld | 105 | 27,7 |
| 3 | Sülz | Lindenthal | 101 | 19,6 |
| 4 | Lindenthal | Lindenthal | 97 | 12,7 |
| 5 | Niehl | Nippes | 88 | 7,4 |
| 6 | Ossendorf | Ehrenfeld | 84 | 12,3 |
| 7 | Nippes | Nippes | 79 | 26,3 |
| 8 | Altstadt/Nord | Innenstadt | 76 | 30,8 |
| 9 | Neustadt/Nord | Innenstadt | 73 | 21,1 |
| 10 | Kalk | Kalk | 72 | 24,7 |
| 11 | Humboldt/Gremberg | Kalk | 69 | 24,2 |
| 12 | Deutz | Innenstadt | 68 | 12,8 |
| 13 | Neuehrenfeld | Ehrenfeld | 64 | 25,3 |
| 14 | Zollstock | Rodenkirchen | 63 | 12,5 |
| 15 | Altstadt/Süd | Innenstadt | 60 | 25,9 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Ehrenfeld | 338 | 15,1 % | 14,0 |
| Lindenthal | 331 | 14,8 % | 8,0 |
| Nippes | 323 | 14,4 % | 10,2 |
| Innenstadt | 321 | 14,3 % | 19,6 |
| Mülheim | 298 | 13,3 % | 5,7 |
| Kalk | 258 | 11,5 % | 6,8 |
| Rodenkirchen | 220 | 9,8 % | 4,0 |
| Porz | 104 | 4,6 % | 1,3 |
| Chorweiler | 44 | 2,0 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/e1ee9a530c437a6fd247044b91c9ef48f7ab3d75/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **00–01 Uhr** (486 Fahrten). Ø Strecke heute: **1.918 m** Luftlinie, Ø Geschwindigkeit: **9,4 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 8 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 486 | 277,9 | 2.031 | 1.797 | 9,3 | 7,1 |
| 01–02 Uhr | 153 | 185,3 | 1.561 | 1.918 | 9,8 | 8,2 |
| 02–03 Uhr | 0 | 115,1 | – | 1.963 | – | 7,0 |
| 03–04 Uhr | 0 | 88,6 | – | 1.946 | – | 8,6 |
| 04–05 Uhr | 0 | 73,7 | – | 1.944 | – | 6,8 |
| 05–06 Uhr | 0 | 98,6 | – | 1.615 | – | 5,9 |
| 06–07 Uhr | 0 | 228,3 | – | 1.458 | – | 7,0 |
| 07–08 Uhr | 0 | 564,8 | – | 1.599 | – | 8,1 |
| 08–09 Uhr | 0 | 680,9 | – | 1.669 | – | 7,6 |
| 09–10 Uhr | 0 | 666,8 | – | 1.632 | – | 7,8 |
| 10–11 Uhr | 0 | 528,4 | – | 1.549 | – | 7,4 |
| 11–12 Uhr | 0 | 663,1 | – | 1.532 | – | 6,8 |
| 12–13 Uhr | 0 | 770,4 | – | 1.496 | – | 6,9 |
| 13–14 Uhr | 0 | 943,8 | – | 1.495 | – | 6,6 |
| 14–15 Uhr | 0 | 875,8 | – | 1.568 | – | 7,0 |
| 15–16 Uhr | 0 | 1.011,8 | – | 1.582 | – | 6,6 |
| 16–17 Uhr | 0 | 1.071,4 | – | 1.595 | – | 6,5 |
| 17–18 Uhr | 0 | 1.186,2 | – | 1.686 | – | 6,5 |
| 18–19 Uhr | 0 | 1.118,1 | – | 1.624 | – | 6,6 |
| 19–20 Uhr | 0 | 963,6 | – | 1.588 | – | 6,5 |
| 20–21 Uhr | 0 | 767,8 | – | 1.578 | – | 6,6 |
| 21–22 Uhr | 0 | 623,0 | – | 1.621 | – | 6,9 |
| 22–23 Uhr | 0 | 521,5 | – | 1.697 | – | 7,0 |
| 23–24 Uhr | 0 | 401,6 | – | 1.682 | – | 6,6 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/e1ee9a530c437a6fd247044b91c9ef48f7ab3d75/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 3172 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 3039 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 2900 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 2768 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 2607 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 2170 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 2085 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 1888 | 1,2 |
| 9 | Ehrenfeld ↔ Lindenthal | 1854 | 2,1 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 1831 | 1,6 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `220028` | Aldi Flittard | 7,8 Tage |
| 2 | `225039` | Lindenthal | 7,8 Tage |
| 3 | `223995` | Fühlinger See/Stallagsbergweg | 7,8 Tage |
| 4 | `220625` | Bensberger Marktweg / Penningsfelder Weg | 7,8 Tage |
| 5 | `224095` | Adolf-Menzel-Str./Lukas-Cranach-Str. | 7,8 Tage |
| 6 | `224090` | Teufelsbergstraße/Kallbergstraße | 7,8 Tage |
| 7 | `224071` | DLR | 7,8 Tage |
| 8 | `223980` | Anna-Lindh-Str. | 7,8 Tage |
| 9 | `220749` | Zollstock | 7,8 Tage |
| 10 | `220746` | Bensberger Marktweg / Penningsfelder Weg | 7,8 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/e1ee9a530c437a6fd247044b91c9ef48f7ab3d75/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| So 20.12. | 639 | 1.225,8 | 2 | 2.248 | 21 |
| Sa 19.12. | 12.617 | 20.247,9 | 90 | 2.242 | 294 |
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
