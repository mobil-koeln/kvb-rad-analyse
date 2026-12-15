# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-15.%20Dezember%202026%2C%2013%3A33%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 15. Dezember 2026, 13:33 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.275-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.275"> <img src="https://img.shields.io/badge/Fahrten%20heute-5.966-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 5.966"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/30c16f9646513727a6a8b0cc0a0f347847c0f1ec/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.275 |
| … davon an einer Station | 749 |
| … davon frei im Stadtgebiet abgestellt | 1.526 |
| … davon außerhalb der Kölner Stadtgrenze | 78 |
| Fahrten heute | 5.966 |
| Bewegte Räder heute | 1.618 |
| Gefahrene Strecke heute (Luftlinie) | 9.488,4 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.590 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,7 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,4 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 40.413 |
| Abrufe des Live-Feeds | 940 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/30c16f9646513727a6a8b0cc0a0f347847c0f1ec/docs/images/top-raeder.svg" width="800"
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
| 1 | `222959` | 13 | 22,9 | 3,2 |
| 2 | `222740` | 13 | 21,8 | 4,1 |
| 3 | `220281` | 9 | 21,4 | 4,6 |
| 4 | `224897` | 8 | 20,8 | 6,4 |
| 5 | `221281` | 6 | 20,2 | 10,1 |
| 6 | `220206` | 7 | 19,8 | 4,1 |
| 7 | `223014` | 12 | 19,4 | 3,7 |
| 8 | `223124` | 7 | 19,2 | 4,6 |
| 9 | `221965` | 6 | 18,7 | 5,8 |
| 10 | `220556` | 10 | 18,7 | 3,8 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220206` | 25 | 48,6 | 4,4 |
| 2 | `221471` | 25 | 45,2 | 4,3 |
| 3 | `224591` | 21 | 43,8 | 5,4 |
| 4 | `224271` | 26 | 43,3 | 3,2 |
| 5 | `223388` | 23 | 43,0 | 3,8 |
| 6 | `223251` | 22 | 43,0 | 3,7 |
| 7 | `222128` | 21 | 42,9 | 6,4 |
| 8 | `220262` | 23 | 42,6 | 6,3 |
| 9 | `224714` | 24 | 40,8 | 4,3 |
| 10 | `224550` | 20 | 40,6 | 5,5 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 44 | 87,6 | 5,0 |
| 2 | `220124` | 45 | 83,1 | 5,0 |
| 3 | `221471` | 46 | 78,4 | 4,3 |
| 4 | `221515` | 42 | 78,1 | 4,4 |
| 5 | `220155` | 54 | 76,7 | 5,1 |
| 6 | `220198` | 35 | 76,3 | 7,5 |
| 7 | `220319` | 47 | 75,4 | 5,9 |
| 8 | `221810` | 45 | 73,3 | 4,3 |
| 9 | `221425` | 41 | 73,2 | 3,5 |
| 10 | `222288` | 33 | 72,8 | 6,6 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 44 | 87,6 | 5,0 |
| 2 | `220124` | 45 | 83,1 | 5,0 |
| 3 | `221471` | 46 | 78,4 | 4,3 |
| 4 | `221515` | 42 | 78,1 | 4,4 |
| 5 | `220155` | 54 | 76,7 | 5,1 |
| 6 | `220198` | 35 | 76,3 | 7,5 |
| 7 | `220319` | 47 | 75,4 | 5,9 |
| 8 | `221810` | 45 | 73,3 | 4,3 |
| 9 | `221425` | 41 | 73,2 | 3,5 |
| 10 | `222288` | 33 | 72,8 | 6,6 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/30c16f9646513727a6a8b0cc0a0f347847c0f1ec/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/30c16f9646513727a6a8b0cc0a0f347847c0f1ec/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/30c16f9646513727a6a8b0cc0a0f347847c0f1ec/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Lindenthal | Lindenthal | 234 | 30,6 |
| 2 | Altstadt/Nord | Innenstadt | 154 | 62,4 |
| 3 | Mülheim | Mülheim | 136 | 19,0 |
| 4 | Müngersdorf | Lindenthal | 111 | 21,9 |
| 5 | Deutz | Innenstadt | 108 | 20,4 |
| 6 | Niehl | Nippes | 93 | 7,8 |
| 7 | Sülz | Lindenthal | 75 | 14,5 |
| 8 | Poll | Porz | 70 | 13,5 |
| 9 | Neustadt/Nord | Innenstadt | 64 | 18,5 |
| 10 | Ossendorf | Ehrenfeld | 62 | 9,1 |
| 11 | Kalk | Kalk | 59 | 20,3 |
| 12 | Altstadt/Süd | Innenstadt | 54 | 23,3 |
| 13 | Neustadt/Süd | Innenstadt | 54 | 18,9 |
| 14 | Bickendorf | Ehrenfeld | 50 | 21,7 |
| 15 | Ehrenfeld | Ehrenfeld | 50 | 13,2 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Lindenthal | 529 | 24,1 % | 12,7 |
| Innenstadt | 434 | 19,8 % | 26,5 |
| Mülheim | 272 | 12,4 % | 5,2 |
| Nippes | 244 | 11,1 % | 7,7 |
| Ehrenfeld | 216 | 9,8 % | 9,0 |
| Kalk | 180 | 8,2 % | 4,8 |
| Rodenkirchen | 162 | 7,4 % | 3,0 |
| Porz | 115 | 5,2 % | 1,5 |
| Chorweiler | 45 | 2,0 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/30c16f9646513727a6a8b0cc0a0f347847c0f1ec/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **08–09 Uhr** (1.015 Fahrten). Ø Strecke heute: **1.590 m** Luftlinie, Ø Geschwindigkeit: **8,7 km/h**.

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
| 07–08 Uhr | 928 | 328,3 | 1.666 | 1.617 | 9,3 | 8,5 |
| 08–09 Uhr | 1.015 | 460,7 | 1.723 | 1.632 | 8,7 | 7,7 |
| 09–10 Uhr | 856 | 527,0 | 1.609 | 1.619 | 9,1 | 8,0 |
| 10–11 Uhr | 539 | 464,3 | 1.592 | 1.502 | 8,6 | 7,6 |
| 11–12 Uhr | 794 | 569,3 | 1.606 | 1.549 | 8,0 | 7,4 |
| 12–13 Uhr | 774 | 709,3 | 1.399 | 1.574 | 8,0 | 7,0 |
| 13–14 Uhr | 296 | 832,3 | 1.094 | 1.578 | 8,6 | 6,9 |
| 14–15 Uhr | 0 | 723,0 | – | 1.707 | – | 7,2 |
| 15–16 Uhr | 0 | 778,7 | – | 1.601 | – | 6,2 |
| 16–17 Uhr | 0 | 841,0 | – | 1.566 | – | 7,1 |
| 17–18 Uhr | 0 | 952,0 | – | 1.808 | – | 6,8 |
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/30c16f9646513727a6a8b0cc0a0f347847c0f1ec/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 1159 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 1095 | 1,2 |
| 3 | Altstadt/Süd ↔ Neustadt/Süd | 941 | 1,1 |
| 4 | Altstadt/Nord ↔ Neustadt/Nord | 931 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 893 | 1,5 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 730 | 1,1 |
| 7 | Ehrenfeld ↔ Lindenthal | 694 | 2,1 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 668 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 624 | 1,7 |
| 10 | Ehrenfeld ↔ Neustadt/Nord | 615 | 1,8 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `220028` | Aldi Flittard | 3,3 Tage |
| 2 | `220025` | Kalk | 3,3 Tage |
| 3 | `29852` | Bickendorf | 3,3 Tage |
| 4 | `220024` | Klinik Merheim | 3,3 Tage |
| 5 | `225058` | Mülheim | 3,3 Tage |
| 6 | `220035` | Rösrather Str./Gröppersgasse | 3,3 Tage |
| 7 | `220033` | außerhalb Kölns | 3,3 Tage |
| 8 | `222983` | Teufelsbergstraße/Kallbergstraße | 3,3 Tage |
| 9 | `222733` | Klinik Merheim | 3,3 Tage |
| 10 | `222736` | S Volkhovener Weg (R) | 3,3 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/30c16f9646513727a6a8b0cc0a0f347847c0f1ec/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Di 15.12. | 5.966 | 9.488,4 | 33 | 2.389 | 163 |
| Mo 14.12. | 13.867 | 21.370,6 | 73 | 2.394 | 290 |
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
