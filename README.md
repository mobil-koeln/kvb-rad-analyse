# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-13.%20Dezember%202026%2C%2020%3A20%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 13. Dezember 2026, 20:20 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.405-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.405"> <img src="https://img.shields.io/badge/Fahrten%20heute-8.256-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 8.256"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ec1278537b384f02d58d478eb2ce85cefb414b40/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.405 |
| … davon an einer Station | 658 |
| … davon frei im Stadtgebiet abgestellt | 1.747 |
| … davon außerhalb der Kölner Stadtgrenze | 79 |
| Fahrten heute | 8.256 |
| Bewegte Räder heute | 1.690 |
| Gefahrene Strecke heute (Luftlinie) | 14.057,9 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.703 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,0 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,6 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 19.299 |
| Abrufe des Live-Feeds | 444 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ec1278537b384f02d58d478eb2ce85cefb414b40/docs/images/top-raeder.svg" width="800"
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
| 1 | `224302` | 14 | 28,3 | 4,8 |
| 2 | `224132` | 15 | 28,2 | 4,7 |
| 3 | `220214` | 15 | 27,9 | 3,5 |
| 4 | `224983` | 14 | 26,3 | 3,1 |
| 5 | `222676` | 8 | 26,2 | 8,6 |
| 6 | `224325` | 13 | 25,9 | 3,9 |
| 7 | `221553` | 12 | 25,3 | 4,9 |
| 8 | `224604` | 14 | 25,2 | 3,8 |
| 9 | `220084` | 15 | 25,2 | 3,5 |
| 10 | `224158` | 14 | 24,8 | 3,9 |

</td>
<td valign="top">

