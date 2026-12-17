# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-17.%20Dezember%202026%2C%2017%3A13%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 17. Dezember 2026, 17:13 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.155-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.155"> <img src="https://img.shields.io/badge/Fahrten%20heute-10.376-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 10.376"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/1375b57195e7dcad396a526c9f1df222ce8120e1/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.155 |
| … davon an einer Station | 669 |
| … davon frei im Stadtgebiet abgestellt | 1.486 |
| … davon außerhalb der Kölner Stadtgrenze | 76 |
| Fahrten heute | 10.376 |
| Bewegte Räder heute | 1.819 |
| Gefahrene Strecke heute (Luftlinie) | 16.061,7 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.548 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,8 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,1 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 78.519 |
| Abrufe des Live-Feeds | 1.565 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/1375b57195e7dcad396a526c9f1df222ce8120e1/docs/images/top-raeder.svg" width="800"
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
| 1 | `222465` | 15 | 34,1 | 5,2 |
| 2 | `221327` | 13 | 32,2 | 5,0 |
| 3 | `223333` | 12 | 31,2 | 4,6 |
| 4 | `220267` | 15 | 30,0 | 4,5 |
| 5 | `223751` | 14 | 29,9 | 6,5 |
| 6 | `221198` | 16 | 29,2 | 3,9 |
| 7 | `220249` | 8 | 28,9 | 10,2 |
| 8 | `222834` | 17 | 28,9 | 4,5 |
| 9 | `225056` | 11 | 28,7 | 5,4 |
| 10 | `222010` | 12 | 28,6 | 7,4 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222178` | 56 | 100,4 | 5,2 |
| 2 | `220387` | 56 | 99,3 | 7,4 |
| 3 | `223990` | 56 | 99,1 | 4,8 |
| 4 | `224302` | 47 | 98,9 | 6,0 |
| 5 | `222225` | 58 | 98,7 | 5,4 |
| 6 | `224678` | 58 | 98,7 | 4,8 |
| 7 | `224098` | 51 | 97,5 | 7,3 |
| 8 | `221993` | 54 | 96,5 | 5,7 |
| 9 | `222116` | 50 | 96,2 | 6,2 |
| 10 | `223469` | 54 | 95,4 | 5,5 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 72 | 146,7 | 6,0 |
| 2 | `224098` | 76 | 137,4 | 7,3 |
| 3 | `224678` | 80 | 131,6 | 4,8 |
| 4 | `222676` | 62 | 130,9 | 8,6 |
| 5 | `223924` | 78 | 125,6 | 5,3 |
| 6 | `222712` | 69 | 125,0 | 5,5 |
| 7 | `222096` | 67 | 120,5 | 7,3 |
| 8 | `223990` | 72 | 119,7 | 4,8 |
| 9 | `220080` | 75 | 119,4 | 5,5 |
| 10 | `224696` | 67 | 118,2 | 13,4 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 72 | 146,7 | 6,0 |
| 2 | `224098` | 76 | 137,4 | 7,3 |
| 3 | `224678` | 80 | 131,6 | 4,8 |
| 4 | `222676` | 62 | 130,9 | 8,6 |
| 5 | `223924` | 78 | 125,6 | 5,3 |
| 6 | `222712` | 69 | 125,0 | 5,5 |
| 7 | `222096` | 67 | 120,5 | 7,3 |
| 8 | `223990` | 72 | 119,7 | 4,8 |
| 9 | `220080` | 75 | 119,4 | 5,5 |
| 10 | `224696` | 67 | 118,2 | 13,4 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/1375b57195e7dcad396a526c9f1df222ce8120e1/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/1375b57195e7dcad396a526c9f1df222ce8120e1/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/1375b57195e7dcad396a526c9f1df222ce8120e1/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 11 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 142 | 57,5 |
| 2 | Mülheim | Mülheim | 136 | 19,0 |
| 3 | Sülz | Lindenthal | 105 | 20,4 |
| 4 | Ehrenfeld | Ehrenfeld | 84 | 22,2 |
| 5 | Ossendorf | Ehrenfeld | 79 | 11,6 |
| 6 | Deutz | Innenstadt | 77 | 14,5 |
| 7 | Neustadt/Nord | Innenstadt | 75 | 21,7 |
| 8 | Niehl | Nippes | 74 | 6,2 |
| 9 | Neustadt/Süd | Innenstadt | 73 | 25,5 |
| 10 | Bickendorf | Ehrenfeld | 66 | 28,6 |
| 11 | Lindenthal | Lindenthal | 65 | 8,5 |
| 12 | Nippes | Nippes | 61 | 20,3 |
| 13 | Altstadt/Süd | Innenstadt | 58 | 25,1 |
| 14 | Poll | Porz | 53 | 10,2 |
| 15 | Neuehrenfeld | Ehrenfeld | 53 | 20,9 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 425 | 20,4 % | 25,9 |
| Lindenthal | 324 | 15,6 % | 7,8 |
| Ehrenfeld | 303 | 14,6 % | 12,6 |
| Mülheim | 284 | 13,7 % | 5,4 |
| Nippes | 251 | 12,1 % | 8,0 |
| Kalk | 192 | 9,2 % | 5,1 |
| Rodenkirchen | 160 | 7,7 % | 2,9 |
| Porz | 97 | 4,7 % | 1,2 |
| Chorweiler | 44 | 2,1 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/1375b57195e7dcad396a526c9f1df222ce8120e1/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **15–16 Uhr** (1.240 Fahrten). Ø Strecke heute: **1.548 m** Luftlinie, Ø Geschwindigkeit: **7,8 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 5 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 218 | 230,2 | 1.741 | 1.803 | 9,8 | 7,3 |
| 01–02 Uhr | 119 | 159,0 | 1.953 | 1.939 | 6,7 | 8,4 |
| 02–03 Uhr | 82 | 92,2 | 2.210 | 1.944 | 6,8 | 6,5 |
| 03–04 Uhr | 60 | 74,5 | 2.048 | 1.935 | 9,7 | 8,4 |
| 04–05 Uhr | 74 | 64,0 | 1.869 | 1.919 | 4,9 | 6,7 |
| 05–06 Uhr | 98 | 96,0 | 1.593 | 1.625 | 3,8 | 5,7 |
| 06–07 Uhr | 307 | 230,8 | 1.558 | 1.459 | 7,3 | 7,1 |
| 07–08 Uhr | 808 | 561,0 | 1.494 | 1.648 | 8,2 | 8,4 |
| 08–09 Uhr | 956 | 677,0 | 1.666 | 1.674 | 8,6 | 7,3 |
| 09–10 Uhr | 901 | 658,6 | 1.627 | 1.645 | 8,5 | 7,7 |
| 10–11 Uhr | 597 | 509,6 | 1.590 | 1.547 | 7,4 | 7,4 |
| 11–12 Uhr | 780 | 657,8 | 1.451 | 1.554 | 7,3 | 7,2 |
| 12–13 Uhr | 820 | 763,0 | 1.449 | 1.526 | 6,9 | 7,1 |
| 13–14 Uhr | 1.025 | 920,2 | 1.407 | 1.522 | 7,6 | 6,8 |
| 14–15 Uhr | 1.010 | 820,2 | 1.469 | 1.612 | 7,5 | 7,3 |
| 15–16 Uhr | 1.240 | 945,0 | 1.573 | 1.600 | 7,9 | 6,2 |
| 16–17 Uhr | 1.229 | 1.035,4 | 1.567 | 1.591 | 8,7 | 6,9 |
| 17–18 Uhr | 52 | 1.171,0 | 683 | 1.732 | 9,6 | 6,6 |
| 18–19 Uhr | 0 | 1.072,8 | – | 1.621 | – | 6,9 |
| 19–20 Uhr | 0 | 926,0 | – | 1.575 | – | 6,6 |
| 20–21 Uhr | 0 | 729,0 | – | 1.565 | – | 6,5 |
| 21–22 Uhr | 0 | 605,2 | – | 1.595 | – | 6,9 |
| 22–23 Uhr | 0 | 490,6 | – | 1.690 | – | 7,3 |
| 23–24 Uhr | 0 | 328,8 | – | 1.632 | – | 6,7 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/1375b57195e7dcad396a526c9f1df222ce8120e1/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 2373 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 2234 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 1927 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 1805 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 1733 | 1,5 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 1368 | 1,1 |
| 7 | Ehrenfeld ↔ Lindenthal | 1341 | 2,2 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 1307 | 1,2 |
| 9 | Ehrenfeld ↔ Neustadt/Nord | 1231 | 1,8 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 1171 | 1,6 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `221687` | S Volkhovener Weg (R) | 5,4 Tage |
| 2 | `221505` | (H) Merkenich Mitte (R) | 5,4 Tage |
| 3 | `221814` | Bhf Stümpen - KVB | 5,4 Tage |
| 4 | `221817` | Rath/Heumar | 5,4 Tage |
| 5 | `224994` | Bhf Stümpen - KVB | 5,4 Tage |
| 6 | `224996` | Rodenkirchenbad (R) | 5,4 Tage |
| 7 | `224998` | außerhalb Kölns | 5,4 Tage |
| 8 | `220059` | Birkenweg (H) | 5,4 Tage |
| 9 | `220066` | Niehl | 5,4 Tage |
| 10 | `225010` | Klettenberg | 5,4 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/1375b57195e7dcad396a526c9f1df222ce8120e1/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Do 17.12. | 10.376 | 16.061,7 | 121 | 2.321 | 210 |
| Mi 16.12. | 16.944 | 27.255,1 | 77 | 2.275 | 289 |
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
