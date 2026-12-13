# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-13.%20Dezember%202026%2C%2019%3A15%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 13. Dezember 2026, 19:15 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.367-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.367"> <img src="https://img.shields.io/badge/Fahrten%20heute-7.620-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 7.620"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/0cf3a65840b834f04ad110f8f16d13eee4567077/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.367 |
| … davon an einer Station | 676 |
| … davon frei im Stadtgebiet abgestellt | 1.691 |
| … davon außerhalb der Kölner Stadtgrenze | 79 |
| Fahrten heute | 7.620 |
| Bewegte Räder heute | 1.668 |
| Gefahrene Strecke heute (Luftlinie) | 13.004,9 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.707 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,0 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,6 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 18.663 |
| Abrufe des Live-Feeds | 431 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/0cf3a65840b834f04ad110f8f16d13eee4567077/docs/images/top-raeder.svg" width="800"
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
| 1 | `224132` | 15 | 28,2 | 4,7 |
| 2 | `220214` | 15 | 27,9 | 3,5 |
| 3 | `221553` | 12 | 25,3 | 4,9 |
| 4 | `224604` | 14 | 25,2 | 3,8 |
| 5 | `220084` | 15 | 25,2 | 3,5 |
| 6 | `224158` | 14 | 24,8 | 3,9 |
| 7 | `225082` | 15 | 23,9 | 4,0 |
| 8 | `222676` | 7 | 23,8 | 8,6 |
| 9 | `224121` | 10 | 23,6 | 6,7 |
| 10 | `221829` | 11 | 23,4 | 5,3 |

</td>
<td valign="top">

