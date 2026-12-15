# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-15.%20Dezember%202026%2C%2009%3A38%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 15. Dezember 2026, 09:38 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.321-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.321"> <img src="https://img.shields.io/badge/Fahrten%20heute-3.018-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 3.018"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/98b257dcf4b50e9fd9971043892c9121a7f6b3c8/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.321 |
| … davon an einer Station | 732 |
| … davon frei im Stadtgebiet abgestellt | 1.589 |
| … davon außerhalb der Kölner Stadtgrenze | 79 |
| Fahrten heute | 3.018 |
| Bewegte Räder heute | 1.331 |
| Gefahrene Strecke heute (Luftlinie) | 4.990,0 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.653 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 9,4 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,3 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 37.463 |
| Abrufe des Live-Feeds | 893 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/98b257dcf4b50e9fd9971043892c9121a7f6b3c8/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Di, 15. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223124` | 6 | 18,6 | 4,6 |
| 2 | `223499` | 5 | 16,9 | 6,9 |
| 3 | `223945` | 4 | 16,8 | 6,6 |
| 4 | `224634` | 6 | 16,1 | 7,7 |
| 5 | `220479` | 5 | 14,4 | 5,8 |
| 6 | `223724` | 5 | 14,4 | 5,1 |
| 7 | `223999` | 4 | 13,5 | 10,1 |
| 8 | `220201` | 5 | 13,5 | 5,2 |
| 9 | `223515` | 5 | 12,9 | 4,5 |
| 10 | `220556` | 5 | 12,7 | 3,8 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224271` | 25 | 42,8 | 3,2 |
| 2 | `224591` | 19 | 41,4 | 5,4 |
| 3 | `224550` | 19 | 40,0 | 5,5 |
| 4 | `224872` | 15 | 39,8 | 7,2 |
| 5 | `223251` | 21 | 39,6 | 3,7 |
| 6 | `222128` | 18 | 38,9 | 6,4 |
| 7 | `221471` | 21 | 38,7 | 4,3 |
| 8 | `222049` | 23 | 38,1 | 4,3 |
| 9 | `220972` | 19 | 37,7 | 5,7 |
| 10 | `222852` | 25 | 37,4 | 3,8 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 39 | 78,9 | 5,0 |
| 2 | `221515` | 42 | 78,1 | 4,4 |
| 3 | `220124` | 43 | 77,9 | 5,0 |
| 4 | `220155` | 51 | 75,3 | 5,1 |
| 5 | `220198` | 32 | 72,4 | 7,5 |
| 6 | `222720` | 40 | 72,3 | 4,5 |
| 7 | `221471` | 42 | 71,9 | 4,3 |
| 8 | `224605` | 42 | 71,9 | 6,2 |
| 9 | `224583` | 41 | 70,9 | 6,0 |
| 10 | `224249` | 42 | 70,2 | 5,0 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 39 | 78,9 | 5,0 |
| 2 | `221515` | 42 | 78,1 | 4,4 |
| 3 | `220124` | 43 | 77,9 | 5,0 |
| 4 | `220155` | 51 | 75,3 | 5,1 |
| 5 | `220198` | 32 | 72,4 | 7,5 |
| 6 | `222720` | 40 | 72,3 | 4,5 |
| 7 | `221471` | 42 | 71,9 | 4,3 |
| 8 | `224605` | 42 | 71,9 | 6,2 |
| 9 | `224583` | 41 | 70,9 | 6,0 |
| 10 | `224249` | 42 | 70,2 | 5,0 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/98b257dcf4b50e9fd9971043892c9121a7f6b3c8/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/98b257dcf4b50e9fd9971043892c9121a7f6b3c8/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/98b257dcf4b50e9fd9971043892c9121a7f6b3c8/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 9 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Lindenthal | Lindenthal | 186 | 24,4 |
| 2 | Altstadt/Nord | Innenstadt | 133 | 53,9 |
| 3 | Mülheim | Mülheim | 132 | 18,4 |
| 4 | Deutz | Innenstadt | 105 | 19,8 |
| 5 | Müngersdorf | Lindenthal | 104 | 20,5 |
| 6 | Neustadt/Nord | Innenstadt | 92 | 26,6 |
| 7 | Niehl | Nippes | 89 | 7,4 |
| 8 | Poll | Porz | 72 | 13,9 |
| 9 | Altstadt/Süd | Innenstadt | 66 | 28,5 |
| 10 | Ossendorf | Ehrenfeld | 64 | 9,4 |
| 11 | Sülz | Lindenthal | 64 | 12,4 |
| 12 | Zollstock | Rodenkirchen | 57 | 11,3 |
| 13 | Neustadt/Süd | Innenstadt | 57 | 19,9 |
| 14 | Nippes | Nippes | 55 | 18,3 |
| 15 | Kalk | Kalk | 55 | 18,9 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Lindenthal | 483 | 21,5 % | 11,6 |
| Innenstadt | 453 | 20,2 % | 27,6 |
| Mülheim | 277 | 12,4 % | 5,3 |
| Nippes | 273 | 12,2 % | 8,7 |
| Ehrenfeld | 227 | 10,1 % | 9,4 |
| Rodenkirchen | 191 | 8,5 % | 3,5 |
| Kalk | 176 | 7,9 % | 4,7 |
| Porz | 118 | 5,3 % | 1,5 |
| Chorweiler | 44 | 2,0 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/98b257dcf4b50e9fd9971043892c9121a7f6b3c8/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **08–09 Uhr** (1.010 Fahrten). Ø Strecke heute: **1.653 m** Luftlinie, Ø Geschwindigkeit: **9,4 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 3 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 139 | 302,0 | 1.512 | 1.935 | 9,0 | 7,0 |
| 01–02 Uhr | 77 | 227,5 | 1.754 | 1.986 | 9,7 | 7,9 |
| 02–03 Uhr | 47 | 132,5 | 2.424 | 1.824 | 9,8 | 6,2 |
| 03–04 Uhr | 34 | 111,0 | 2.472 | 1.845 | 9,7 | 8,4 |
| 04–05 Uhr | 50 | 78,0 | 2.019 | 1.842 | 8,9 | 6,7 |
| 05–06 Uhr | 103 | 94,5 | 1.577 | 1.614 | 8,1 | 4,4 |
| 06–07 Uhr | 314 | 156,5 | 1.496 | 1.438 | 9,4 | 5,9 |
| 07–08 Uhr | 927 | 328,3 | 1.664 | 1.617 | 9,4 | 8,5 |
| 08–09 Uhr | 1.010 | 460,7 | 1.726 | 1.632 | 9,6 | 7,7 |
| 09–10 Uhr | 317 | 527,0 | 1.350 | 1.619 | 10,1 | 8,0 |
| 10–11 Uhr | 0 | 464,3 | – | 1.502 | – | 7,6 |
| 11–12 Uhr | 0 | 569,3 | – | 1.549 | – | 7,4 |
| 12–13 Uhr | 0 | 709,3 | – | 1.574 | – | 7,0 |
| 13–14 Uhr | 0 | 832,3 | – | 1.578 | – | 6,9 |
| 14–15 Uhr | 0 | 723,0 | – | 1.707 | – | 7,2 |
| 15–16 Uhr | 0 | 778,7 | – | 1.601 | – | 6,2 |
| 16–17 Uhr | 0 | 840,7 | – | 1.566 | – | 7,4 |
| 17–18 Uhr | 0 | 951,7 | – | 1.807 | – | 7,0 |
| 18–19 Uhr | 0 | 854,7 | – | 1.601 | – | 7,5 |
| 19–20 Uhr | 0 | 791,7 | – | 1.567 | – | 7,0 |
| 20–21 Uhr | 0 | 630,0 | – | 1.549 | – | 7,7 |
| 21–22 Uhr | 0 | 530,0 | – | 1.544 | – | 6,5 |
| 22–23 Uhr | 0 | 431,0 | – | 1.652 | – | 8,0 |
| 23–24 Uhr | 0 | 324,3 | – | 1.675 | – | 8,1 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/98b257dcf4b50e9fd9971043892c9121a7f6b3c8/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 1022 | 1,6 |
| 2 | Lindenthal ↔ Sülz | 960 | 1,2 |
| 3 | Altstadt/Süd ↔ Neustadt/Süd | 886 | 1,1 |
| 4 | Altstadt/Nord ↔ Neustadt/Nord | 857 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 842 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 698 | 1,1 |
| 7 | Ehrenfeld ↔ Lindenthal | 638 | 2,1 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 635 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 596 | 1,7 |
| 10 | Ehrenfeld ↔ Neustadt/Nord | 585 | 1,8 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `220028` | Aldi Flittard | 3,1 Tage |
| 2 | `225106` | Urbach | 3,1 Tage |
| 3 | `29852` | Bickendorf | 3,1 Tage |
| 4 | `220000` | außerhalb Kölns | 3,1 Tage |
| 5 | `220025` | Kalk | 3,1 Tage |
| 6 | `220024` | Klinik Merheim | 3,1 Tage |
| 7 | `225100` | Longerich (R) | 3,1 Tage |
| 8 | `222842` | (H) Auguste-Kowalski-Str. | 3,1 Tage |
| 9 | `222819` | Bhf Stümpen - KVB | 3,1 Tage |
| 10 | `222695` | Neustadt/Nord | 3,1 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/98b257dcf4b50e9fd9971043892c9121a7f6b3c8/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Di 15.12. | 3.018 | 4.990,0 | 20 | 2.407 | 116 |
| Mo 14.12. | 13.865 | 21.366,8 | 73 | 2.394 | 290 |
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
