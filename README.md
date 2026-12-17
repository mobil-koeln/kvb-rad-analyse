# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-17.%20Dezember%202026%2C%2014%3A42%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 17. Dezember 2026, 14:42 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.262-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.262"> <img src="https://img.shields.io/badge/Fahrten%20heute-7.303-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 7.303"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/2fa2fd082d1d6671aef989bb9c9658a95462f3ad/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.262 |
| … davon an einer Station | 714 |
| … davon frei im Stadtgebiet abgestellt | 1.548 |
| … davon außerhalb der Kölner Stadtgrenze | 77 |
| Fahrten heute | 7.303 |
| Bewegte Räder heute | 1.700 |
| Gefahrene Strecke heute (Luftlinie) | 11.257,3 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.541 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,2 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,1 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 75.441 |
| Abrufe des Live-Feeds | 1.535 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/2fa2fd082d1d6671aef989bb9c9658a95462f3ad/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Do, 17. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221327` | 13 | 32,2 | 5,0 |
| 2 | `220267` | 13 | 29,4 | 4,5 |
| 3 | `223333` | 9 | 26,3 | 4,6 |
| 4 | `222834` | 15 | 25,8 | 4,5 |
| 5 | `222465` | 11 | 25,7 | 5,2 |
| 6 | `224097` | 12 | 25,4 | 5,3 |
| 7 | `223954` | 10 | 25,1 | 6,0 |
| 8 | `223151` | 12 | 24,1 | 4,4 |
| 9 | `221738` | 14 | 22,4 | 4,1 |
| 10 | `220857` | 12 | 22,1 | 3,4 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223990` | 55 | 96,8 | 4,8 |
| 2 | `222178` | 53 | 95,5 | 5,2 |
| 3 | `222225` | 57 | 94,9 | 5,4 |
| 4 | `224302` | 45 | 94,5 | 6,0 |
| 5 | `224678` | 56 | 94,3 | 4,8 |
| 6 | `223469` | 51 | 92,8 | 5,5 |
| 7 | `222128` | 49 | 92,3 | 6,4 |
| 8 | `220042` | 52 | 91,1 | 5,1 |
| 9 | `223351` | 53 | 91,1 | 4,8 |
| 10 | `220387` | 52 | 91,0 | 7,4 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 70 | 142,3 | 6,0 |
| 2 | `224678` | 78 | 127,2 | 4,8 |
| 3 | `223924` | 78 | 125,6 | 5,3 |
| 4 | `224098` | 72 | 123,4 | 7,3 |
| 5 | `222676` | 60 | 122,7 | 8,6 |
| 6 | `222096` | 66 | 119,8 | 7,3 |
| 7 | `222712` | 65 | 118,0 | 5,5 |
| 8 | `223990` | 71 | 117,4 | 4,8 |
| 9 | `220385` | 69 | 116,2 | 5,0 |
| 10 | `221054` | 64 | 116,2 | 5,2 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 70 | 142,3 | 6,0 |
| 2 | `224678` | 78 | 127,2 | 4,8 |
| 3 | `223924` | 78 | 125,6 | 5,3 |
| 4 | `224098` | 72 | 123,4 | 7,3 |
| 5 | `222676` | 60 | 122,7 | 8,6 |
| 6 | `222096` | 66 | 119,8 | 7,3 |
| 7 | `222712` | 65 | 118,0 | 5,5 |
| 8 | `223990` | 71 | 117,4 | 4,8 |
| 9 | `220385` | 69 | 116,2 | 5,0 |
| 10 | `221054` | 64 | 116,2 | 5,2 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/2fa2fd082d1d6671aef989bb9c9658a95462f3ad/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/2fa2fd082d1d6671aef989bb9c9658a95462f3ad/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/2fa2fd082d1d6671aef989bb9c9658a95462f3ad/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Lindenthal | Lindenthal | 162 | 21,2 |
| 2 | Altstadt/Nord | Innenstadt | 141 | 57,1 |
| 3 | Mülheim | Mülheim | 127 | 17,7 |
| 4 | Deutz | Innenstadt | 106 | 20,0 |
| 5 | Sülz | Lindenthal | 103 | 20,0 |
| 6 | Ehrenfeld | Ehrenfeld | 91 | 24,0 |
| 7 | Niehl | Nippes | 82 | 6,9 |
| 8 | Ossendorf | Ehrenfeld | 77 | 11,3 |
| 9 | Altstadt/Süd | Innenstadt | 75 | 32,4 |
| 10 | Neustadt/Süd | Innenstadt | 72 | 25,1 |
| 11 | Müngersdorf | Lindenthal | 61 | 12,0 |
| 12 | Bickendorf | Ehrenfeld | 61 | 26,4 |
| 13 | Poll | Porz | 59 | 11,4 |
| 14 | Kalk | Kalk | 50 | 17,2 |
| 15 | Neustadt/Nord | Innenstadt | 47 | 13,6 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Lindenthal | 458 | 21,0 % | 11,0 |
| Innenstadt | 441 | 20,2 % | 26,9 |
| Ehrenfeld | 283 | 13,0 % | 11,8 |
| Mülheim | 275 | 12,6 % | 5,2 |
| Nippes | 247 | 11,3 % | 7,8 |
| Kalk | 184 | 8,4 % | 4,9 |
| Rodenkirchen | 152 | 7,0 % | 2,8 |
| Porz | 101 | 4,6 % | 1,3 |
| Chorweiler | 44 | 2,0 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/2fa2fd082d1d6671aef989bb9c9658a95462f3ad/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **13–14 Uhr** (1.017 Fahrten). Ø Strecke heute: **1.541 m** Luftlinie, Ø Geschwindigkeit: **8,2 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 5 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 218 | 230,2 | 1.741 | 1.803 | 9,8 | 7,3 |
| 01–02 Uhr | 119 | 159,0 | 1.953 | 1.939 | 6,7 | 8,4 |
| 02–03 Uhr | 82 | 92,2 | 2.210 | 1.944 | 6,8 | 6,5 |
| 03–04 Uhr | 60 | 74,5 | 2.048 | 1.935 | 9,7 | 8,4 |
| 04–05 Uhr | 73 | 64,0 | 1.874 | 1.919 | 7,8 | 6,7 |
| 05–06 Uhr | 96 | 96,0 | 1.566 | 1.625 | 7,3 | 5,7 |
| 06–07 Uhr | 306 | 230,8 | 1.559 | 1.459 | 8,4 | 7,1 |
| 07–08 Uhr | 807 | 561,0 | 1.496 | 1.648 | 8,6 | 8,4 |
| 08–09 Uhr | 956 | 677,0 | 1.666 | 1.674 | 8,6 | 7,3 |
| 09–10 Uhr | 901 | 658,6 | 1.627 | 1.645 | 8,5 | 7,7 |
| 10–11 Uhr | 594 | 509,6 | 1.589 | 1.547 | 8,2 | 7,4 |
| 11–12 Uhr | 779 | 657,8 | 1.451 | 1.554 | 7,4 | 7,2 |
| 12–13 Uhr | 814 | 763,0 | 1.453 | 1.526 | 7,5 | 7,1 |
| 13–14 Uhr | 1.017 | 920,2 | 1.406 | 1.522 | 8,2 | 6,8 |
| 14–15 Uhr | 481 | 820,2 | 1.298 | 1.612 | 9,0 | 7,3 |
| 15–16 Uhr | 0 | 945,0 | – | 1.600 | – | 6,2 |
| 16–17 Uhr | 0 | 1.035,4 | – | 1.591 | – | 6,9 |
| 17–18 Uhr | 0 | 1.170,8 | – | 1.732 | – | 6,7 |
| 18–19 Uhr | 0 | 1.072,4 | – | 1.619 | – | 7,2 |
| 19–20 Uhr | 0 | 925,8 | – | 1.573 | – | 6,7 |
| 20–21 Uhr | 0 | 728,8 | – | 1.564 | – | 6,7 |
| 21–22 Uhr | 0 | 605,2 | – | 1.595 | – | 6,9 |
| 22–23 Uhr | 0 | 490,6 | – | 1.690 | – | 7,3 |
| 23–24 Uhr | 0 | 328,8 | – | 1.632 | – | 6,7 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/2fa2fd082d1d6671aef989bb9c9658a95462f3ad/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 2275 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 2138 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 1826 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 1724 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 1680 | 1,5 |
| 6 | Ehrenfeld ↔ Lindenthal | 1305 | 2,2 |
| 7 | Ehrenfeld ↔ Neuehrenfeld | 1305 | 1,1 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 1250 | 1,2 |
| 9 | Ehrenfeld ↔ Neustadt/Nord | 1184 | 1,8 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 1133 | 1,6 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `29852` | Bickendorf | 5,3 Tage |
| 2 | `223880` | (H) Auguste-Kowalski-Str. | 5,3 Tage |
| 3 | `220000` | außerhalb Kölns | 5,3 Tage |
| 4 | `221277` | Goffineweg   | 5,3 Tage |
| 5 | `223953` | Teufelsbergstraße/Kallbergstraße | 5,3 Tage |
| 6 | `220024` | Klinik Merheim | 5,3 Tage |
| 7 | `221245` | Teufelsbergstraße/Kallbergstraße | 5,3 Tage |
| 8 | `221213` | Westend - Clemens-Hastrich-Straße | 5,3 Tage |
| 9 | `224998` | außerhalb Kölns | 5,3 Tage |
| 10 | `223284` | Weidenpesch | 5,3 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/2fa2fd082d1d6671aef989bb9c9658a95462f3ad/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Do 17.12. | 7.303 | 11.257,3 | 108 | 2.341 | 180 |
| Mi 16.12. | 16.939 | 27.229,1 | 77 | 2.275 | 289 |
| Di 15.12. | 16.749 | 26.886,3 | 91 | 2.324 | 289 |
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