<b>Diese Woche (KW 50)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222641` | 18 | 51,1 | 6,5 |
| 2 | `223419` | 29 | 47,0 | 4,1 |
| 3 | `222720` | 25 | 46,9 | 4,5 |
| 4 | `223001` | 27 | 46,6 | 5,1 |
| 5 | `222017` | 24 | 46,5 | 6,5 |
| 6 | `220124` | 24 | 45,7 | 5,0 |
| 7 | `224325` | 22 | 44,7 | 5,8 |
| 8 | `220110` | 16 | 44,6 | 6,0 |
| 9 | `220065` | 22 | 43,2 | 3,7 |
| 10 | `220863` | 20 | 43,1 | 6,9 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222641` | 18 | 51,1 | 6,5 |
| 2 | `223419` | 29 | 47,0 | 4,1 |
| 3 | `222720` | 25 | 46,9 | 4,5 |
| 4 | `223001` | 27 | 46,6 | 5,1 |
| 5 | `222017` | 24 | 46,5 | 6,5 |
| 6 | `220124` | 24 | 45,7 | 5,0 |
| 7 | `224325` | 22 | 44,7 | 5,8 |
| 8 | `220110` | 16 | 44,6 | 6,0 |
| 9 | `220065` | 22 | 43,2 | 3,7 |
| 10 | `220863` | 20 | 43,1 | 6,9 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222641` | 18 | 51,1 | 6,5 |
| 2 | `223419` | 29 | 47,0 | 4,1 |
| 3 | `222720` | 25 | 46,9 | 4,5 |
| 4 | `223001` | 27 | 46,6 | 5,1 |
| 5 | `222017` | 24 | 46,5 | 6,5 |
| 6 | `220124` | 24 | 45,7 | 5,0 |
| 7 | `224325` | 22 | 44,7 | 5,8 |
| 8 | `220110` | 16 | 44,6 | 6,0 |
| 9 | `220065` | 22 | 43,2 | 3,7 |
| 10 | `220863` | 20 | 43,1 | 6,9 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/0cf3a65840b834f04ad110f8f16d13eee4567077/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/0cf3a65840b834f04ad110f8f16d13eee4567077/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/0cf3a65840b834f04ad110f8f16d13eee4567077/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 172 | 69,7 |
| 2 | Mülheim | Mülheim | 159 | 22,2 |
| 3 | Altstadt/Süd | Innenstadt | 97 | 41,9 |
| 4 | Deutz | Innenstadt | 96 | 18,1 |
| 5 | Sülz | Lindenthal | 94 | 18,2 |
| 6 | Niehl | Nippes | 77 | 6,4 |
| 7 | Zollstock | Rodenkirchen | 76 | 15,1 |
| 8 | Bickendorf | Ehrenfeld | 76 | 32,9 |
| 9 | Neustadt/Süd | Innenstadt | 74 | 25,8 |
| 10 | Nippes | Nippes | 73 | 24,3 |
| 11 | Neustadt/Nord | Innenstadt | 71 | 20,5 |
| 12 | Ehrenfeld | Ehrenfeld | 70 | 18,5 |
| 13 | Ossendorf | Ehrenfeld | 62 | 9,1 |
| 14 | Kalk | Kalk | 62 | 21,3 |
| 15 | Humboldt/Gremberg | Kalk | 60 | 21,1 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 510 | 22,3 % | 31,1 |
| Lindenthal | 311 | 13,6 % | 7,5 |
| Mülheim | 304 | 13,3 % | 5,8 |
| Nippes | 293 | 12,8 % | 9,3 |
| Ehrenfeld | 283 | 12,4 % | 11,8 |
| Rodenkirchen | 231 | 10,1 % | 4,2 |
| Kalk | 205 | 9,0 % | 5,4 |
| Porz | 101 | 4,4 % | 1,3 |
| Chorweiler | 50 | 2,2 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/0cf3a65840b834f04ad110f8f16d13eee4567077/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **16–17 Uhr** (738 Fahrten). Ø Strecke heute: **1.707 m** Luftlinie, Ø Geschwindigkeit: **8,0 km/h**.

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
| 13–14 Uhr | 677 | 897,0 | 1.726 | 1.685 | 7,4 | 7,6 |
| 14–15 Uhr | 599 | 938,0 | 1.693 | 2.006 | 8,0 | 7,4 |
| 15–16 Uhr | 659 | 781,0 | 1.736 | 1.573 | 8,2 | 7,4 |
| 16–17 Uhr | 738 | 750,0 | 1.599 | 1.585 | 8,2 | 7,5 |
| 17–18 Uhr | 697 | 1.037,0 | 1.717 | 2.130 | 8,5 | 6,6 |
| 18–19 Uhr | 617 | 975,0 | 1.505 | 1.735 | 8,8 | 8,1 |
| 19–20 Uhr | 60 | 861,0 | 1.061 | 1.542 | 10,5 | 6,3 |
| 20–21 Uhr | 0 | 700,0 | – | 1.513 | – | 8,1 |
| 21–22 Uhr | 0 | 576,0 | – | 1.431 | – | 5,8 |
| 22–23 Uhr | 0 | 554,0 | – | 1.636 | – | 8,6 |
| 23–24 Uhr | 0 | 519,0 | – | 1.725 | – | 7,8 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/0cf3a65840b834f04ad110f8f16d13eee4567077/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Neustadt/Süd ↔ Sülz | 452 | 1,6 |
| 2 | Altstadt/Nord ↔ Neustadt/Nord | 436 | 1,2 |
| 3 | Altstadt/Süd ↔ Neustadt/Süd | 432 | 1,1 |
| 4 | Lindenthal ↔ Neustadt/Süd | 418 | 1,7 |
| 5 | Ehrenfeld ↔ Neuehrenfeld | 410 | 1,1 |
| 6 | Lindenthal ↔ Sülz | 382 | 1,2 |
| 7 | Neustadt/Nord ↔ Neustadt/Süd | 353 | 1,7 |
| 8 | Ehrenfeld ↔ Neustadt/Nord | 330 | 1,8 |
| 9 | Ehrenfeld ↔ Lindenthal | 290 | 2,2 |
| 10 | Neustadt/Süd ↔ Zollstock | 270 | 1,6 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `29852` | Bickendorf | 36 Std. |
| 2 | `224462` | Zündorf Ranzeler Str. | 36 Std. |
| 3 | `224464` | Humboldt/Gremberg | 36 Std. |
| 4 | `220025` | Kalk | 36 Std. |
| 5 | `220028` | Aldi Flittard | 36 Std. |
| 6 | `225085` | Bergisch Gladbach S/Busbahnhof KVB | 36 Std. |
| 7 | `225092` | Teufelsbergstraße/Kallbergstraße | 36 Std. |
| 8 | `225100` | Longerich (R) | 36 Std. |
| 9 | `225058` | Mülheim | 36 Std. |
| 10 | `221245` | Teufelsbergstraße/Kallbergstraße | 36 Std. |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/0cf3a65840b834f04ad110f8f16d13eee4567077/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| So 13.12. | 7.620 | 13.004,9 | 31 | 2.427 | 232 |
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
