# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-16.%20Dezember%202026%2C%2017%3A26%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 16. Dezember 2026, 17:26 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.115-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.115"> <img src="https://img.shields.io/badge/Fahrten%20heute-10.648-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 10.648"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/835dc6d3d379d10ad0bab27ffce84cbed58e3fe7/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.115 |
| … davon an einer Station | 686 |
| … davon frei im Stadtgebiet abgestellt | 1.429 |
| … davon außerhalb der Kölner Stadtgrenze | 75 |
| Fahrten heute | 10.648 |
| Bewegte Räder heute | 1.805 |
| Gefahrene Strecke heute (Luftlinie) | 16.815,9 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.579 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,7 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,2 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 61.844 |
| Abrufe des Live-Feeds | 1.276 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/835dc6d3d379d10ad0bab27ffce84cbed58e3fe7/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Mi, 16. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224455` | 14 | 31,0 | 6,8 |
| 2 | `223870` | 12 | 28,6 | 4,6 |
| 3 | `224674` | 16 | 28,4 | 3,0 |
| 4 | `223766` | 18 | 28,4 | 3,6 |
| 5 | `222302` | 9 | 28,1 | 6,8 |
| 6 | `222200` | 15 | 27,7 | 4,9 |
| 7 | `224979` | 13 | 27,6 | 6,5 |
| 8 | `221839` | 15 | 27,2 | 3,4 |
| 9 | `223246` | 14 | 27,2 | 4,5 |
| 10 | `223797` | 15 | 26,6 | 3,8 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220042` | 42 | 81,3 | 5,1 |
| 2 | `223351` | 46 | 79,9 | 4,8 |
| 3 | `223990` | 45 | 79,2 | 4,8 |
| 4 | `222178` | 41 | 76,8 | 5,0 |
| 5 | `224302` | 37 | 76,0 | 6,0 |
| 6 | `224008` | 47 | 75,3 | 5,9 |
| 7 | `222091` | 42 | 75,2 | 8,8 |
| 8 | `220262` | 35 | 74,7 | 7,2 |
| 9 | `223246` | 40 | 74,6 | 5,0 |
| 10 | `223686` | 40 | 74,2 | 4,5 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 62 | 123,8 | 6,0 |
| 2 | `223924` | 67 | 106,5 | 5,3 |
| 3 | `222676` | 49 | 105,2 | 8,6 |
| 4 | `222740` | 66 | 103,6 | 4,3 |
| 5 | `223009` | 66 | 103,3 | 5,0 |
| 6 | `224678` | 61 | 102,0 | 4,8 |
| 7 | `224317` | 61 | 100,5 | 4,2 |
| 8 | `223990` | 61 | 99,9 | 4,8 |
| 9 | `224532` | 59 | 99,1 | 4,9 |
| 10 | `224098` | 61 | 98,7 | 4,9 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 62 | 123,8 | 6,0 |
| 2 | `223924` | 67 | 106,5 | 5,3 |
| 3 | `222676` | 49 | 105,2 | 8,6 |
| 4 | `222740` | 66 | 103,6 | 4,3 |
| 5 | `223009` | 66 | 103,3 | 5,0 |
| 6 | `224678` | 61 | 102,0 | 4,8 |
| 7 | `224317` | 61 | 100,5 | 4,2 |
| 8 | `223990` | 61 | 99,9 | 4,8 |
| 9 | `224532` | 59 | 99,1 | 4,9 |
| 10 | `224098` | 61 | 98,7 | 4,9 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/835dc6d3d379d10ad0bab27ffce84cbed58e3fe7/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/835dc6d3d379d10ad0bab27ffce84cbed58e3fe7/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/835dc6d3d379d10ad0bab27ffce84cbed58e3fe7/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 11 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 141 | 57,1 |
| 2 | Mülheim | Mülheim | 107 | 14,9 |
| 3 | Neustadt/Nord | Innenstadt | 94 | 27,2 |
| 4 | Ehrenfeld | Ehrenfeld | 91 | 24,0 |
| 5 | Deutz | Innenstadt | 90 | 17,0 |
| 6 | Sülz | Lindenthal | 82 | 15,9 |
| 7 | Neustadt/Süd | Innenstadt | 80 | 27,9 |
| 8 | Niehl | Nippes | 73 | 6,1 |
| 9 | Ossendorf | Ehrenfeld | 68 | 10,0 |
| 10 | Altstadt/Süd | Innenstadt | 65 | 28,1 |
| 11 | Kalk | Kalk | 63 | 21,7 |
| 12 | Poll | Porz | 59 | 11,4 |
| 13 | Bickendorf | Ehrenfeld | 57 | 24,7 |
| 14 | Lindenthal | Lindenthal | 55 | 7,2 |
| 15 | Müngersdorf | Lindenthal | 50 | 9,9 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 470 | 23,0 % | 28,6 |
| Lindenthal | 294 | 14,4 % | 7,1 |
| Ehrenfeld | 284 | 13,9 % | 11,8 |
| Mülheim | 253 | 12,4 % | 4,8 |
| Nippes | 239 | 11,7 % | 7,6 |
| Kalk | 196 | 9,6 % | 5,2 |
| Rodenkirchen | 162 | 7,9 % | 3,0 |
| Porz | 99 | 4,9 % | 1,3 |
| Chorweiler | 43 | 2,1 % | 0,6 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/835dc6d3d379d10ad0bab27ffce84cbed58e3fe7/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **16–17 Uhr** (1.305 Fahrten). Ø Strecke heute: **1.579 m** Luftlinie, Ø Geschwindigkeit: **7,7 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 4 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 178 | 247,7 | 1.583 | 1.856 | 7,6 | 7,3 |
| 01–02 Uhr | 104 | 177,3 | 1.868 | 1.952 | 11,0 | 8,1 |
| 02–03 Uhr | 57 | 104,0 | 2.105 | 1.915 | 6,1 | 6,6 |
| 03–04 Uhr | 42 | 85,3 | 1.975 | 1.928 | 7,7 | 8,6 |
| 04–05 Uhr | 49 | 69,0 | 2.080 | 1.881 | 10,5 | 6,1 |
| 05–06 Uhr | 92 | 97,3 | 1.699 | 1.601 | 7,9 | 5,2 |
| 06–07 Uhr | 295 | 209,3 | 1.438 | 1.468 | 8,0 | 6,7 |
| 07–08 Uhr | 890 | 478,5 | 1.665 | 1.641 | 8,5 | 8,7 |
| 08–09 Uhr | 983 | 600,0 | 1.685 | 1.670 | 7,4 | 7,7 |
| 09–10 Uhr | 851 | 610,2 | 1.721 | 1.618 | 7,8 | 7,9 |
| 10–11 Uhr | 613 | 483,8 | 1.612 | 1.527 | 7,7 | 7,2 |
| 11–12 Uhr | 782 | 626,2 | 1.510 | 1.567 | 7,6 | 7,3 |
| 12–13 Uhr | 902 | 728,2 | 1.520 | 1.528 | 7,1 | 7,1 |
| 13–14 Uhr | 1.024 | 893,5 | 1.495 | 1.528 | 7,1 | 7,1 |
| 14–15 Uhr | 981 | 779,2 | 1.535 | 1.635 | 7,5 | 7,4 |
| 15–16 Uhr | 1.161 | 888,5 | 1.548 | 1.615 | 7,4 | 6,2 |
| 16–17 Uhr | 1.305 | 960,0 | 1.585 | 1.582 | 8,1 | 6,9 |
| 17–18 Uhr | 339 | 1.079,5 | 1.207 | 1.747 | 8,9 | 7,0 |
| 18–19 Uhr | 0 | 993,2 | – | 1.623 | – | 7,2 |
| 19–20 Uhr | 0 | 872,5 | – | 1.570 | – | 6,8 |
| 20–21 Uhr | 0 | 687,8 | – | 1.578 | – | 7,1 |
| 21–22 Uhr | 0 | 583,2 | – | 1.578 | – | 6,8 |
| 22–23 Uhr | 0 | 470,0 | – | 1.669 | – | 7,4 |
| 23–24 Uhr | 0 | 322,0 | – | 1.663 | – | 7,0 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/835dc6d3d379d10ad0bab27ffce84cbed58e3fe7/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 1876 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 1752 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 1474 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 1423 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 1372 | 1,5 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 1084 | 1,1 |
| 7 | Ehrenfeld ↔ Lindenthal | 1070 | 2,2 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 1044 | 1,2 |
| 9 | Ehrenfeld ↔ Neustadt/Nord | 969 | 1,8 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 937 | 1,6 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `29852` | Bickendorf | 4,4 Tage |
| 2 | `220000` | außerhalb Kölns | 4,4 Tage |
| 3 | `223749` | Waldbadviertel 2 (R)  | 4,4 Tage |
| 4 | `223760` | Mülheim | 4,4 Tage |
| 5 | `220048` | (H) Widdersdorf | 4,4 Tage |
| 6 | `225092` | Teufelsbergstraße/Kallbergstraße | 4,4 Tage |
| 7 | `223736` | (H) Rheinbergstr. (R) | 4,4 Tage |
| 8 | `220066` | Niehl | 4,4 Tage |
| 9 | `224702` | Embergweg / Oderweg | 4,4 Tage |
| 10 | `224697` | Bensberger Marktweg / Penningsfelder Weg | 4,4 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/835dc6d3d379d10ad0bab27ffce84cbed58e3fe7/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Mi 16.12. | 10.648 | 16.815,9 | 69 | 2.295 | 210 |
| Di 15.12. | 16.746 | 26.878,9 | 91 | 2.324 | 289 |
| Mo 14.12. | 13.870 | 21.376,8 | 73 | 2.394 | 290 |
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
