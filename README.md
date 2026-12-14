# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-14.%20Dezember%202026%2C%2016%3A17%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 14. Dezember 2026, 16:17 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.292-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.292"> <img src="https://img.shields.io/badge/Fahrten%20heute-7.836-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 7.836"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ab18d5184f701334c2a39e4e2a8c44dde3650e74/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.292 |
| … davon an einer Station | 740 |
| … davon frei im Stadtgebiet abgestellt | 1.552 |
| … davon außerhalb der Kölner Stadtgrenze | 82 |
| Fahrten heute | 7.836 |
| Bewegte Räder heute | 1.678 |
| Gefahrene Strecke heute (Luftlinie) | 11.783,8 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.504 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,8 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,4 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 28.416 |
| Abrufe des Live-Feeds | 684 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ab18d5184f701334c2a39e4e2a8c44dde3650e74/docs/images/top-raeder.svg" width="800"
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
| 1 | `224088` | 13 | 27,5 | 4,2 |
| 2 | `220972` | 11 | 23,4 | 5,7 |
| 3 | `224456` | 12 | 23,3 | 3,9 |
| 4 | `221926` | 10 | 22,9 | 6,6 |
| 5 | `224450` | 12 | 21,9 | 4,3 |
| 6 | `225082` | 9 | 21,7 | 5,1 |
| 7 | `224758` | 8 | 21,7 | 5,3 |
| 8 | `224872` | 7 | 21,1 | 7,2 |
| 9 | `221737` | 12 | 20,9 | 5,0 |
| 10 | `222128` | 7 | 20,9 | 6,4 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224088` | 13 | 27,5 | 4,2 |
| 2 | `220972` | 11 | 23,4 | 5,7 |
| 3 | `224456` | 12 | 23,3 | 3,9 |
| 4 | `221926` | 10 | 22,9 | 6,6 |
| 5 | `224450` | 12 | 21,9 | 4,3 |
| 6 | `225082` | 9 | 21,7 | 5,1 |
| 7 | `224758` | 8 | 21,7 | 5,3 |
| 8 | `224872` | 7 | 21,1 | 7,2 |
| 9 | `221737` | 12 | 20,9 | 5,0 |
| 10 | `222128` | 7 | 20,9 | 6,4 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221926` | 34 | 64,9 | 6,6 |
| 2 | `223092` | 31 | 63,8 | 5,0 |
| 3 | `221515` | 34 | 63,7 | 4,4 |
| 4 | `220198` | 25 | 63,5 | 7,5 |
| 5 | `224583` | 33 | 63,5 | 6,0 |
| 6 | `221642` | 31 | 60,7 | 6,0 |
| 7 | `224605` | 37 | 60,6 | 6,2 |
| 8 | `222641` | 26 | 60,6 | 6,5 |
| 9 | `222720` | 32 | 60,0 | 4,5 |
| 10 | `224302` | 30 | 58,6 | 4,8 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221926` | 34 | 64,9 | 6,6 |
| 2 | `223092` | 31 | 63,8 | 5,0 |
| 3 | `221515` | 34 | 63,7 | 4,4 |
| 4 | `220198` | 25 | 63,5 | 7,5 |
| 5 | `224583` | 33 | 63,5 | 6,0 |
| 6 | `221642` | 31 | 60,7 | 6,0 |
| 7 | `224605` | 37 | 60,6 | 6,2 |
| 8 | `222641` | 26 | 60,6 | 6,5 |
| 9 | `222720` | 32 | 60,0 | 4,5 |
| 10 | `224302` | 30 | 58,6 | 4,8 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ab18d5184f701334c2a39e4e2a8c44dde3650e74/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ab18d5184f701334c2a39e4e2a8c44dde3650e74/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ab18d5184f701334c2a39e4e2a8c44dde3650e74/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 11 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Lindenthal | Lindenthal | 160 | 20,9 |
| 2 | Mülheim | Mülheim | 131 | 18,3 |
| 3 | Altstadt/Nord | Innenstadt | 130 | 52,7 |
| 4 | Deutz | Innenstadt | 100 | 18,9 |
| 5 | Sülz | Lindenthal | 92 | 17,8 |
| 6 | Müngersdorf | Lindenthal | 90 | 17,8 |
| 7 | Neustadt/Süd | Innenstadt | 87 | 30,4 |
| 8 | Niehl | Nippes | 83 | 6,9 |
| 9 | Bickendorf | Ehrenfeld | 68 | 29,5 |
| 10 | Ossendorf | Ehrenfeld | 66 | 9,7 |
| 11 | Altstadt/Süd | Innenstadt | 65 | 28,1 |
| 12 | Nippes | Nippes | 63 | 21,0 |
| 13 | Ehrenfeld | Ehrenfeld | 63 | 16,6 |
| 14 | Kalk | Kalk | 63 | 21,7 |
| 15 | Neustadt/Nord | Innenstadt | 59 | 17,1 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Lindenthal | 481 | 21,8 % | 11,6 |
| Innenstadt | 441 | 20,0 % | 26,9 |
| Mülheim | 272 | 12,3 % | 5,2 |
| Nippes | 268 | 12,1 % | 8,5 |
| Ehrenfeld | 225 | 10,2 % | 9,3 |
| Kalk | 199 | 9,0 % | 5,3 |
| Rodenkirchen | 171 | 7,7 % | 3,1 |
| Porz | 100 | 4,5 % | 1,3 |
| Chorweiler | 53 | 2,4 % | 0,8 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ab18d5184f701334c2a39e4e2a8c44dde3650e74/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **08–09 Uhr** (951 Fahrten). Ø Strecke heute: **1.504 m** Luftlinie, Ø Geschwindigkeit: **7,8 km/h**.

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
| 06–07 Uhr | 257 | 55,0 | 1.381 | 1.467 | 8,8 | 3,2 |
| 07–08 Uhr | 844 | 70,5 | 1.616 | 1.620 | 8,4 | 8,9 |
| 08–09 Uhr | 951 | 214,0 | 1.675 | 1.529 | 9,2 | 7,4 |
| 09–10 Uhr | 837 | 372,0 | 1.655 | 1.578 | 7,7 | 8,5 |
| 10–11 Uhr | 511 | 441,0 | 1.477 | 1.517 | 8,0 | 7,3 |
| 11–12 Uhr | 750 | 478,5 | 1.475 | 1.608 | 7,8 | 7,6 |
| 12–13 Uhr | 811 | 657,5 | 1.440 | 1.657 | 7,4 | 7,5 |
| 13–14 Uhr | 917 | 788,5 | 1.365 | 1.704 | 7,6 | 6,8 |
| 14–15 Uhr | 626 | 769,0 | 1.266 | 1.884 | 8,0 | 7,5 |
| 15–16 Uhr | 851 | 721,5 | 1.452 | 1.647 | 8,1 | 6,8 |
| 16–17 Uhr | 100 | 744,5 | 918 | 1.591 | 10,6 | 7,7 |
| 17–18 Uhr | 0 | 868,0 | – | 1.963 | – | 7,1 |
| 18–19 Uhr | 0 | 807,0 | – | 1.664 | – | 7,7 |
| 19–20 Uhr | 0 | 728,0 | – | 1.579 | – | 6,6 |
| 20–21 Uhr | 0 | 589,0 | – | 1.557 | – | 7,8 |
| 21–22 Uhr | 0 | 495,0 | – | 1.456 | – | 6,4 |
| 22–23 Uhr | 0 | 418,5 | – | 1.640 | – | 7,7 |
| 23–24 Uhr | 0 | 345,0 | – | 1.696 | – | 7,8 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ab18d5184f701334c2a39e4e2a8c44dde3650e74/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 787 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 738 | 1,2 |
| 3 | Altstadt/Süd ↔ Neustadt/Süd | 678 | 1,1 |
| 4 | Altstadt/Nord ↔ Neustadt/Nord | 666 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 632 | 1,5 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 517 | 1,1 |
| 7 | Ehrenfeld ↔ Lindenthal | 476 | 2,2 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 475 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 461 | 1,7 |
| 10 | Ehrenfeld ↔ Neustadt/Nord | 454 | 1,8 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `222325` | Müngersdorf | 2,4 Tage |
| 2 | `222326` | Heinrich-Rohlmann-Str. | 2,4 Tage |
| 3 | `222330` | Bergisch Gladbach S/Busbahnhof KVB | 2,4 Tage |
| 4 | `222460` | Zollstock | 2,4 Tage |
| 5 | `222371` | Franz Kremer Stadion (R) | 2,4 Tage |
| 6 | `222341` | Bickendorf | 2,4 Tage |
| 7 | `222496` | außerhalb Kölns | 2,4 Tage |
| 8 | `222477` | Poll | 2,4 Tage |
| 9 | `222482` | Mülheim | 2,4 Tage |
| 10 | `222487` | Klinik Merheim | 2,4 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ab18d5184f701334c2a39e4e2a8c44dde3650e74/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Mo 14.12. | 7.836 | 11.783,8 | 53 | 2.427 | 197 |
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
