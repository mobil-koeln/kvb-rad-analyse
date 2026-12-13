# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-14.%20Dezember%202026%2C%2000%3A45%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 14. Dezember 2026, 00:45 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.509-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.509"> <img src="https://img.shields.io/badge/Fahrten%20heute-68-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 68"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/530670e1c69d9dac5f6ee0a02b9600b19453498c/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.509 |
| … davon an einer Station | 618 |
| … davon frei im Stadtgebiet abgestellt | 1.891 |
| … davon außerhalb der Kölner Stadtgrenze | 79 |
| Fahrten heute | 68 |
| Bewegte Räder heute | 65 |
| Gefahrene Strecke heute (Luftlinie) | 103,0 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.515 m |
| Typische Fahrzeit heute (Median, geschätzt) | 8 min |
| Ø Geschwindigkeit heute (Luftlinie) | 10,0 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,5 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 20.639 |
| Abrufe des Live-Feeds | 497 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/530670e1c69d9dac5f6ee0a02b9600b19453498c/docs/images/top-raeder.svg" width="800"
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
| 1 | `224529` | 1 | 4,6 | 4,6 |
| 2 | `224134` | 1 | 4,4 | 4,4 |
| 3 | `220198` | 1 | 4,4 | 4,4 |
| 4 | `224316` | 2 | 4,3 | 2,4 |
| 5 | `225077` | 1 | 3,9 | 3,9 |
| 6 | `223291` | 1 | 3,5 | 3,5 |
| 7 | `221515` | 1 | 3,5 | 3,5 |
| 8 | `224582` | 1 | 3,2 | 3,2 |
| 9 | `221705` | 1 | 3,0 | 3,0 |
| 10 | `222780` | 1 | 3,0 | 3,0 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224529` | 1 | 4,6 | 4,6 |
| 2 | `224134` | 1 | 4,4 | 4,4 |
| 3 | `220198` | 1 | 4,4 | 4,4 |
| 4 | `224316` | 2 | 4,3 | 2,4 |
| 5 | `225077` | 1 | 3,9 | 3,9 |
| 6 | `223291` | 1 | 3,5 | 3,5 |
| 7 | `221515` | 1 | 3,5 | 3,5 |
| 8 | `224582` | 1 | 3,2 | 3,2 |
| 9 | `221705` | 1 | 3,0 | 3,0 |
| 10 | `222780` | 1 | 3,0 | 3,0 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222641` | 22 | 56,8 | 6,5 |
| 2 | `224325` | 25 | 54,5 | 5,8 |
| 3 | `220198` | 20 | 52,5 | 7,5 |
| 4 | `222017` | 26 | 50,6 | 6,5 |
| 5 | `220124` | 26 | 50,6 | 5,0 |
| 6 | `223092` | 25 | 49,5 | 5,0 |
| 7 | `224583` | 25 | 48,9 | 6,0 |
| 8 | `223001` | 30 | 48,5 | 5,1 |
| 9 | `224302` | 25 | 47,8 | 4,8 |
| 10 | `222720` | 26 | 47,2 | 4,5 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222641` | 22 | 56,8 | 6,5 |
| 2 | `224325` | 25 | 54,5 | 5,8 |
| 3 | `220198` | 20 | 52,5 | 7,5 |
| 4 | `222017` | 26 | 50,6 | 6,5 |
| 5 | `220124` | 26 | 50,6 | 5,0 |
| 6 | `223092` | 25 | 49,5 | 5,0 |
| 7 | `224583` | 25 | 48,9 | 6,0 |
| 8 | `223001` | 30 | 48,5 | 5,1 |
| 9 | `224302` | 25 | 47,8 | 4,8 |
| 10 | `222720` | 26 | 47,2 | 4,5 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/530670e1c69d9dac5f6ee0a02b9600b19453498c/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/530670e1c69d9dac5f6ee0a02b9600b19453498c/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/530670e1c69d9dac5f6ee0a02b9600b19453498c/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Mülheim | Mülheim | 158 | 22,1 |
| 2 | Sülz | Lindenthal | 120 | 23,3 |
| 3 | Nippes | Nippes | 114 | 38,0 |
| 4 | Zollstock | Rodenkirchen | 113 | 22,4 |
| 5 | Lindenthal | Lindenthal | 111 | 14,5 |
| 6 | Deutz | Innenstadt | 91 | 17,2 |
| 7 | Bickendorf | Ehrenfeld | 89 | 38,6 |
| 8 | Altstadt/Süd | Innenstadt | 86 | 37,1 |
| 9 | Ehrenfeld | Ehrenfeld | 82 | 21,7 |
| 10 | Niehl | Nippes | 78 | 6,5 |
| 11 | Altstadt/Nord | Innenstadt | 78 | 31,6 |
| 12 | Humboldt/Gremberg | Kalk | 77 | 27,0 |
| 13 | Ossendorf | Ehrenfeld | 72 | 10,6 |
| 14 | Neustadt/Süd | Innenstadt | 64 | 22,4 |
| 15 | Kalk | Kalk | 64 | 22,0 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Lindenthal | 406 | 16,7 % | 9,8 |
| Innenstadt | 365 | 15,0 % | 22,2 |
| Nippes | 352 | 14,5 % | 11,2 |
| Ehrenfeld | 322 | 13,3 % | 13,4 |
| Mülheim | 301 | 12,4 % | 5,7 |
| Rodenkirchen | 287 | 11,8 % | 5,3 |
| Kalk | 241 | 9,9 % | 6,4 |
| Porz | 105 | 4,3 % | 1,3 |
| Chorweiler | 51 | 2,1 % | 0,8 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/530670e1c69d9dac5f6ee0a02b9600b19453498c/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **00–01 Uhr** (68 Fahrten). Ø Strecke heute: **1.515 m** Luftlinie, Ø Geschwindigkeit: **10,0 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 2 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 68 | 503,0 | 1.515 | 1.983 | 10,0 | 7,6 |
| 01–02 Uhr | 0 | 392,0 | – | 1.934 | – | 8,7 |
| 02–03 Uhr | 0 | 223,0 | – | 1.831 | – | 7,3 |
| 03–04 Uhr | 0 | 185,0 | – | 1.899 | – | 8,2 |
| 04–05 Uhr | 0 | 116,0 | – | 1.802 | – | 7,3 |
| 05–06 Uhr | 0 | 91,0 | – | 1.630 | – | 3,2 |
| 06–07 Uhr | 0 | 55,0 | – | 1.467 | – | 3,2 |
| 07–08 Uhr | 0 | 70,5 | – | 1.620 | – | 8,9 |
| 08–09 Uhr | 0 | 214,0 | – | 1.529 | – | 7,4 |
| 09–10 Uhr | 0 | 372,0 | – | 1.578 | – | 8,5 |
| 10–11 Uhr | 0 | 441,0 | – | 1.517 | – | 7,3 |
| 11–12 Uhr | 0 | 478,5 | – | 1.608 | – | 7,6 |
| 12–13 Uhr | 0 | 657,5 | – | 1.657 | – | 7,5 |
| 13–14 Uhr | 0 | 788,0 | – | 1.704 | – | 7,2 |
| 14–15 Uhr | 0 | 769,0 | – | 1.884 | – | 7,5 |
| 15–16 Uhr | 0 | 720,5 | – | 1.647 | – | 7,6 |
| 16–17 Uhr | 0 | 744,5 | – | 1.591 | – | 7,7 |
| 17–18 Uhr | 0 | 868,0 | – | 1.963 | – | 7,1 |
| 18–19 Uhr | 0 | 806,5 | – | 1.664 | – | 8,0 |
| 19–20 Uhr | 0 | 727,0 | – | 1.579 | – | 7,1 |
| 20–21 Uhr | 0 | 588,5 | – | 1.558 | – | 8,3 |
| 21–22 Uhr | 0 | 494,5 | – | 1.455 | – | 6,7 |
| 22–23 Uhr | 0 | 418,5 | – | 1.640 | – | 7,7 |
| 23–24 Uhr | 0 | 344,5 | – | 1.696 | – | 8,2 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/530670e1c69d9dac5f6ee0a02b9600b19453498c/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Neustadt/Süd ↔ Sülz | 500 | 1,6 |
| 2 | Altstadt/Süd ↔ Neustadt/Süd | 488 | 1,1 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 484 | 1,2 |
| 4 | Lindenthal ↔ Neustadt/Süd | 465 | 1,6 |
| 5 | Ehrenfeld ↔ Neuehrenfeld | 444 | 1,1 |
| 6 | Lindenthal ↔ Sülz | 429 | 1,3 |
| 7 | Neustadt/Nord ↔ Neustadt/Süd | 382 | 1,7 |
| 8 | Ehrenfeld ↔ Neustadt/Nord | 376 | 1,8 |
| 9 | Ehrenfeld ↔ Lindenthal | 320 | 2,2 |
| 10 | Altstadt/Nord ↔ Altstadt/Süd | 302 | 1,2 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `222805` | (H) Auguste-Kowalski-Str. | 41 Std. |
| 2 | `222819` | Bhf Stümpen - KVB | 41 Std. |
| 3 | `222821` | Niehl | 41 Std. |
| 4 | `222842` | (H) Auguste-Kowalski-Str. | 41 Std. |
| 5 | `222846` | Kalk | 41 Std. |
| 6 | `222706` | Breslauer Str./Benfleetstraße | 41 Std. |
| 7 | `222733` | Klinik Merheim | 41 Std. |
| 8 | `222736` | S Volkhovener Weg (R) | 41 Std. |
| 9 | `220047` | Longericher Str/Hansenstraße | 41 Std. |
| 10 | `220048` | (H) Widdersdorf | 41 Std. |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/530670e1c69d9dac5f6ee0a02b9600b19453498c/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Mo 14.12. | 68 | 103,0 | 0 | 2.505 | 10 |
| So 13.12. | 9.527 | 16.124,0 | 49 | 2.427 | 288 |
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
