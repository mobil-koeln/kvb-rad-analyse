# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-14.%20Dezember%202026%2C%2020%3A57%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 14. Dezember 2026, 20:57 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.372-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.372"> <img src="https://img.shields.io/badge/Fahrten%20heute-12.332-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 12.332"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/63a7120bdcee21861b76ff83de91247b8cb42405/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.372 |
| … davon an einer Station | 659 |
| … davon frei im Stadtgebiet abgestellt | 1.713 |
| … davon außerhalb der Kölner Stadtgrenze | 76 |
| Fahrten heute | 12.332 |
| Bewegte Räder heute | 1.834 |
| Gefahrene Strecke heute (Luftlinie) | 18.779,9 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.523 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,6 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,4 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 32.912 |
| Abrufe des Live-Feeds | 741 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/63a7120bdcee21861b76ff83de91247b8cb42405/docs/images/top-raeder.svg" width="800"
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
| 1 | `224872` | 13 | 35,8 | 7,2 |
| 2 | `224591` | 15 | 33,5 | 5,4 |
| 3 | `220972` | 15 | 33,2 | 5,7 |
| 4 | `223080` | 19 | 31,4 | 5,2 |
| 5 | `221515` | 15 | 31,3 | 4,4 |
| 6 | `221834` | 16 | 31,0 | 7,8 |
| 7 | `223877` | 15 | 30,4 | 5,1 |
| 8 | `223255` | 14 | 30,4 | 4,9 |
| 9 | `223990` | 13 | 30,1 | 4,8 |
| 10 | `222539` | 14 | 30,1 | 5,9 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224872` | 13 | 35,8 | 7,2 |
| 2 | `224591` | 15 | 33,5 | 5,4 |
| 3 | `220972` | 15 | 33,2 | 5,7 |
| 4 | `223080` | 19 | 31,4 | 5,2 |
| 5 | `221515` | 15 | 31,3 | 4,4 |
| 6 | `221834` | 16 | 31,0 | 7,8 |
| 7 | `223877` | 15 | 30,4 | 5,1 |
| 8 | `223255` | 14 | 30,4 | 4,9 |
| 9 | `223990` | 13 | 30,1 | 4,8 |
| 10 | `222539` | 14 | 30,1 | 5,9 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221515` | 40 | 74,6 | 4,4 |
| 2 | `223092` | 32 | 69,5 | 5,7 |
| 3 | `222720` | 39 | 68,9 | 4,5 |
| 4 | `224583` | 38 | 68,9 | 6,0 |
| 5 | `220198` | 29 | 68,6 | 7,5 |
| 6 | `222641` | 34 | 68,5 | 6,5 |
| 7 | `220155` | 46 | 67,4 | 5,1 |
| 8 | `224605` | 38 | 66,3 | 6,2 |
| 9 | `224302` | 33 | 65,8 | 5,0 |
| 10 | `223419` | 38 | 65,7 | 5,0 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221515` | 40 | 74,6 | 4,4 |
| 2 | `223092` | 32 | 69,5 | 5,7 |
| 3 | `222720` | 39 | 68,9 | 4,5 |
| 4 | `224583` | 38 | 68,9 | 6,0 |
| 5 | `220198` | 29 | 68,6 | 7,5 |
| 6 | `222641` | 34 | 68,5 | 6,5 |
| 7 | `220155` | 46 | 67,4 | 5,1 |
| 8 | `224605` | 38 | 66,3 | 6,2 |
| 9 | `224302` | 33 | 65,8 | 5,0 |
| 10 | `223419` | 38 | 65,7 | 5,0 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/63a7120bdcee21861b76ff83de91247b8cb42405/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/63a7120bdcee21861b76ff83de91247b8cb42405/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/63a7120bdcee21861b76ff83de91247b8cb42405/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 11 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Mülheim | Mülheim | 143 | 20,0 |
| 2 | Sülz | Lindenthal | 129 | 25,0 |
| 3 | Ehrenfeld | Ehrenfeld | 104 | 27,5 |
| 4 | Altstadt/Süd | Innenstadt | 94 | 40,6 |
| 5 | Neustadt/Süd | Innenstadt | 92 | 32,1 |
| 6 | Nippes | Nippes | 87 | 29,0 |
| 7 | Altstadt/Nord | Innenstadt | 85 | 34,4 |
| 8 | Deutz | Innenstadt | 84 | 15,8 |
| 9 | Niehl | Nippes | 77 | 6,4 |
| 10 | Müngersdorf | Lindenthal | 73 | 14,4 |
| 11 | Neustadt/Nord | Innenstadt | 72 | 20,8 |
| 12 | Ossendorf | Ehrenfeld | 71 | 10,4 |
| 13 | Zollstock | Rodenkirchen | 70 | 13,9 |
| 14 | Kalk | Kalk | 67 | 23,0 |
| 15 | Lindenthal | Lindenthal | 61 | 8,0 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 427 | 18,6 % | 26,0 |
| Lindenthal | 412 | 17,9 % | 9,9 |
| Ehrenfeld | 308 | 13,4 % | 12,8 |
| Nippes | 288 | 12,5 % | 9,1 |
| Mülheim | 287 | 12,5 % | 5,4 |
| Kalk | 229 | 10,0 % | 6,1 |
| Rodenkirchen | 196 | 8,5 % | 3,6 |
| Porz | 105 | 4,6 % | 1,3 |
| Chorweiler | 44 | 1,9 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/63a7120bdcee21861b76ff83de91247b8cb42405/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **17–18 Uhr** (1.116 Fahrten). Ø Strecke heute: **1.523 m** Luftlinie, Ø Geschwindigkeit: **7,6 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 2 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 101 | 503,0 | 1.698 | 1.983 | 5,0 | 7,6 |
| 01–02 Uhr | 63 | 392,0 | 2.311 | 1.934 | 5,2 | 8,7 |
| 02–03 Uhr | 42 | 223,0 | 1.789 | 1.831 | 3,4 | 7,3 |
| 03–04 Uhr | 37 | 185,0 | 1.572 | 1.899 | 9,5 | 8,2 |
| 04–05 Uhr | 40 | 116,0 | 1.958 | 1.802 | 5,5 | 7,3 |
| 05–06 Uhr | 98 | 91,0 | 1.600 | 1.630 | 6,5 | 3,2 |
| 06–07 Uhr | 258 | 55,0 | 1.432 | 1.467 | 7,3 | 3,2 |
| 07–08 Uhr | 844 | 70,5 | 1.616 | 1.620 | 8,4 | 8,9 |
| 08–09 Uhr | 954 | 214,0 | 1.678 | 1.529 | 7,8 | 7,4 |
| 09–10 Uhr | 837 | 372,0 | 1.655 | 1.578 | 7,7 | 8,5 |
| 10–11 Uhr | 511 | 441,0 | 1.477 | 1.517 | 8,0 | 7,3 |
| 11–12 Uhr | 750 | 478,5 | 1.475 | 1.608 | 7,8 | 7,6 |
| 12–13 Uhr | 811 | 657,5 | 1.440 | 1.657 | 7,4 | 7,5 |
| 13–14 Uhr | 920 | 788,5 | 1.364 | 1.704 | 7,1 | 6,8 |
| 14–15 Uhr | 630 | 769,0 | 1.274 | 1.884 | 7,3 | 7,5 |
| 15–16 Uhr | 888 | 721,5 | 1.524 | 1.647 | 7,7 | 6,8 |
| 16–17 Uhr | 1.032 | 744,5 | 1.530 | 1.591 | 7,5 | 7,7 |
| 17–18 Uhr | 1.116 | 868,0 | 1.566 | 1.963 | 7,5 | 7,1 |
| 18–19 Uhr | 948 | 807,0 | 1.494 | 1.664 | 7,8 | 7,7 |
| 19–20 Uhr | 915 | 728,0 | 1.553 | 1.579 | 8,0 | 6,6 |
| 20–21 Uhr | 537 | 589,0 | 1.435 | 1.557 | 8,8 | 7,8 |
| 21–22 Uhr | 0 | 495,0 | – | 1.456 | – | 6,4 |
| 22–23 Uhr | 0 | 418,5 | – | 1.640 | – | 7,7 |
| 23–24 Uhr | 0 | 345,0 | – | 1.696 | – | 7,8 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/63a7120bdcee21861b76ff83de91247b8cb42405/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 907 | 1,6 |
| 2 | Lindenthal ↔ Sülz | 850 | 1,2 |
| 3 | Altstadt/Süd ↔ Neustadt/Süd | 787 | 1,1 |
| 4 | Altstadt/Nord ↔ Neustadt/Nord | 780 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 752 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 599 | 1,1 |
| 7 | Altstadt/Nord ↔ Altstadt/Süd | 573 | 1,2 |
| 8 | Ehrenfeld ↔ Lindenthal | 555 | 2,1 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 548 | 1,7 |
| 10 | Ehrenfeld ↔ Neustadt/Nord | 516 | 1,8 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `220090` | Anna-Lindh-Str. | 2,6 Tage |
| 2 | `225041` | Feuerbachstraße/Böcklinstr | 2,6 Tage |
| 3 | `225106` | Urbach | 2,6 Tage |
| 4 | `221600` | (H) Buschfeldstr. | 2,6 Tage |
| 5 | `221604` | Rösrather Str./Gröppersgasse | 2,6 Tage |
| 6 | `221566` | außerhalb Kölns | 2,6 Tage |
| 7 | `225100` | Longerich (R) | 2,6 Tage |
| 8 | `220000` | außerhalb Kölns | 2,6 Tage |
| 9 | `225092` | Teufelsbergstraße/Kallbergstraße | 2,6 Tage |
| 10 | `225085` | Bergisch Gladbach S/Busbahnhof KVB | 2,6 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/63a7120bdcee21861b76ff83de91247b8cb42405/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Mo 14.12. | 12.332 | 18.779,9 | 70 | 2.396 | 254 |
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
