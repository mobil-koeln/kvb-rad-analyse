# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-12.%20Dezember%202026%2C%2019%3A28%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 12. Dezember 2026, 19:28 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.343-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.343"> <img src="https://img.shields.io/badge/Fahrten%20heute-8.023-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 8.023"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/230f52bb0523759dc395d3e628adfcad5be50b2d/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.343 |
| … davon an einer Station | 726 |
| … davon frei im Stadtgebiet abgestellt | 1.617 |
| … davon außerhalb der Kölner Stadtgrenze | 82 |
| Fahrten heute | 8.023 |
| Bewegte Räder heute | 1.740 |
| Gefahrene Strecke heute (Luftlinie) | 13.621,4 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.698 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,0 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 8,0 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 8.023 |
| Abrufe des Live-Feeds | 144 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/230f52bb0523759dc395d3e628adfcad5be50b2d/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Sa, 12. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220630` | 10 | 28,8 | 4,9 |
| 2 | `220315` | 12 | 26,0 | 4,7 |
| 3 | `221674` | 12 | 24,4 | 5,5 |
| 4 | `224157` | 10 | 24,4 | 6,8 |
| 5 | `224904` | 12 | 24,3 | 4,5 |
| 6 | `222288` | 11 | 24,2 | 6,4 |
| 7 | `223604` | 10 | 23,8 | 5,5 |
| 8 | `222720` | 13 | 23,1 | 4,5 |
| 9 | `224249` | 12 | 22,4 | 3,9 |
| 10 | `223139` | 15 | 22,3 | 4,4 |

</td>
<td valign="top">

<b>Diese Woche (KW 50)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220630` | 10 | 28,8 | 4,9 |
| 2 | `220315` | 12 | 26,0 | 4,7 |
| 3 | `221674` | 12 | 24,4 | 5,5 |
| 4 | `224157` | 10 | 24,4 | 6,8 |
| 5 | `224904` | 12 | 24,3 | 4,5 |
| 6 | `222288` | 11 | 24,2 | 6,4 |
| 7 | `223604` | 10 | 23,8 | 5,5 |
| 8 | `222720` | 13 | 23,1 | 4,5 |
| 9 | `224249` | 12 | 22,4 | 3,9 |
| 10 | `223139` | 15 | 22,3 | 4,4 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220630` | 10 | 28,8 | 4,9 |
| 2 | `220315` | 12 | 26,0 | 4,7 |
| 3 | `221674` | 12 | 24,4 | 5,5 |
| 4 | `224157` | 10 | 24,4 | 6,8 |
| 5 | `224904` | 12 | 24,3 | 4,5 |
| 6 | `222288` | 11 | 24,2 | 6,4 |
| 7 | `223604` | 10 | 23,8 | 5,5 |
| 8 | `222720` | 13 | 23,1 | 4,5 |
| 9 | `224249` | 12 | 22,4 | 3,9 |
| 10 | `223139` | 15 | 22,3 | 4,4 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220630` | 10 | 28,8 | 4,9 |
| 2 | `220315` | 12 | 26,0 | 4,7 |
| 3 | `221674` | 12 | 24,4 | 5,5 |
| 4 | `224157` | 10 | 24,4 | 6,8 |
| 5 | `224904` | 12 | 24,3 | 4,5 |
| 6 | `222288` | 11 | 24,2 | 6,4 |
| 7 | `223604` | 10 | 23,8 | 5,5 |
| 8 | `222720` | 13 | 23,1 | 4,5 |
| 9 | `224249` | 12 | 22,4 | 3,9 |
| 10 | `223139` | 15 | 22,3 | 4,4 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/230f52bb0523759dc395d3e628adfcad5be50b2d/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/230f52bb0523759dc395d3e628adfcad5be50b2d/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/230f52bb0523759dc395d3e628adfcad5be50b2d/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 13 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 256 | 103,7 |
| 2 | Mülheim | Mülheim | 149 | 20,8 |
| 3 | Neustadt/Süd | Innenstadt | 116 | 40,5 |
| 4 | Altstadt/Süd | Innenstadt | 112 | 48,4 |
| 5 | Ehrenfeld | Ehrenfeld | 99 | 26,2 |
| 6 | Deutz | Innenstadt | 98 | 18,5 |
| 7 | Neustadt/Nord | Innenstadt | 80 | 23,1 |
| 8 | Niehl | Nippes | 73 | 6,1 |
| 9 | Bickendorf | Ehrenfeld | 73 | 31,6 |
| 10 | Kalk | Kalk | 71 | 24,4 |
| 11 | Neuehrenfeld | Ehrenfeld | 69 | 27,2 |
| 12 | Sülz | Lindenthal | 68 | 13,2 |
| 13 | Zollstock | Rodenkirchen | 49 | 9,7 |
| 14 | Bilderstöckchen | Nippes | 49 | 13,1 |
| 15 | Nippes | Nippes | 47 | 15,7 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 662 | 29,3 % | 40,3 |
| Ehrenfeld | 304 | 13,4 % | 12,6 |
| Mülheim | 291 | 12,9 % | 5,5 |
| Nippes | 255 | 11,3 % | 8,1 |
| Lindenthal | 243 | 10,7 % | 5,8 |
| Kalk | 196 | 8,7 % | 5,2 |
| Rodenkirchen | 180 | 8,0 % | 3,3 |
| Porz | 84 | 3,7 % | 1,1 |
| Chorweiler | 47 | 2,1 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/230f52bb0523759dc395d3e628adfcad5be50b2d/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **17–18 Uhr** (1.030 Fahrten). Ø Strecke heute: **1.698 m** Luftlinie, Ø Geschwindigkeit: **8,0 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

