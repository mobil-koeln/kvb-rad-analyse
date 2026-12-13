# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-13.%20Dezember%202026%2C%2021%3A10%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 13. Dezember 2026, 21:10 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.403-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.403"> <img src="https://img.shields.io/badge/Fahrten%20heute-8.652-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 8.652"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a66dfa5fd9c1cf1881a24c478df391d7ea17f70a/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.403 |
| … davon an einer Station | 636 |
| … davon frei im Stadtgebiet abgestellt | 1.767 |
| … davon außerhalb der Kölner Stadtgrenze | 79 |
| Fahrten heute | 8.652 |
| Bewegte Räder heute | 1.708 |
| Gefahrene Strecke heute (Luftlinie) | 14.712,3 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.700 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,9 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,6 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 19.696 |
| Abrufe des Live-Feeds | 454 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a66dfa5fd9c1cf1881a24c478df391d7ea17f70a/docs/images/top-raeder.svg" width="800"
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
| 1 | `222676` | 9 | 30,3 | 8,6 |
| 2 | `224302` | 15 | 29,3 | 4,8 |
| 3 | `220214` | 16 | 28,9 | 3,5 |
| 4 | `224132` | 15 | 28,2 | 4,7 |
| 5 | `221553` | 13 | 28,0 | 4,9 |
| 6 | `225082` | 17 | 27,6 | 4,0 |
| 7 | `222017` | 13 | 26,4 | 4,0 |
| 8 | `224983` | 14 | 26,3 | 3,1 |
| 9 | `224325` | 13 | 25,9 | 3,9 |
| 10 | `224604` | 14 | 25,2 | 3,8 |

</td>
<td valign="top">

