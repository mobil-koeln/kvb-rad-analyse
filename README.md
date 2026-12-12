# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-12.%20Dezember%202026%2C%2011%3A17%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 12. Dezember 2026, 11:17 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.446-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.446"> <img src="https://img.shields.io/badge/Fahrten%20heute-1.319-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 1.319"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/797f1f4853a579d9854a64c0abe0af8f48e1b1b3/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.446 |
| … davon an einer Station | 730 |
| … davon frei im Stadtgebiet abgestellt | 1.716 |
| … davon außerhalb der Kölner Stadtgrenze | 81 |
| Fahrten heute | 1.319 |
| Bewegte Räder heute | 806 |
| Gefahrene Strecke heute (Luftlinie) | 1.940,6 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.471 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,6 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 8,6 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 1.319 |
| Abrufe des Live-Feeds | 46 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/797f1f4853a579d9854a64c0abe0af8f48e1b1b3/docs/images/top-raeder.svg" width="800"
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
| 1 | `221311` | 4 | 10,7 | 3,6 |
| 2 | `220080` | 7 | 10,1 | 3,9 |
| 3 | `222524` | 4 | 9,6 | 4,0 |
| 4 | `224503` | 5 | 9,1 | 3,9 |
| 5 | `220255` | 3 | 8,9 | 5,9 |
| 6 | `221923` | 3 | 8,7 | 3,5 |
| 7 | `223777` | 1 | 8,4 | 8,4 |
| 8 | `221985` | 4 | 8,3 | 4,4 |
| 9 | `220816` | 5 | 8,2 | 3,0 |
| 10 | `220128` | 6 | 8,1 | 3,1 |

</td>
<td valign="top">

