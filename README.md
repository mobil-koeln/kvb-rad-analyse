# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-14.%20Dezember%202026%2C%2022%3A12%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 14. Dezember 2026, 22:12 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.357-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.357"> <img src="https://img.shields.io/badge/Fahrten%20heute-13.095-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 13.095"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/254cbb46e8f4359d06feca4f1b4ce1256435e988/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.357 |
| … davon an einer Station | 635 |
| … davon frei im Stadtgebiet abgestellt | 1.722 |
| … davon außerhalb der Kölner Stadtgrenze | 76 |
| Fahrten heute | 13.095 |
| Bewegte Räder heute | 1.843 |
| Gefahrene Strecke heute (Luftlinie) | 20.007,5 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.528 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,6 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,4 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 33.675 |
| Abrufe des Live-Feeds | 756 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/254cbb46e8f4359d06feca4f1b4ce1256435e988/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Mo, 14. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224872` | 14 | 37,7 | 7,2 |
| 2 | `224591` | 16 | 37,0 | 5,4 |
| 3 | `223080` | 21 | 34,8 | 5,2 |
| 4 | `220972` | 16 | 34,4 | 5,7 |
| 5 | `222128` | 15 | 34,0 | 6,4 |
| 6 | `220577` | 17 | 31,4 | 4,2 |
| 7 | `222359` | 20 | 31,3 | 3,0 |
| 8 | `221515` | 15 | 31,3 | 4,4 |
| 9 | `224456` | 18 | 31,1 | 3,9 |
| 10 | `221834` | 16 | 31,0 | 7,8 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224872` | 14 | 37,7 | 7,2 |
| 2 | `224591` | 16 | 37,0 | 5,4 |
| 3 | `223080` | 21 | 34,8 | 5,2 |
| 4 | `220972` | 16 | 34,4 | 5,7 |
| 5 | `222128` | 15 | 34,0 | 6,4 |
| 6 | `220577` | 17 | 31,4 | 4,2 |
| 7 | `222359` | 20 | 31,3 | 3,0 |
| 8 | `221515` | 15 | 31,3 | 4,4 |
| 9 | `224456` | 18 | 31,1 | 3,9 |
| 10 | `221834` | 16 | 31,0 | 7,8 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221515` | 40 | 74,6 | 4,4 |
| 2 | `224302` | 36 | 72,6 | 5,0 |
| 3 | `220198` | 30 | 69,9 | 7,5 |
| 4 | `220155` | 48 | 69,5 | 5,1 |
| 5 | `223092` | 32 | 69,5 | 5,7 |
| 6 | `222641` | 35 | 68,9 | 6,5 |
| 7 | `222720` | 39 | 68,9 | 4,5 |
| 8 | `224583` | 38 | 68,9 | 6,0 |
| 9 | `224605` | 39 | 68,6 | 6,2 |
| 10 | `224249` | 40 | 67,7 | 5,0 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221515` | 40 | 74,6 | 4,4 |
| 2 | `224302` | 36 | 72,6 | 5,0 |
| 3 | `220198` | 30 | 69,9 | 7,5 |
| 4 | `220155` | 48 | 69,5 | 5,1 |
| 5 | `223092` | 32 | 69,5 | 5,7 |
| 6 | `222641` | 35 | 68,9 | 6,5 |
| 7 | `222720` | 39 | 68,9 | 4,5 |
| 8 | `224583` | 38 | 68,9 | 6,0 |
| 9 | `224605` | 39 | 68,6 | 6,2 |
| 10 | `224249` | 40 | 67,7 | 5,0 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/254cbb46e8f4359d06feca4f1b4ce1256435e988/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/254cbb46e8f4359d06feca4f1b4ce1256435e988/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/254cbb46e8f4359d06feca4f1b4ce1256435e988/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Mülheim | Mülheim | 153 | 21,4 |
| 2 | Sülz | Lindenthal | 119 | 23,1 |
| 3 | Ehrenfeld | Ehrenfeld | 106 | 28,0 |
| 4 | Nippes | Nippes | 95 | 31,7 |
| 5 | Niehl | Nippes | 86 | 7,2 |
| 6 | Deutz | Innenstadt | 82 | 15,5 |
| 7 | Zollstock | Rodenkirchen | 82 | 16,3 |
| 8 | Neuehrenfeld | Ehrenfeld | 74 | 29,2 |
| 9 | Altstadt/Süd | Innenstadt | 71 | 30,7 |
| 10 | Ossendorf | Ehrenfeld | 68 | 10,0 |
| 11 | Altstadt/Nord | Innenstadt | 68 | 27,5 |
| 12 | Lindenthal | Lindenthal | 68 | 8,9 |
| 13 | Müngersdorf | Lindenthal | 64 | 12,6 |
| 14 | Neustadt/Süd | Innenstadt | 63 | 22,0 |
| 15 | Kalk | Kalk | 63 | 21,7 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Lindenthal | 421 | 18,5 % | 10,1 |
| Innenstadt | 332 | 14,6 % | 20,2 |
| Ehrenfeld | 322 | 14,1 % | 13,4 |
| Nippes | 304 | 13,3 % | 9,6 |
| Mülheim | 296 | 13,0 % | 5,6 |
| Rodenkirchen | 232 | 10,2 % | 4,3 |
| Kalk | 228 | 10,0 % | 6,0 |
| Porz | 102 | 4,5 % | 1,3 |
| Chorweiler | 44 | 1,9 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/254cbb46e8f4359d06feca4f1b4ce1256435e988/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **17–18 Uhr** (1.116 Fahrten). Ø Strecke heute: **1.528 m** Luftlinie, Ø Geschwindigkeit: **7,6 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 2 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 101 | 503,0 | 1.698 | 1.983 | 5,0 | 7,6 |
| 01–02 Uhr | 63 | 392,0 | 2.311 | 1.934 | 5,2 | 8,7 |
| 02–03 Uhr | 42 | 223,0 | 1.789 | 1.831 | 3,4 | 7,3 |
| 03–04 Uhr | 37 | 185,0 | 1.572 | 1.899 | 9,5 | 8,2 |
| 04–05 Uhr | 40 | 116,0 | 1.958 | 1.802 | 5,5 | 7,3 |
| 05–06 Uhr | 98 | 91,0 | 1.600 | 1.630 | 6,5 | 3,2 |
| 06–07 Uhr | 258 | 55,0 | 1.432 | 1.467 | 7,3 | 3,2 |
| 07–08 Uhr | 844 | 70,5 | 1.616 | 1.620 | 8,4 | 8,9 |
| 08–09 Uhr | 954 | 214,0 | 1.678 | 1.529 | 7,8 | 7,4 |
| 09–10 Uhr | 837 | 372,0 | 1.655 | 1.578 | 7,7 | 8,5 |
| 10–11 Uhr | 511 | 441,0 | 1.477 | 1.517 | 8,0 | 7,3 |
| 11–12 Uhr | 750 | 478,5 | 1.475 | 1.608 | 7,8 | 7,6 |
| 12–13 Uhr | 811 | 657,5 | 1.440 | 1.657 | 7,4 | 7,5 |
| 13–14 Uhr | 920 | 788,5 | 1.364 | 1.704 | 7,1 | 6,8 |
| 14–15 Uhr | 630 | 769,0 | 1.274 | 1.884 | 7,3 | 7,5 |
| 15–16 Uhr | 888 | 721,5 | 1.524 | 1.647 | 7,7 | 6,8 |
| 16–17 Uhr | 1.032 | 744,5 | 1.530 | 1.591 | 7,5 | 7,7 |
| 17–18 Uhr | 1.116 | 868,0 | 1.566 | 1.963 | 7,5 | 7,1 |
| 18–19 Uhr | 948 | 807,0 | 1.494 | 1.664 | 7,8 | 7,7 |
| 19–20 Uhr | 918 | 728,0 | 1.550 | 1.579 | 7,8 | 6,6 |
| 20–21 Uhr | 709 | 589,0 | 1.530 | 1.557 | 8,7 | 7,8 |
| 21–22 Uhr | 563 | 495,0 | 1.592 | 1.456 | 8,9 | 6,4 |
| 22–23 Uhr | 25 | 418,5 | 619 | 1.640 | 9,8 | 7,7 |
| 23–24 Uhr | 0 | 345,0 | – | 1.696 | – | 7,8 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/254cbb46e8f4359d06feca4f1b4ce1256435e988/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 925 | 1,6 |
| 2 | Lindenthal ↔ Sülz | 863 | 1,2 |
| 3 | Altstadt/Süd ↔ Neustadt/Süd | 806 | 1,1 |
| 4 | Altstadt/Nord ↔ Neustadt/Nord | 788 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 779 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 615 | 1,1 |
| 7 | Altstadt/Nord ↔ Altstadt/Süd | 579 | 1,2 |
| 8 | Ehrenfeld ↔ Lindenthal | 565 | 2,1 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 561 | 1,7 |
| 10 | Ehrenfeld ↔ Neustadt/Nord | 528 | 1,8 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `221207` | (H) Humboldtstr | 2,6 Tage |
| 2 | `221059` | Anna-Lindh-Str. | 2,6 Tage |
| 3 | `221277` | Goffineweg   | 2,6 Tage |
| 4 | `224648` | Marspfortengasse | 2,6 Tage |
| 5 | `224635` | Mülheim | 2,6 Tage |
| 6 | `224640` | Bhf Stümpen - KVB | 2,6 Tage |
| 7 | `224647` | Heinrich-Rohlmann-Str. | 2,6 Tage |
| 8 | `221213` | Westend - Clemens-Hastrich-Straße | 2,6 Tage |
| 9 | `221245` | Teufelsbergstraße/Kallbergstraße | 2,6 Tage |
| 10 | `221391` | Lülsdorfer Straße (R) | 2,6 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/254cbb46e8f4359d06feca4f1b4ce1256435e988/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Mo 14.12. | 13.095 | 20.007,5 | 70 | 2.394 | 269 |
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