<b>Diese Woche (KW 50)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222641` | 19 | 52,0 | 6,5 |
| 2 | `222017` | 26 | 50,6 | 6,5 |
| 3 | `224325` | 23 | 48,7 | 5,8 |
| 4 | `223001` | 29 | 47,8 | 5,1 |
| 5 | `222720` | 26 | 47,2 | 4,5 |
| 6 | `223419` | 29 | 47,0 | 4,1 |
| 7 | `222459` | 22 | 45,7 | 5,6 |
| 8 | `220124` | 24 | 45,7 | 5,0 |
| 9 | `224583` | 23 | 45,1 | 6,0 |
| 10 | `220065` | 23 | 44,9 | 3,7 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222641` | 19 | 52,0 | 6,5 |
| 2 | `222017` | 26 | 50,6 | 6,5 |
| 3 | `224325` | 23 | 48,7 | 5,8 |
| 4 | `223001` | 29 | 47,8 | 5,1 |
| 5 | `222720` | 26 | 47,2 | 4,5 |
| 6 | `223419` | 29 | 47,0 | 4,1 |
| 7 | `222459` | 22 | 45,7 | 5,6 |
| 8 | `220124` | 24 | 45,7 | 5,0 |
| 9 | `224583` | 23 | 45,1 | 6,0 |
| 10 | `220065` | 23 | 44,9 | 3,7 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222641` | 19 | 52,0 | 6,5 |
| 2 | `222017` | 26 | 50,6 | 6,5 |
| 3 | `224325` | 23 | 48,7 | 5,8 |
| 4 | `223001` | 29 | 47,8 | 5,1 |
| 5 | `222720` | 26 | 47,2 | 4,5 |
| 6 | `223419` | 29 | 47,0 | 4,1 |
| 7 | `222459` | 22 | 45,7 | 5,6 |
| 8 | `220124` | 24 | 45,7 | 5,0 |
| 9 | `224583` | 23 | 45,1 | 6,0 |
| 10 | `220065` | 23 | 44,9 | 3,7 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a66dfa5fd9c1cf1881a24c478df391d7ea17f70a/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a66dfa5fd9c1cf1881a24c478df391d7ea17f70a/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a66dfa5fd9c1cf1881a24c478df391d7ea17f70a/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Mülheim | Mülheim | 156 | 21,8 |
| 2 | Altstadt/Nord | Innenstadt | 138 | 55,9 |
| 3 | Sülz | Lindenthal | 104 | 20,2 |
| 4 | Altstadt/Süd | Innenstadt | 93 | 40,2 |
| 5 | Nippes | Nippes | 93 | 31,0 |
| 6 | Deutz | Innenstadt | 91 | 17,2 |
| 7 | Zollstock | Rodenkirchen | 84 | 16,7 |
| 8 | Bickendorf | Ehrenfeld | 84 | 36,4 |
| 9 | Niehl | Nippes | 80 | 6,7 |
| 10 | Ehrenfeld | Ehrenfeld | 74 | 19,6 |
| 11 | Neustadt/Süd | Innenstadt | 74 | 25,8 |
| 12 | Lindenthal | Lindenthal | 66 | 8,6 |
| 13 | Kalk | Kalk | 66 | 22,7 |
| 14 | Neustadt/Nord | Innenstadt | 65 | 18,8 |
| 15 | Humboldt/Gremberg | Kalk | 65 | 22,8 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 461 | 19,8 % | 28,1 |
| Nippes | 322 | 13,9 % | 10,2 |
| Lindenthal | 319 | 13,7 % | 7,7 |
| Ehrenfeld | 301 | 13,0 % | 12,5 |
| Mülheim | 299 | 12,9 % | 5,7 |
| Rodenkirchen | 250 | 10,8 % | 4,6 |
| Kalk | 219 | 9,4 % | 5,8 |
| Porz | 102 | 4,4 % | 1,3 |
| Chorweiler | 51 | 2,2 % | 0,8 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a66dfa5fd9c1cf1881a24c478df391d7ea17f70a/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **16–17 Uhr** (738 Fahrten). Ø Strecke heute: **1.700 m** Luftlinie, Ø Geschwindigkeit: **7,9 km/h**.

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
| 11–12 Uhr | 496 | 461,0 | 1.692 | 1.518 | 7,3 | 7,9 |
| 12–13 Uhr | 624 | 691,0 | 1.735 | 1.587 | 8,1 | 7,1 |
| 13–14 Uhr | 678 | 897,0 | 1.727 | 1.685 | 7,1 | 7,6 |
| 14–15 Uhr | 599 | 938,0 | 1.693 | 2.006 | 8,0 | 7,4 |
| 15–16 Uhr | 660 | 781,0 | 1.735 | 1.573 | 7,9 | 7,4 |
| 16–17 Uhr | 738 | 750,0 | 1.599 | 1.585 | 8,2 | 7,5 |
| 17–18 Uhr | 698 | 1.037,0 | 1.718 | 2.130 | 8,4 | 6,6 |
| 18–19 Uhr | 635 | 975,0 | 1.551 | 1.735 | 8,5 | 8,1 |
| 19–20 Uhr | 593 | 861,0 | 1.632 | 1.542 | 8,6 | 6,3 |
| 20–21 Uhr | 458 | 700,0 | 1.572 | 1.513 | 9,0 | 8,1 |
| 21–22 Uhr | 18 | 576,0 | 674 | 1.431 | 9,5 | 5,8 |
| 22–23 Uhr | 0 | 555,0 | – | 1.634 | – | 7,1 |
| 23–24 Uhr | 0 | 519,0 | – | 1.725 | – | 7,8 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a66dfa5fd9c1cf1881a24c478df391d7ea17f70a/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Neustadt/Süd ↔ Sülz | 468 | 1,6 |
| 2 | Altstadt/Nord ↔ Neustadt/Nord | 460 | 1,2 |
| 3 | Altstadt/Süd ↔ Neustadt/Süd | 457 | 1,1 |
| 4 | Lindenthal ↔ Neustadt/Süd | 442 | 1,7 |
| 5 | Ehrenfeld ↔ Neuehrenfeld | 427 | 1,1 |
| 6 | Lindenthal ↔ Sülz | 410 | 1,3 |
| 7 | Neustadt/Nord ↔ Neustadt/Süd | 365 | 1,7 |
| 8 | Ehrenfeld ↔ Neustadt/Nord | 355 | 1,8 |
| 9 | Ehrenfeld ↔ Lindenthal | 306 | 2,2 |
| 10 | Neustadt/Süd ↔ Zollstock | 286 | 1,6 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `220059` | Birkenweg (H) | 38 Std. |
| 2 | `220052` | Longericher Str/Hansenstraße | 38 Std. |
| 3 | `225106` | Urbach | 38 Std. |
| 4 | `220048` | (H) Widdersdorf | 38 Std. |
| 5 | `225058` | Mülheim | 38 Std. |
| 6 | `220006` | Zündorf Ranzeler Str. | 38 Std. |
| 7 | `220047` | Longericher Str/Hansenstraße | 38 Std. |
| 8 | `225041` | Feuerbachstraße/Böcklinstr | 38 Std. |
| 9 | `220024` | Klinik Merheim | 38 Std. |
| 10 | `220025` | Kalk | 38 Std. |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a66dfa5fd9c1cf1881a24c478df391d7ea17f70a/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| So 13.12. | 8.652 | 14.712,3 | 34 | 2.424 | 255 |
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
