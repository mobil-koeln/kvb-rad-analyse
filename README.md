# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-12.%20Dezember%202026%2C%2013%3A22%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 12. Dezember 2026, 13:22 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.370-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.370"> <img src="https://img.shields.io/badge/Fahrten%20heute-2.555-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 2.555"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/6b3fd54e1fcc646bfab26258583b0cd5bfc08b9f/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.370 |
| … davon an einer Station | 758 |
| … davon frei im Stadtgebiet abgestellt | 1.612 |
| … davon außerhalb der Kölner Stadtgrenze | 82 |
| Fahrten heute | 2.555 |
| Bewegte Räder heute | 1.164 |
| Gefahrene Strecke heute (Luftlinie) | 3.820,8 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.495 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,2 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 8,2 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 2.555 |
| Abrufe des Live-Feeds | 71 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/6b3fd54e1fcc646bfab26258583b0cd5bfc08b9f/docs/images/top-raeder.svg" width="800"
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
| 1 | `221985` | 8 | 13,7 | 4,4 |
| 2 | `221311` | 5 | 12,1 | 3,6 |
| 3 | `224602` | 6 | 11,8 | 3,8 |
| 4 | `221086` | 8 | 11,7 | 2,4 |
| 5 | `224944` | 4 | 10,8 | 4,6 |
| 6 | `224497` | 6 | 10,7 | 4,8 |
| 7 | `222899` | 3 | 10,7 | 6,4 |
| 8 | `223008` | 5 | 10,7 | 3,4 |
| 9 | `223440` | 5 | 10,6 | 3,2 |
| 10 | `221144` | 4 | 10,5 | 4,2 |

</td>
<td valign="top">

<b>Diese Woche (KW 50)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221985` | 8 | 13,7 | 4,4 |
| 2 | `221311` | 5 | 12,1 | 3,6 |
| 3 | `224602` | 6 | 11,8 | 3,8 |
| 4 | `221086` | 8 | 11,7 | 2,4 |
| 5 | `224944` | 4 | 10,8 | 4,6 |
| 6 | `224497` | 6 | 10,7 | 4,8 |
| 7 | `222899` | 3 | 10,7 | 6,4 |
| 8 | `223008` | 5 | 10,7 | 3,4 |
| 9 | `223440` | 5 | 10,6 | 3,2 |
| 10 | `221144` | 4 | 10,5 | 4,2 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221985` | 8 | 13,7 | 4,4 |
| 2 | `221311` | 5 | 12,1 | 3,6 |
| 3 | `224602` | 6 | 11,8 | 3,8 |
| 4 | `221086` | 8 | 11,7 | 2,4 |
| 5 | `224944` | 4 | 10,8 | 4,6 |
| 6 | `224497` | 6 | 10,7 | 4,8 |
| 7 | `222899` | 3 | 10,7 | 6,4 |
| 8 | `223008` | 5 | 10,7 | 3,4 |
| 9 | `223440` | 5 | 10,6 | 3,2 |
| 10 | `221144` | 4 | 10,5 | 4,2 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221985` | 8 | 13,7 | 4,4 |
| 2 | `221311` | 5 | 12,1 | 3,6 |
| 3 | `224602` | 6 | 11,8 | 3,8 |
| 4 | `221086` | 8 | 11,7 | 2,4 |
| 5 | `224944` | 4 | 10,8 | 4,6 |
| 6 | `224497` | 6 | 10,7 | 4,8 |
| 7 | `222899` | 3 | 10,7 | 6,4 |
| 8 | `223008` | 5 | 10,7 | 3,4 |
| 9 | `223440` | 5 | 10,6 | 3,2 |
| 10 | `221144` | 4 | 10,5 | 4,2 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/6b3fd54e1fcc646bfab26258583b0cd5bfc08b9f/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/6b3fd54e1fcc646bfab26258583b0cd5bfc08b9f/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/6b3fd54e1fcc646bfab26258583b0cd5bfc08b9f/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 13 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 215 | 87,1 |
| 2 | Mülheim | Mülheim | 141 | 19,7 |
| 3 | Sülz | Lindenthal | 98 | 19,0 |
| 4 | Zollstock | Rodenkirchen | 93 | 18,5 |
| 5 | Nippes | Nippes | 92 | 30,7 |
| 6 | Kalk | Kalk | 89 | 30,6 |
| 7 | Deutz | Innenstadt | 87 | 16,4 |
| 8 | Lindenthal | Lindenthal | 87 | 11,4 |
| 9 | Niehl | Nippes | 80 | 6,7 |
| 10 | Neustadt/Süd | Innenstadt | 65 | 22,7 |
| 11 | Altstadt/Süd | Innenstadt | 62 | 26,8 |
| 12 | Ehrenfeld | Ehrenfeld | 62 | 16,4 |
| 13 | Müngersdorf | Lindenthal | 59 | 11,6 |
| 14 | Bickendorf | Ehrenfeld | 59 | 25,6 |
| 15 | Ossendorf | Ehrenfeld | 57 | 8,4 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 483 | 21,1 % | 29,4 |
| Lindenthal | 369 | 16,1 % | 8,9 |
| Nippes | 309 | 13,5 % | 9,8 |
| Mülheim | 286 | 12,5 % | 5,4 |
| Rodenkirchen | 247 | 10,8 % | 4,5 |
| Ehrenfeld | 243 | 10,6 % | 10,1 |
| Kalk | 218 | 9,5 % | 5,8 |
| Porz | 85 | 3,7 % | 1,1 |
| Chorweiler | 49 | 2,1 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/6b3fd54e1fcc646bfab26258583b0cd5bfc08b9f/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **12–13 Uhr** (673 Fahrten). Ø Strecke heute: **1.495 m** Luftlinie, Ø Geschwindigkeit: **8,2 km/h**.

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
| 10–11 Uhr | 468 | – | 1.431 | – | 8,1 | – |
| 11–12 Uhr | 461 | – | 1.518 | – | 7,9 | – |
| 12–13 Uhr | 673 | – | 1.547 | – | 8,2 | – |
| 13–14 Uhr | 120 | – | 1.106 | – | 9,2 | – |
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/6b3fd54e1fcc646bfab26258583b0cd5bfc08b9f/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 71 | 1,5 |
| 2 | Ehrenfeld ↔ Neuehrenfeld | 65 | 1,1 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 63 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 57 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 54 | 1,6 |
| 6 | Lindenthal ↔ Sülz | 47 | 1,1 |
| 7 | Altstadt/Nord ↔ Neustadt/Süd | 44 | 1,7 |
| 8 | Sülz ↔ Zollstock | 43 | 1,2 |
| 9 | Neustadt/Nord ↔ Nippes | 38 | 1,3 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 37 | 1,9 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225106` | Urbach | 6 Std. |
| 2 | `225047` | Humboldt/Gremberg | 6 Std. |
| 3 | `225050` | Zollstock | 6 Std. |
| 4 | `225054` | Mülheim | 6 Std. |
| 5 | `225038` | Altstadt/Süd | 6 Std. |
| 6 | `225039` | Lindenthal | 6 Std. |
| 7 | `225041` | Feuerbachstraße/Böcklinstr | 6 Std. |
| 8 | `225042` | Klettenberg | 6 Std. |
| 9 | `225044` | Altstadt/Süd | 6 Std. |
| 10 | `225046` | St Andreas (R) | 6 Std. |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/6b3fd54e1fcc646bfab26258583b0cd5bfc08b9f/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Sa 12.12. | 2.555 | 3.820,8 | 4 | 2.463 | 71 |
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