<b>Diese Woche (KW 50)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221311` | 4 | 10,7 | 3,6 |
| 2 | `220080` | 7 | 10,1 | 3,9 |
| 3 | `222524` | 4 | 9,6 | 4,0 |
| 4 | `224503` | 5 | 9,1 | 3,9 |
| 5 | `220255` | 3 | 8,9 | 5,9 |
| 6 | `221923` | 3 | 8,7 | 3,5 |
| 7 | `223777` | 1 | 8,4 | 8,4 |
| 8 | `221985` | 4 | 8,3 | 4,4 |
| 9 | `220816` | 5 | 8,2 | 3,0 |
| 10 | `220128` | 6 | 8,1 | 3,1 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221311` | 4 | 10,7 | 3,6 |
| 2 | `220080` | 7 | 10,1 | 3,9 |
| 3 | `222524` | 4 | 9,6 | 4,0 |
| 4 | `224503` | 5 | 9,1 | 3,9 |
| 5 | `220255` | 3 | 8,9 | 5,9 |
| 6 | `221923` | 3 | 8,7 | 3,5 |
| 7 | `223777` | 1 | 8,4 | 8,4 |
| 8 | `221985` | 4 | 8,3 | 4,4 |
| 9 | `220816` | 5 | 8,2 | 3,0 |
| 10 | `220128` | 6 | 8,1 | 3,1 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221311` | 4 | 10,7 | 3,6 |
| 2 | `220080` | 7 | 10,1 | 3,9 |
| 3 | `222524` | 4 | 9,6 | 4,0 |
| 4 | `224503` | 5 | 9,1 | 3,9 |
| 5 | `220255` | 3 | 8,9 | 5,9 |
| 6 | `221923` | 3 | 8,7 | 3,5 |
| 7 | `223777` | 1 | 8,4 | 8,4 |
| 8 | `221985` | 4 | 8,3 | 4,4 |
| 9 | `220816` | 5 | 8,2 | 3,0 |
| 10 | `220128` | 6 | 8,1 | 3,1 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/797f1f4853a579d9854a64c0abe0af8f48e1b1b3/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/797f1f4853a579d9854a64c0abe0af8f48e1b1b3/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/797f1f4853a579d9854a64c0abe0af8f48e1b1b3/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 12 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 182 | 73,7 |
| 2 | Mülheim | Mülheim | 158 | 22,1 |
| 3 | Sülz | Lindenthal | 113 | 21,9 |
| 4 | Nippes | Nippes | 110 | 36,7 |
| 5 | Zollstock | Rodenkirchen | 106 | 21,0 |
| 6 | Lindenthal | Lindenthal | 99 | 13,0 |
| 7 | Niehl | Nippes | 88 | 7,4 |
| 8 | Kalk | Kalk | 88 | 30,2 |
| 9 | Deutz | Innenstadt | 82 | 15,5 |
| 10 | Ehrenfeld | Ehrenfeld | 73 | 19,3 |
| 11 | Neustadt/Süd | Innenstadt | 67 | 23,4 |
| 12 | Altstadt/Süd | Innenstadt | 61 | 26,3 |
| 13 | Neustadt/Nord | Innenstadt | 58 | 16,8 |
| 14 | Bickendorf | Ehrenfeld | 57 | 24,7 |
| 15 | Ossendorf | Ehrenfeld | 57 | 8,4 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 450 | 19,0 % | 27,4 |
| Lindenthal | 381 | 16,1 % | 9,2 |
| Nippes | 334 | 14,1 % | 10,6 |
| Mülheim | 297 | 12,6 % | 5,6 |
| Rodenkirchen | 289 | 12,2 % | 5,3 |
| Ehrenfeld | 264 | 11,2 % | 11,0 |
| Kalk | 220 | 9,3 % | 5,8 |
| Porz | 80 | 3,4 % | 1,0 |
| Chorweiler | 50 | 2,1 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/797f1f4853a579d9854a64c0abe0af8f48e1b1b3/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **09–10 Uhr** (455 Fahrten). Ø Strecke heute: **1.471 m** Luftlinie, Ø Geschwindigkeit: **8,6 km/h**.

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
| 08–09 Uhr | 295 | – | 1.495 | – | 8,1 | – |
| 09–10 Uhr | 455 | – | 1.538 | – | 8,9 | – |
| 10–11 Uhr | 453 | – | 1.399 | – | 8,4 | – |
| 11–12 Uhr | 36 | – | 832 | – | 8,6 | – |
| 12–13 Uhr | 0 | – | – | – | – | – |
| 13–14 Uhr | 0 | – | – | – | – | – |
| 14–15 Uhr | 0 | – | – | – | – | – |
| 15–16 Uhr | 0 | – | – | – | – | – |
| 16–17 Uhr | 0 | – | – | – | – | – |
| 17–18 Uhr | 0 | – | – | – | – | – |
| 18–19 Uhr | 0 | – | – | – | – | – |
| 19–20 Uhr | 0 | – | – | – | – | – |
| 20–21 Uhr | 0 | – | – | – | – | – |
| 21–22 Uhr | 0 | – | – | – | – | – |
| 22–23 Uhr | 0 | – | – | – | – | – |
| 23–24 Uhr | 0 | – | – | – | – | – |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/797f1f4853a579d9854a64c0abe0af8f48e1b1b3/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 39 | 1,6 |
| 2 | Altstadt/Nord ↔ Neustadt/Nord | 35 | 1,2 |
| 3 | Ehrenfeld ↔ Neuehrenfeld | 34 | 1,0 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 29 | 1,2 |
| 5 | Neustadt/Süd ↔ Zollstock | 26 | 1,6 |
| 6 | Neustadt/Süd ↔ Sülz | 25 | 1,6 |
| 7 | Lindenthal ↔ Sülz | 23 | 0,9 |
| 8 | Neustadt/Nord ↔ Nippes | 22 | 1,3 |
| 9 | Altstadt/Nord ↔ Neustadt/Süd | 21 | 1,9 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 21 | 2,0 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225107` | Zollstock | 4 Std. |
| 2 | `29852` | Bickendorf | 4 Std. |
| 3 | `220000` | außerhalb Kölns | 4 Std. |
| 4 | `220001` | Maritim | 4 Std. |
| 5 | `225106` | Urbach | 4 Std. |
| 6 | `220004` | Zollstock | 4 Std. |
| 7 | `220005` | Obenmarspforten | 4 Std. |
| 8 | `220006` | Zündorf Ranzeler Str. | 4 Std. |
| 9 | `220007` | Kalk | 4 Std. |
| 10 | `220008` | Buchforst | 4 Std. |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/797f1f4853a579d9854a64c0abe0af8f48e1b1b3/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Sa 12.12. | 1.319 | 1.940,6 | 1 | 2.486 | 46 |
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