<b>Diese Woche (KW 50)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222641` | 18 | 51,1 | 6,5 |
| 2 | `224325` | 23 | 48,7 | 5,8 |
| 3 | `222017` | 25 | 47,7 | 6,5 |
| 4 | `222720` | 26 | 47,2 | 4,5 |
| 5 | `223419` | 29 | 47,0 | 4,1 |
| 6 | `223001` | 27 | 46,6 | 5,1 |
| 7 | `220124` | 24 | 45,7 | 5,0 |
| 8 | `222459` | 21 | 45,0 | 5,6 |
| 9 | `220110` | 16 | 44,6 | 6,0 |
| 10 | `220198` | 17 | 43,4 | 7,5 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222641` | 18 | 51,1 | 6,5 |
| 2 | `224325` | 23 | 48,7 | 5,8 |
| 3 | `222017` | 25 | 47,7 | 6,5 |
| 4 | `222720` | 26 | 47,2 | 4,5 |
| 5 | `223419` | 29 | 47,0 | 4,1 |
| 6 | `223001` | 27 | 46,6 | 5,1 |
| 7 | `220124` | 24 | 45,7 | 5,0 |
| 8 | `222459` | 21 | 45,0 | 5,6 |
| 9 | `220110` | 16 | 44,6 | 6,0 |
| 10 | `220198` | 17 | 43,4 | 7,5 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222641` | 18 | 51,1 | 6,5 |
| 2 | `224325` | 23 | 48,7 | 5,8 |
| 3 | `222017` | 25 | 47,7 | 6,5 |
| 4 | `222720` | 26 | 47,2 | 4,5 |
| 5 | `223419` | 29 | 47,0 | 4,1 |
| 6 | `223001` | 27 | 46,6 | 5,1 |
| 7 | `220124` | 24 | 45,7 | 5,0 |
| 8 | `222459` | 21 | 45,0 | 5,6 |
| 9 | `220110` | 16 | 44,6 | 6,0 |
| 10 | `220198` | 17 | 43,4 | 7,5 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ec1278537b384f02d58d478eb2ce85cefb414b40/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ec1278537b384f02d58d478eb2ce85cefb414b40/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ec1278537b384f02d58d478eb2ce85cefb414b40/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 11 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Mülheim | Mülheim | 161 | 22,5 |
| 2 | Altstadt/Nord | Innenstadt | 153 | 62,0 |
| 3 | Altstadt/Süd | Innenstadt | 99 | 42,8 |
| 4 | Deutz | Innenstadt | 95 | 17,9 |
| 5 | Sülz | Lindenthal | 95 | 18,4 |
| 6 | Nippes | Nippes | 89 | 29,7 |
| 7 | Bickendorf | Ehrenfeld | 83 | 36,0 |
| 8 | Niehl | Nippes | 80 | 6,7 |
| 9 | Neustadt/Süd | Innenstadt | 78 | 27,2 |
| 10 | Ehrenfeld | Ehrenfeld | 76 | 20,1 |
| 11 | Zollstock | Rodenkirchen | 75 | 14,9 |
| 12 | Kalk | Kalk | 68 | 23,4 |
| 13 | Lindenthal | Lindenthal | 65 | 8,5 |
| 14 | Neustadt/Nord | Innenstadt | 65 | 18,8 |
| 15 | Ossendorf | Ehrenfeld | 63 | 9,3 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 490 | 21,1 % | 29,9 |
| Nippes | 320 | 13,8 % | 10,1 |
| Lindenthal | 313 | 13,5 % | 7,5 |
| Mülheim | 305 | 13,1 % | 5,8 |
| Ehrenfeld | 297 | 12,8 % | 12,3 |
| Rodenkirchen | 237 | 10,2 % | 4,4 |
| Kalk | 216 | 9,3 % | 5,7 |
| Porz | 98 | 4,2 % | 1,2 |
| Chorweiler | 50 | 2,1 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ec1278537b384f02d58d478eb2ce85cefb414b40/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **16–17 Uhr** (738 Fahrten). Ø Strecke heute: **1.703 m** Luftlinie, Ø Geschwindigkeit: **8,0 km/h**.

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
| 06–07 Uhr | 54 | – | 1.484 | – | 9,6 | – |
| 07–08 Uhr | 61 | 80,0 | 1.521 | 1.696 | 7,3 | 10,4 |
| 08–09 Uhr | 131 | 297,0 | 1.621 | 1.488 | 7,6 | 7,3 |
| 09–10 Uhr | 288 | 456,0 | 1.645 | 1.535 | 8,4 | 8,6 |
| 10–11 Uhr | 411 | 470,0 | 1.618 | 1.431 | 8,4 | 7,4 |
| 11–12 Uhr | 494 | 461,0 | 1.681 | 1.518 | 8,6 | 7,9 |
| 12–13 Uhr | 624 | 691,0 | 1.735 | 1.587 | 8,1 | 7,1 |
| 13–14 Uhr | 678 | 897,0 | 1.727 | 1.685 | 7,1 | 7,6 |
| 14–15 Uhr | 599 | 938,0 | 1.693 | 2.006 | 8,0 | 7,4 |
| 15–16 Uhr | 660 | 781,0 | 1.735 | 1.573 | 7,9 | 7,4 |
| 16–17 Uhr | 738 | 750,0 | 1.599 | 1.585 | 8,2 | 7,5 |
| 17–18 Uhr | 698 | 1.037,0 | 1.718 | 2.130 | 8,4 | 6,6 |
| 18–19 Uhr | 634 | 975,0 | 1.551 | 1.735 | 8,6 | 8,1 |
| 19–20 Uhr | 588 | 861,0 | 1.606 | 1.542 | 8,7 | 6,3 |
| 20–21 Uhr | 88 | 700,0 | 1.274 | 1.513 | 9,5 | 8,1 |
| 21–22 Uhr | 0 | 576,0 | – | 1.431 | – | 5,8 |
| 22–23 Uhr | 0 | 554,0 | – | 1.636 | – | 8,6 |
| 23–24 Uhr | 0 | 519,0 | – | 1.725 | – | 7,8 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ec1278537b384f02d58d478eb2ce85cefb414b40/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Neustadt/Süd ↔ Sülz | 462 | 1,6 |
| 2 | Altstadt/Nord ↔ Neustadt/Nord | 453 | 1,2 |
| 3 | Altstadt/Süd ↔ Neustadt/Süd | 451 | 1,1 |
| 4 | Lindenthal ↔ Neustadt/Süd | 430 | 1,7 |
| 5 | Ehrenfeld ↔ Neuehrenfeld | 421 | 1,1 |
| 6 | Lindenthal ↔ Sülz | 398 | 1,2 |
| 7 | Neustadt/Nord ↔ Neustadt/Süd | 359 | 1,7 |
| 8 | Ehrenfeld ↔ Neustadt/Nord | 343 | 1,8 |
| 9 | Ehrenfeld ↔ Lindenthal | 298 | 2,2 |
| 10 | Altstadt/Nord ↔ Altstadt/Süd | 280 | 1,2 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `220081` | Fühlinger See/Stallagsbergweg | 37 Std. |
| 2 | `220006` | Zündorf Ranzeler Str. | 37 Std. |
| 3 | `225106` | Urbach | 37 Std. |
| 4 | `29852` | Bickendorf | 37 Std. |
| 5 | `220000` | außerhalb Kölns | 37 Std. |
| 6 | `225047` | Humboldt/Gremberg | 37 Std. |
| 7 | `225035` | (H) Humboldtstr | 37 Std. |
| 8 | `221277` | Goffineweg   | 37 Std. |
| 9 | `223951` | Müngersdorf | 37 Std. |
| 10 | `223953` | Teufelsbergstraße/Kallbergstraße | 37 Std. |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ec1278537b384f02d58d478eb2ce85cefb414b40/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| So 13.12. | 8.256 | 14.057,9 | 34 | 2.425 | 245 |
| Sa 12.12. | 11.043 | 18.467,6 | 54 | 2.391 | 199 |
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
