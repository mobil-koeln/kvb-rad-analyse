# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-15.%20Dezember%202026%2C%2007%3A38%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 15. Dezember 2026, 07:38 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.327-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.327"> <img src="https://img.shields.io/badge/Fahrten%20heute-1.050-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 1.050"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d1261d070e0ef9b9ca262f376bb5f94108bbf43b/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.327 |
| … davon an einer Station | 679 |
| … davon frei im Stadtgebiet abgestellt | 1.648 |
| … davon außerhalb der Kölner Stadtgrenze | 78 |
| Fahrten heute | 1.050 |
| Bewegte Räder heute | 683 |
| Gefahrene Strecke heute (Luftlinie) | 1.632,3 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.555 m |
| Typische Fahrzeit heute (Median, geschätzt) | 8 min |
| Ø Geschwindigkeit heute (Luftlinie) | 9,4 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,4 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 35.485 |
| Abrufe des Live-Feeds | 869 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d1261d070e0ef9b9ca262f376bb5f94108bbf43b/docs/images/top-raeder.svg" width="800"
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
| 1 | `224634` | 3 | 13,3 | 7,7 |
| 2 | `223124` | 3 | 12,7 | 4,6 |
| 3 | `223999` | 1 | 10,1 | 10,1 |
| 4 | `223499` | 2 | 9,9 | 6,9 |
| 5 | `220823` | 3 | 9,1 | 3,4 |
| 6 | `220844` | 1 | 8,8 | 8,8 |
| 7 | `222959` | 5 | 8,2 | 2,9 |
| 8 | `224805` | 5 | 7,9 | 2,4 |
| 9 | `223469` | 2 | 7,6 | 4,4 |
| 10 | `222951` | 2 | 7,6 | 6,3 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224872` | 15 | 39,8 | 7,2 |
| 2 | `222128` | 18 | 38,9 | 6,4 |
| 3 | `224271` | 21 | 37,9 | 3,2 |
| 4 | `220972` | 19 | 37,7 | 5,7 |
| 5 | `224591` | 16 | 37,0 | 5,4 |
| 6 | `222852` | 24 | 36,6 | 3,8 |
| 7 | `224550` | 17 | 35,9 | 5,5 |
| 8 | `222359` | 21 | 35,8 | 4,4 |
| 9 | `223251` | 19 | 35,2 | 3,7 |
| 10 | `223080` | 21 | 34,8 | 5,2 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221515` | 42 | 78,1 | 4,4 |
| 2 | `220155` | 50 | 72,9 | 5,1 |
| 3 | `224302` | 36 | 72,6 | 5,0 |
| 4 | `220198` | 32 | 72,4 | 7,5 |
| 5 | `222720` | 40 | 72,3 | 4,5 |
| 6 | `220124` | 40 | 70,5 | 5,0 |
| 7 | `224583` | 40 | 69,6 | 6,0 |
| 8 | `223092` | 32 | 69,5 | 5,7 |
| 9 | `224249` | 41 | 69,1 | 5,0 |
| 10 | `224605` | 40 | 69,0 | 6,2 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221515` | 42 | 78,1 | 4,4 |
| 2 | `220155` | 50 | 72,9 | 5,1 |
| 3 | `224302` | 36 | 72,6 | 5,0 |
| 4 | `220198` | 32 | 72,4 | 7,5 |
| 5 | `222720` | 40 | 72,3 | 4,5 |
| 6 | `220124` | 40 | 70,5 | 5,0 |
| 7 | `224583` | 40 | 69,6 | 6,0 |
| 8 | `223092` | 32 | 69,5 | 5,7 |
| 9 | `224249` | 41 | 69,1 | 5,0 |
| 10 | `224605` | 40 | 69,0 | 6,2 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d1261d070e0ef9b9ca262f376bb5f94108bbf43b/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d1261d070e0ef9b9ca262f376bb5f94108bbf43b/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d1261d070e0ef9b9ca262f376bb5f94108bbf43b/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Mülheim | Mülheim | 142 | 19,8 |
| 2 | Sülz | Lindenthal | 109 | 21,1 |
| 3 | Niehl | Nippes | 105 | 8,8 |
| 4 | Zollstock | Rodenkirchen | 93 | 18,5 |
| 5 | Nippes | Nippes | 89 | 29,7 |
| 6 | Lindenthal | Lindenthal | 86 | 11,3 |
| 7 | Deutz | Innenstadt | 77 | 14,5 |
| 8 | Altstadt/Nord | Innenstadt | 75 | 30,4 |
| 9 | Ehrenfeld | Ehrenfeld | 73 | 19,3 |
| 10 | Ossendorf | Ehrenfeld | 70 | 10,3 |
| 11 | Neuehrenfeld | Ehrenfeld | 67 | 26,4 |
| 12 | Poll | Porz | 65 | 12,6 |
| 13 | Müngersdorf | Lindenthal | 64 | 12,6 |
| 14 | Kalk | Kalk | 59 | 20,3 |
| 15 | Humboldt/Gremberg | Kalk | 58 | 20,4 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Lindenthal | 425 | 18,9 % | 10,2 |
| Nippes | 324 | 14,4 % | 10,3 |
| Innenstadt | 301 | 13,4 % | 18,3 |
| Mülheim | 287 | 12,8 % | 5,4 |
| Ehrenfeld | 285 | 12,7 % | 11,8 |
| Rodenkirchen | 256 | 11,4 % | 4,7 |
| Kalk | 218 | 9,7 % | 5,8 |
| Porz | 109 | 4,8 % | 1,4 |
| Chorweiler | 44 | 2,0 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d1261d070e0ef9b9ca262f376bb5f94108bbf43b/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **06–07 Uhr** (312 Fahrten). Ø Strecke heute: **1.555 m** Luftlinie, Ø Geschwindigkeit: **9,4 km/h**.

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
| 06–07 Uhr | 312 | 156,5 | 1.495 | 1.438 | 9,9 | 5,9 |
| 07–08 Uhr | 288 | 328,3 | 1.248 | 1.617 | 9,5 | 8,5 |
| 08–09 Uhr | 0 | 460,7 | – | 1.632 | – | 7,7 |
| 09–10 Uhr | 0 | 527,0 | – | 1.619 | – | 8,0 |
| 10–11 Uhr | 0 | 464,3 | – | 1.502 | – | 7,6 |
| 11–12 Uhr | 0 | 569,3 | – | 1.549 | – | 7,4 |
| 12–13 Uhr | 0 | 709,3 | – | 1.574 | – | 7,0 |
| 13–14 Uhr | 0 | 832,3 | – | 1.578 | – | 6,9 |
| 14–15 Uhr | 0 | 722,7 | – | 1.707 | – | 7,4 |
| 15–16 Uhr | 0 | 778,0 | – | 1.601 | – | 6,6 |
| 16–17 Uhr | 0 | 840,3 | – | 1.566 | – | 7,6 |
| 17–18 Uhr | 0 | 951,3 | – | 1.808 | – | 7,1 |
| 18–19 Uhr | 0 | 854,3 | – | 1.601 | – | 7,7 |
| 19–20 Uhr | 0 | 791,7 | – | 1.567 | – | 7,0 |
| 20–21 Uhr | 0 | 629,7 | – | 1.549 | – | 7,9 |
| 21–22 Uhr | 0 | 529,0 | – | 1.541 | – | 7,2 |
| 22–23 Uhr | 0 | 431,0 | – | 1.652 | – | 8,0 |
| 23–24 Uhr | 0 | 324,3 | – | 1.675 | – | 8,1 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d1261d070e0ef9b9ca262f376bb5f94108bbf43b/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 963 | 1,6 |
| 2 | Lindenthal ↔ Sülz | 908 | 1,2 |
| 3 | Altstadt/Süd ↔ Neustadt/Süd | 844 | 1,1 |
| 4 | Neustadt/Süd ↔ Sülz | 822 | 1,6 |
| 5 | Altstadt/Nord ↔ Neustadt/Nord | 809 | 1,1 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 665 | 1,1 |
| 7 | Ehrenfeld ↔ Lindenthal | 603 | 2,1 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 597 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 578 | 1,7 |
| 10 | Ehrenfeld ↔ Neustadt/Nord | 560 | 1,8 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `221904` | Adolf-Kober-Straße/Moses-Hess-Straße | 3,0 Tage |
| 2 | `221913` | (H) Buschfeldstr. | 3,0 Tage |
| 3 | `221880` | Klettenberg | 3,0 Tage |
| 4 | `221889` | Birkenweg (H) | 3,0 Tage |
| 5 | `221593` | Waldbadviertel 2 (R)  | 3,0 Tage |
| 6 | `221600` | (H) Buschfeldstr. | 3,0 Tage |
| 7 | `221566` | außerhalb Kölns | 3,0 Tage |
| 8 | `221917` | Rodenkirchenbad (R) | 3,0 Tage |
| 9 | `221969` | Poll | 3,0 Tage |
| 10 | `221972` | Bhf Stümpen - KVB | 3,0 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d1261d070e0ef9b9ca262f376bb5f94108bbf43b/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Di 15.12. | 1.050 | 1.632,3 | 11 | 2.435 | 92 |
| Mo 14.12. | 13.855 | 21.344,6 | 73 | 2.394 | 290 |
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