Noch keine Vortage erfasst.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 0 | – | – | – | – | – |
| 01–02 Uhr | 0 | – | – | – | – | – |
| 02–03 Uhr | 0 | – | – | – | – | – |
| 03–04 Uhr | 0 | – | – | – | – | – |
| 04–05 Uhr | 0 | – | – | – | – | – |
| 05–06 Uhr | 0 | – | – | – | – | – |
| 06–07 Uhr | 0 | – | – | – | – | – |
| 07–08 Uhr | 80 | – | 1.696 | – | 10,4 | – |
| 08–09 Uhr | 297 | – | 1.488 | – | 7,3 | – |
| 09–10 Uhr | 456 | – | 1.535 | – | 8,6 | – |
| 10–11 Uhr | 470 | – | 1.431 | – | 7,4 | – |
| 11–12 Uhr | 461 | – | 1.518 | – | 7,9 | – |
| 12–13 Uhr | 689 | – | 1.587 | – | 7,8 | – |
| 13–14 Uhr | 896 | – | 1.685 | – | 7,9 | – |
| 14–15 Uhr | 936 | – | 2.004 | – | 8,2 | – |
| 15–16 Uhr | 781 | – | 1.573 | – | 7,4 | – |
| 16–17 Uhr | 749 | – | 1.583 | – | 7,7 | – |
| 17–18 Uhr | 1.030 | – | 2.127 | – | 8,3 | – |
| 18–19 Uhr | 964 | – | 1.725 | – | 8,4 | – |
| 19–20 Uhr | 214 | – | 1.049 | – | 8,6 | – |
| 20–21 Uhr | 0 | – | – | – | – | – |
| 21–22 Uhr | 0 | – | – | – | – | – |
| 22–23 Uhr | 0 | – | – | – | – | – |
| 23–24 Uhr | 0 | – | – | – | – | – |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/230f52bb0523759dc395d3e628adfcad5be50b2d/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Altstadt/Süd ↔ Neustadt/Süd | 181 | 1,1 |
| 2 | Ehrenfeld ↔ Neuehrenfeld | 179 | 1,1 |
| 3 | Lindenthal ↔ Neustadt/Süd | 176 | 1,6 |
| 4 | Altstadt/Nord ↔ Neustadt/Nord | 174 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 164 | 1,6 |
| 6 | Lindenthal ↔ Sülz | 139 | 1,2 |
| 7 | Altstadt/Nord ↔ Neustadt/Süd | 122 | 1,7 |
| 8 | Neustadt/Nord ↔ Neustadt/Süd | 119 | 1,7 |
| 9 | Altstadt/Nord ↔ Altstadt/Süd | 118 | 1,2 |
| 10 | Ehrenfeld ↔ Lindenthal | 114 | 2,1 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `220006` | Zündorf Ranzeler Str. | 12 Std. |
| 2 | `225106` | Urbach | 12 Std. |
| 3 | `29852` | Bickendorf | 12 Std. |
| 4 | `220000` | außerhalb Kölns | 12 Std. |
| 5 | `225044` | Altstadt/Süd | 12 Std. |
| 6 | `225046` | St Andreas (R) | 12 Std. |
| 7 | `225047` | Humboldt/Gremberg | 12 Std. |
| 8 | `225035` | (H) Humboldtstr | 12 Std. |
| 9 | `222222` | Bilderstöckchen | 12 Std. |
| 10 | `222225` | Müngersdorf Techno. Park (R) | 12 Std. |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/230f52bb0523759dc395d3e628adfcad5be50b2d/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Sa 12.12. | 8.023 | 13.621,4 | 32 | 2.391 | 144 |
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
