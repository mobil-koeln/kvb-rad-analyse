# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-13.%20Dezember%202026%2C%2010%3A19%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 13. Dezember 2026, 10:19 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.464-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.464"> <img src="https://img.shields.io/badge/Fahrten%20heute-2.061-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 2.061"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/4619da609e82cc867139259feef3cdc99c7a88dd/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.464 |
| … davon an einer Station | 660 |
| … davon frei im Stadtgebiet abgestellt | 1.804 |
| … davon außerhalb der Kölner Stadtgrenze | 80 |
| Fahrten heute | 2.061 |
| Bewegte Räder heute | 1.041 |
| Gefahrene Strecke heute (Luftlinie) | 3.729,2 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.809 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,8 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,9 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 13.097 |
| Abrufe des Live-Feeds | 323 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/4619da609e82cc867139259feef3cdc99c7a88dd/docs/images/top-raeder.svg" width="800"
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
| 1 | `222105` | 3 | 16,0 | 7,9 |
| 2 | `220013` | 5 | 15,9 | 4,6 |
| 3 | `222259` | 7 | 13,1 | 3,0 |
| 4 | `220873` | 5 | 13,1 | 4,5 |
| 5 | `220863` | 5 | 12,7 | 6,9 |
| 6 | `220009` | 4 | 12,6 | 4,5 |
| 7 | `220214` | 6 | 12,4 | 3,3 |
| 8 | `220850` | 5 | 12,4 | 7,3 |
| 9 | `224544` | 5 | 12,2 | 4,8 |
| 10 | `220065` | 5 | 12,2 | 3,7 |

</td>
<td valign="top">

