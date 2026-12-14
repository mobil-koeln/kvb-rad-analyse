# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-14.%20Dezember%202026%2C%2010%3A31%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 14. Dezember 2026, 10:31 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.403-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.403"> <img src="https://img.shields.io/badge/Fahrten%20heute-3.425-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 3.425"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/07932ce5818dc72acd0b3624528123086b25b67f/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.403 |
| … davon an einer Station | 715 |
| … davon frei im Stadtgebiet abgestellt | 1.688 |
| … davon außerhalb der Kölner Stadtgrenze | 83 |
| Fahrten heute | 3.425 |
| Bewegte Räder heute | 1.419 |
| Gefahrene Strecke heute (Luftlinie) | 5.556,0 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.622 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 9,2 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,5 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 24.004 |
| Abrufe des Live-Feeds | 615 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/07932ce5818dc72acd0b3624528123086b25b67f/docs/images/top-raeder.svg" width="800"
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
| 1 | `222128` | 6 | 16,7 | 6,4 |
| 2 | `224088` | 6 | 15,2 | 4,0 |
| 3 | `225023` | 8 | 14,9 | 6,0 |
| 4 | `222481` | 5 | 14,4 | 4,6 |
| 5 | `223092` | 6 | 14,3 | 4,4 |
| 6 | `224758` | 5 | 13,9 | 5,3 |
| 7 | `220023` | 6 | 13,7 | 4,6 |
| 8 | `223258` | 4 | 13,5 | 7,8 |
| 9 | `220235` | 6 | 13,2 | 2,9 |
| 10 | `224613` | 3 | 13,2 | 6,0 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222128` | 6 | 16,7 | 6,4 |
| 2 | `224088` | 6 | 15,2 | 4,0 |
| 3 | `225023` | 8 | 14,9 | 6,0 |
| 4 | `222481` | 5 | 14,4 | 4,6 |
| 5 | `223092` | 6 | 14,3 | 4,4 |
| 6 | `224758` | 5 | 13,9 | 5,3 |
| 7 | `220023` | 6 | 13,7 | 4,6 |
| 8 | `223258` | 4 | 13,5 | 7,8 |
| 9 | `220235` | 6 | 13,2 | 2,9 |
| 10 | `224613` | 3 | 13,2 | 6,0 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223092` | 31 | 63,8 | 5,0 |
| 2 | `222641` | 24 | 59,9 | 6,5 |
| 3 | `220198` | 21 | 56,4 | 7,5 |
| 4 | `224325` | 26 | 56,4 | 5,8 |
| 5 | `220124` | 29 | 55,7 | 5,0 |
| 6 | `223419` | 32 | 54,1 | 4,1 |
| 7 | `221926` | 27 | 53,2 | 6,6 |
| 8 | `222017` | 28 | 52,1 | 6,5 |
| 9 | `221642` | 27 | 51,2 | 6,0 |
| 10 | `221515` | 27 | 51,1 | 4,4 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223092` | 31 | 63,8 | 5,0 |
| 2 | `222641` | 24 | 59,9 | 6,5 |
| 3 | `220198` | 21 | 56,4 | 7,5 |
| 4 | `224325` | 26 | 56,4 | 5,8 |
| 5 | `220124` | 29 | 55,7 | 5,0 |
| 6 | `223419` | 32 | 54,1 | 4,1 |
| 7 | `221926` | 27 | 53,2 | 6,6 |
| 8 | `222017` | 28 | 52,1 | 6,5 |
| 9 | `221642` | 27 | 51,2 | 6,0 |
| 10 | `221515` | 27 | 51,1 | 4,4 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/07932ce5818dc72acd0b3624528123086b25b67f/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/07932ce5818dc72acd0b3624528123086b25b67f/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/07932ce5818dc72acd0b3624528123086b25b67f/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 9 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Lindenthal | Lindenthal | 248 | 32,5 |
| 2 | Mülheim | Mülheim | 153 | 21,4 |
| 3 | Altstadt/Nord | Innenstadt | 142 | 57,5 |
| 4 | Deutz | Innenstadt | 119 | 22,4 |
| 5 | Bickendorf | Ehrenfeld | 88 | 38,1 |
| 6 | Altstadt/Süd | Innenstadt | 85 | 36,7 |
| 7 | Niehl | Nippes | 84 | 7,0 |
| 8 | Sülz | Lindenthal | 82 | 15,9 |
| 9 | Müngersdorf | Lindenthal | 70 | 13,8 |
| 10 | Ossendorf | Ehrenfeld | 67 | 9,8 |
| 11 | Nippes | Nippes | 65 | 21,7 |
| 12 | Kalk | Kalk | 64 | 22,0 |
| 13 | Neustadt/Nord | Innenstadt | 62 | 17,9 |
| 14 | Neustadt/Süd | Innenstadt | 60 | 21,0 |
| 15 | Poll | Porz | 51 | 9,9 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Lindenthal | 512 | 22,1 % | 12,3 |
| Innenstadt | 468 | 20,2 % | 28,5 |
| Mülheim | 293 | 12,6 % | 5,6 |
| Nippes | 270 | 11,6 % | 8,6 |
| Ehrenfeld | 244 | 10,5 % | 10,1 |
| Kalk | 196 | 8,4 % | 5,2 |
| Rodenkirchen | 184 | 7,9 % | 3,4 |
| Porz | 100 | 4,3 % | 1,3 |
| Chorweiler | 53 | 2,3 % | 0,8 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/07932ce5818dc72acd0b3624528123086b25b67f/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **08–09 Uhr** (950 Fahrten). Ø Strecke heute: **1.622 m** Luftlinie, Ø Geschwindigkeit: **9,2 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 2 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 100 | 503,0 | 1.714 | 1.983 | 9,2 | 7,6 |
| 01–02 Uhr | 62 | 392,0 | 2.322 | 1.934 | 10,8 | 8,7 |
| 02–03 Uhr | 41 | 223,0 | 1.787 | 1.831 | 7,7 | 7,3 |
| 03–04 Uhr | 37 | 185,0 | 1.572 | 1.899 | 9,5 | 8,2 |
| 04–05 Uhr | 39 | 116,0 | 2.006 | 1.802 | 10,2 | 7,3 |
| 05–06 Uhr | 97 | 91,0 | 1.603 | 1.630 | 10,2 | 3,2 |
| 06–07 Uhr | 257 | 55,0 | 1.381 | 1.467 | 8,8 | 3,2 |
| 07–08 Uhr | 842 | 70,5 | 1.618 | 1.620 | 9,3 | 8,9 |
| 08–09 Uhr | 950 | 214,0 | 1.676 | 1.529 | 9,3 | 7,4 |
| 09–10 Uhr | 820 | 372,0 | 1.656 | 1.578 | 9,2 | 8,5 |
| 10–11 Uhr | 180 | 441,0 | 1.157 | 1.517 | 8,6 | 7,3 |
| 11–12 Uhr | 0 | 478,5 | – | 1.608 | – | 7,6 |
| 12–13 Uhr | 0 | 657,5 | – | 1.657 | – | 7,5 |
| 13–14 Uhr | 0 | 788,5 | – | 1.704 | – | 6,8 |
| 14–15 Uhr | 0 | 769,0 | – | 1.884 | – | 7,5 |
| 15–16 Uhr | 0 | 721,0 | – | 1.646 | – | 7,3 |
| 16–17 Uhr | 0 | 744,5 | – | 1.591 | – | 7,7 |
| 17–18 Uhr | 0 | 868,0 | – | 1.963 | – | 7,1 |
| 18–19 Uhr | 0 | 807,0 | – | 1.664 | – | 7,7 |
| 19–20 Uhr | 0 | 728,0 | – | 1.579 | – | 6,6 |
| 20–21 Uhr | 0 | 589,0 | – | 1.557 | – | 7,8 |
| 21–22 Uhr | 0 | 495,0 | – | 1.456 | – | 6,4 |
| 22–23 Uhr | 0 | 418,5 | – | 1.640 | – | 7,7 |
| 23–24 Uhr | 0 | 345,0 | – | 1.696 | – | 7,8 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/07932ce5818dc72acd0b3624528123086b25b67f/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Altstadt/Süd ↔ Neustadt/Süd | 581 | 1,1 |
| 2 | Lindenthal ↔ Neustadt/Süd | 570 | 1,6 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 554 | 1,2 |
| 4 | Neustadt/Süd ↔ Sülz | 549 | 1,6 |
| 5 | Lindenthal ↔ Sülz | 528 | 1,2 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 478 | 1,1 |
| 7 | Neustadt/Nord ↔ Neustadt/Süd | 418 | 1,7 |
| 8 | Ehrenfeld ↔ Neustadt/Nord | 413 | 1,8 |
| 9 | Altstadt/Nord ↔ Altstadt/Süd | 385 | 1,2 |
| 10 | Ehrenfeld ↔ Lindenthal | 381 | 2,2 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `220000` | außerhalb Kölns | 2,1 Tage |
| 2 | `29852` | Bickendorf | 2,1 Tage |
| 3 | `223907` | Waldbadviertel 3 (R) | 2,1 Tage |
| 4 | `223908` | Gremberghoven | 2,1 Tage |
| 5 | `223929` | Hst. Heinrich-Lübke-Ufer (R) | 2,1 Tage |
| 6 | `220047` | Longericher Str/Hansenstraße | 2,1 Tage |
| 7 | `220048` | (H) Widdersdorf | 2,1 Tage |
| 8 | `220052` | Longericher Str/Hansenstraße | 2,1 Tage |
| 9 | `220059` | Birkenweg (H) | 2,1 Tage |
| 10 | `220024` | Klinik Merheim | 2,1 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/07932ce5818dc72acd0b3624528123086b25b67f/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Mo 14.12. | 3.425 | 5.556,0 | 20 | 2.464 | 128 |
| So 13.12. | 9.535 | 16.135,6 | 49 | 2.427 | 288 |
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
