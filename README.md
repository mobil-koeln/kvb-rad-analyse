# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-13.%20Dezember%202026%2C%2023%3A15%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 13. Dezember 2026, 23:15 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.482-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.482"> <img src="https://img.shields.io/badge/Fahrten%20heute-9.370-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 9.370"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8d10cdfacb3cb9a21b2e4b2169297059103e2376/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.482 |
| … davon an einer Station | 623 |
| … davon frei im Stadtgebiet abgestellt | 1.859 |
| … davon außerhalb der Kölner Stadtgrenze | 79 |
| Fahrten heute | 9.370 |
| Bewegte Räder heute | 1.749 |
| Gefahrene Strecke heute (Luftlinie) | 15.846,3 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.691 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,7 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,5 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 20.414 |
| Abrufe des Live-Feeds | 479 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8d10cdfacb3cb9a21b2e4b2169297059103e2376/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (So, 13. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 18 | 36,1 | 4,8 |
| 2 | `224325` | 15 | 31,8 | 4,7 |
| 3 | `220214` | 17 | 30,3 | 3,5 |
| 4 | `222676` | 9 | 30,3 | 8,6 |
| 5 | `223092` | 13 | 28,6 | 5,0 |
| 6 | `222717` | 15 | 28,5 | 4,4 |
| 7 | `224132` | 15 | 28,2 | 4,7 |
| 8 | `221553` | 14 | 28,1 | 4,9 |
| 9 | `220084` | 17 | 28,1 | 3,5 |
| 10 | `225082` | 17 | 27,6 | 4,0 |

</td>
<td valign="top">

<b>Diese Woche (KW 50)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222641` | 22 | 56,8 | 6,5 |
| 2 | `224325` | 25 | 54,5 | 5,8 |
| 3 | `222017` | 26 | 50,6 | 6,5 |
| 4 | `220124` | 26 | 50,6 | 5,0 |
| 5 | `223092` | 25 | 49,5 | 5,0 |
| 6 | `224583` | 25 | 48,9 | 6,0 |
| 7 | `223001` | 30 | 48,5 | 5,1 |
| 8 | `222720` | 26 | 47,2 | 4,5 |
| 9 | `220198` | 18 | 47,1 | 7,5 |
| 10 | `223419` | 29 | 47,0 | 4,1 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222641` | 22 | 56,8 | 6,5 |
| 2 | `224325` | 25 | 54,5 | 5,8 |
| 3 | `222017` | 26 | 50,6 | 6,5 |
| 4 | `220124` | 26 | 50,6 | 5,0 |
| 5 | `223092` | 25 | 49,5 | 5,0 |
| 6 | `224583` | 25 | 48,9 | 6,0 |
| 7 | `223001` | 30 | 48,5 | 5,1 |
| 8 | `222720` | 26 | 47,2 | 4,5 |
| 9 | `220198` | 18 | 47,1 | 7,5 |
| 10 | `223419` | 29 | 47,0 | 4,1 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222641` | 22 | 56,8 | 6,5 |
| 2 | `224325` | 25 | 54,5 | 5,8 |
| 3 | `222017` | 26 | 50,6 | 6,5 |
| 4 | `220124` | 26 | 50,6 | 5,0 |
| 5 | `223092` | 25 | 49,5 | 5,0 |
| 6 | `224583` | 25 | 48,9 | 6,0 |
| 7 | `223001` | 30 | 48,5 | 5,1 |
| 8 | `222720` | 26 | 47,2 | 4,5 |
| 9 | `220198` | 18 | 47,1 | 7,5 |
| 10 | `223419` | 29 | 47,0 | 4,1 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8d10cdfacb3cb9a21b2e4b2169297059103e2376/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8d10cdfacb3cb9a21b2e4b2169297059103e2376/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8d10cdfacb3cb9a21b2e4b2169297059103e2376/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Mülheim | Mülheim | 161 | 22,5 |
| 2 | Sülz | Lindenthal | 110 | 21,3 |
| 3 | Nippes | Nippes | 110 | 36,7 |
| 4 | Zollstock | Rodenkirchen | 108 | 21,4 |
| 5 | Lindenthal | Lindenthal | 97 | 12,7 |
| 6 | Altstadt/Nord | Innenstadt | 94 | 38,1 |
| 7 | Deutz | Innenstadt | 89 | 16,8 |
| 8 | Bickendorf | Ehrenfeld | 87 | 37,7 |
| 9 | Altstadt/Süd | Innenstadt | 85 | 36,7 |
| 10 | Ehrenfeld | Ehrenfeld | 81 | 21,4 |
| 11 | Niehl | Nippes | 79 | 6,6 |
| 12 | Neustadt/Süd | Innenstadt | 73 | 25,5 |
| 13 | Humboldt/Gremberg | Kalk | 72 | 25,3 |
| 14 | Ossendorf | Ehrenfeld | 70 | 10,3 |
| 15 | Kalk | Kalk | 65 | 22,3 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 394 | 16,4 % | 24,0 |
| Lindenthal | 372 | 15,5 % | 8,9 |
| Nippes | 345 | 14,4 % | 10,9 |
| Ehrenfeld | 321 | 13,4 % | 13,3 |
| Mülheim | 304 | 12,7 % | 5,8 |
| Rodenkirchen | 280 | 11,7 % | 5,1 |
| Kalk | 235 | 9,8 % | 6,2 |
| Porz | 101 | 4,2 % | 1,3 |
| Chorweiler | 51 | 2,1 % | 0,8 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8d10cdfacb3cb9a21b2e4b2169297059103e2376/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **16–17 Uhr** (739 Fahrten). Ø Strecke heute: **1.691 m** Luftlinie, Ø Geschwindigkeit: **7,7 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 1 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 503 | – | 1.983 | – | 7,6 | – |
| 01–02 Uhr | 392 | – | 1.934 | – | 8,7 | – |
| 02–03 Uhr | 223 | – | 1.831 | – | 7,3 | – |
| 03–04 Uhr | 185 | – | 1.899 | – | 8,2 | – |
| 04–05 Uhr | 116 | – | 1.802 | – | 7,3 | – |
| 05–06 Uhr | 91 | – | 1.630 | – | 3,2 | – |
| 06–07 Uhr | 55 | – | 1.467 | – | 3,2 | – |
| 07–08 Uhr | 61 | 80,0 | 1.521 | 1.696 | 7,3 | 10,4 |
| 08–09 Uhr | 131 | 297,0 | 1.621 | 1.488 | 7,6 | 7,3 |
| 09–10 Uhr | 288 | 456,0 | 1.645 | 1.535 | 8,4 | 8,6 |
| 10–11 Uhr | 412 | 470,0 | 1.616 | 1.431 | 7,3 | 7,4 |
| 11–12 Uhr | 496 | 461,0 | 1.692 | 1.518 | 7,3 | 7,9 |
| 12–13 Uhr | 624 | 691,0 | 1.735 | 1.587 | 8,1 | 7,1 |
| 13–14 Uhr | 679 | 897,0 | 1.729 | 1.685 | 6,7 | 7,6 |
| 14–15 Uhr | 600 | 938,0 | 1.694 | 2.006 | 7,5 | 7,4 |
| 15–16 Uhr | 660 | 781,0 | 1.735 | 1.573 | 7,9 | 7,4 |
| 16–17 Uhr | 739 | 750,0 | 1.597 | 1.585 | 7,9 | 7,5 |
| 17–18 Uhr | 699 | 1.037,0 | 1.716 | 2.130 | 8,1 | 6,6 |
| 18–19 Uhr | 638 | 975,0 | 1.554 | 1.735 | 7,8 | 8,1 |
| 19–20 Uhr | 593 | 861,0 | 1.632 | 1.542 | 8,6 | 6,3 |
| 20–21 Uhr | 476 | 700,0 | 1.623 | 1.513 | 8,8 | 8,1 |
| 21–22 Uhr | 412 | 576,0 | 1.490 | 1.431 | 8,8 | 5,8 |
| 22–23 Uhr | 274 | 555,0 | 1.609 | 1.634 | 9,5 | 7,1 |
| 23–24 Uhr | 23 | 519,0 | 1.074 | 1.725 | 10,8 | 7,8 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8d10cdfacb3cb9a21b2e4b2169297059103e2376/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Neustadt/Süd ↔ Sülz | 497 | 1,6 |
| 2 | Altstadt/Süd ↔ Neustadt/Süd | 482 | 1,1 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 482 | 1,2 |
| 4 | Lindenthal ↔ Neustadt/Süd | 463 | 1,6 |
| 5 | Ehrenfeld ↔ Neuehrenfeld | 440 | 1,1 |
| 6 | Lindenthal ↔ Sülz | 426 | 1,3 |
| 7 | Neustadt/Nord ↔ Neustadt/Süd | 377 | 1,7 |
| 8 | Ehrenfeld ↔ Neustadt/Nord | 368 | 1,8 |
| 9 | Ehrenfeld ↔ Lindenthal | 312 | 2,2 |
| 10 | Altstadt/Nord ↔ Altstadt/Süd | 299 | 1,2 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225085` | Bergisch Gladbach S/Busbahnhof KVB | 40 Std. |
| 2 | `220035` | Rösrather Str./Gröppersgasse | 40 Std. |
| 3 | `220033` | außerhalb Kölns | 40 Std. |
| 4 | `220028` | Aldi Flittard | 40 Std. |
| 5 | `220025` | Kalk | 40 Std. |
| 6 | `220024` | Klinik Merheim | 40 Std. |
| 7 | `225058` | Mülheim | 40 Std. |
| 8 | `225047` | Humboldt/Gremberg | 40 Std. |
| 9 | `225041` | Feuerbachstraße/Böcklinstr | 40 Std. |
| 10 | `225039` | Lindenthal | 40 Std. |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8d10cdfacb3cb9a21b2e4b2169297059103e2376/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| So 13.12. | 9.370 | 15.846,3 | 49 | 2.425 | 280 |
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