<b>Diese Woche (KW 50)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222641` | 14 | 41,8 | 6,5 |
| 2 | `220110` | 13 | 38,2 | 6,0 |
| 3 | `220044` | 20 | 37,5 | 5,1 |
| 4 | `222105` | 10 | 37,3 | 7,9 |
| 5 | `220863` | 17 | 35,5 | 6,9 |
| 6 | `221926` | 21 | 35,2 | 3,6 |
| 7 | `223756` | 18 | 34,9 | 6,3 |
| 8 | `224583` | 16 | 34,7 | 6,0 |
| 9 | `222459` | 15 | 34,6 | 5,6 |
| 10 | `222188` | 16 | 33,2 | 5,2 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222641` | 14 | 41,8 | 6,5 |
| 2 | `220110` | 13 | 38,2 | 6,0 |
| 3 | `220044` | 20 | 37,5 | 5,1 |
| 4 | `222105` | 10 | 37,3 | 7,9 |
| 5 | `220863` | 17 | 35,5 | 6,9 |
| 6 | `221926` | 21 | 35,2 | 3,6 |
| 7 | `223756` | 18 | 34,9 | 6,3 |
| 8 | `224583` | 16 | 34,7 | 6,0 |
| 9 | `222459` | 15 | 34,6 | 5,6 |
| 10 | `222188` | 16 | 33,2 | 5,2 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222641` | 14 | 41,8 | 6,5 |
| 2 | `220110` | 13 | 38,2 | 6,0 |
| 3 | `220044` | 20 | 37,5 | 5,1 |
| 4 | `222105` | 10 | 37,3 | 7,9 |
| 5 | `220863` | 17 | 35,5 | 6,9 |
| 6 | `221926` | 21 | 35,2 | 3,6 |
| 7 | `223756` | 18 | 34,9 | 6,3 |
| 8 | `224583` | 16 | 34,7 | 6,0 |
| 9 | `222459` | 15 | 34,6 | 5,6 |
| 10 | `222188` | 16 | 33,2 | 5,2 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/4619da609e82cc867139259feef3cdc99c7a88dd/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/4619da609e82cc867139259feef3cdc99c7a88dd/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/4619da609e82cc867139259feef3cdc99c7a88dd/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 11 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Mülheim | Mülheim | 146 | 20,4 |
| 2 | Altstadt/Nord | Innenstadt | 140 | 56,7 |
| 3 | Sülz | Lindenthal | 121 | 23,5 |
| 4 | Nippes | Nippes | 118 | 39,3 |
| 5 | Zollstock | Rodenkirchen | 110 | 21,8 |
| 6 | Lindenthal | Lindenthal | 108 | 14,1 |
| 7 | Deutz | Innenstadt | 100 | 18,9 |
| 8 | Bickendorf | Ehrenfeld | 86 | 37,3 |
| 9 | Niehl | Nippes | 74 | 6,2 |
| 10 | Kalk | Kalk | 71 | 24,4 |
| 11 | Bilderstöckchen | Nippes | 64 | 17,1 |
| 12 | Poll | Porz | 63 | 12,2 |
| 13 | Neuehrenfeld | Ehrenfeld | 60 | 23,7 |
| 14 | Neustadt/Süd | Innenstadt | 60 | 21,0 |
| 15 | Ossendorf | Ehrenfeld | 56 | 8,2 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Lindenthal | 398 | 16,7 % | 9,6 |
| Innenstadt | 394 | 16,5 % | 24,0 |
| Nippes | 355 | 14,9 % | 11,2 |
| Mülheim | 302 | 12,7 % | 5,7 |
| Rodenkirchen | 296 | 12,4 % | 5,4 |
| Ehrenfeld | 278 | 11,7 % | 11,5 |
| Kalk | 210 | 8,8 % | 5,6 |
| Porz | 102 | 4,3 % | 1,3 |
| Chorweiler | 49 | 2,1 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/4619da609e82cc867139259feef3cdc99c7a88dd/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **00–01 Uhr** (501 Fahrten). Ø Strecke heute: **1.809 m** Luftlinie, Ø Geschwindigkeit: **8,8 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 1 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 501 | – | 1.987 | – | 9,4 | – |
| 01–02 Uhr | 392 | – | 1.934 | – | 8,7 | – |
| 02–03 Uhr | 223 | – | 1.831 | – | 7,3 | – |
| 03–04 Uhr | 185 | – | 1.899 | – | 8,2 | – |
| 04–05 Uhr | 116 | – | 1.802 | – | 7,3 | – |
| 05–06 Uhr | 88 | – | 1.628 | – | 9,9 | – |
| 06–07 Uhr | 54 | – | 1.484 | – | 9,6 | – |
| 07–08 Uhr | 60 | 80,0 | 1.509 | 1.696 | 10,6 | 10,4 |
| 08–09 Uhr | 130 | 297,0 | 1.614 | 1.488 | 9,1 | 7,3 |
| 09–10 Uhr | 282 | 456,0 | 1.614 | 1.535 | 10,0 | 8,6 |
| 10–11 Uhr | 30 | 470,0 | 935 | 1.431 | 10,2 | 7,4 |
| 11–12 Uhr | 0 | 461,0 | – | 1.518 | – | 7,9 |
| 12–13 Uhr | 0 | 691,0 | – | 1.587 | – | 7,1 |
| 13–14 Uhr | 0 | 897,0 | – | 1.685 | – | 7,6 |
| 14–15 Uhr | 0 | 938,0 | – | 2.006 | – | 7,4 |
| 15–16 Uhr | 0 | 781,0 | – | 1.573 | – | 7,4 |
| 16–17 Uhr | 0 | 750,0 | – | 1.585 | – | 7,5 |
| 17–18 Uhr | 0 | 1.034,0 | – | 2.128 | – | 7,9 |
| 18–19 Uhr | 0 | 975,0 | – | 1.735 | – | 8,1 |
| 19–20 Uhr | 0 | 860,0 | – | 1.541 | – | 7,1 |
| 20–21 Uhr | 0 | 700,0 | – | 1.513 | – | 8,1 |
| 21–22 Uhr | 0 | 574,0 | – | 1.431 | – | 7,3 |
| 22–23 Uhr | 0 | 554,0 | – | 1.636 | – | 8,6 |
| 23–24 Uhr | 0 | 518,0 | – | 1.724 | – | 8,7 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/4619da609e82cc867139259feef3cdc99c7a88dd/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Neustadt/Süd ↔ Sülz | 316 | 1,6 |
| 2 | Ehrenfeld ↔ Neuehrenfeld | 301 | 1,1 |
| 3 | Lindenthal ↔ Neustadt/Süd | 298 | 1,6 |
| 4 | Altstadt/Nord ↔ Neustadt/Nord | 296 | 1,1 |
| 5 | Altstadt/Süd ↔ Neustadt/Süd | 294 | 1,1 |
| 6 | Lindenthal ↔ Sülz | 239 | 1,2 |
| 7 | Neustadt/Nord ↔ Neustadt/Süd | 237 | 1,7 |
| 8 | Ehrenfeld ↔ Neustadt/Nord | 211 | 1,8 |
| 9 | Ehrenfeld ↔ Lindenthal | 197 | 2,1 |
| 10 | Altstadt/Nord ↔ Altstadt/Süd | 189 | 1,2 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `29852` | Bickendorf | 27 Std. |
| 2 | `225085` | Bergisch Gladbach S/Busbahnhof KVB | 27 Std. |
| 3 | `220000` | außerhalb Kölns | 27 Std. |
| 4 | `220006` | Zündorf Ranzeler Str. | 27 Std. |
| 5 | `220012` | Merheim | 27 Std. |
| 6 | `220035` | Rösrather Str./Gröppersgasse | 27 Std. |
| 7 | `220034` | Poll | 27 Std. |
| 8 | `220033` | außerhalb Kölns | 27 Std. |
| 9 | `222186` | Lülsdorfer Straße (R) | 27 Std. |
| 10 | `222190` | Ossendorf | 27 Std. |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/4619da609e82cc867139259feef3cdc99c7a88dd/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| So 13.12. | 2.061 | 3.729,2 | 19 | 2.476 | 124 |
| Sa 12.12. | 11.036 | 18.452,6 | 54 | 2.391 | 199 |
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
