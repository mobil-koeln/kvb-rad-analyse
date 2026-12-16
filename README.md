# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-16.%20Dezember%202026%2C%2009%3A00%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 16. Dezember 2026, 09:00 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.262-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.262"> <img src="https://img.shields.io/badge/Fahrten%20heute-2.518-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 2.518"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/5f571b58426896f928358b8d2a65bab692857295/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.262 |
| … davon an einer Station | 717 |
| … davon frei im Stadtgebiet abgestellt | 1.545 |
| … davon außerhalb der Kölner Stadtgrenze | 76 |
| Fahrten heute | 2.518 |
| Bewegte Räder heute | 1.232 |
| Gefahrene Strecke heute (Luftlinie) | 4.068,1 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.616 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 9,4 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,3 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 53.704 |
| Abrufe des Live-Feeds | 1.175 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/5f571b58426896f928358b8d2a65bab692857295/docs/images/top-raeder.svg" width="800"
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
| 1 | `224547` | 6 | 17,4 | 5,2 |
| 2 | `224455` | 3 | 14,1 | 6,8 |
| 3 | `223732` | 5 | 13,8 | 3,8 |
| 4 | `224283` | 4 | 12,8 | 4,7 |
| 5 | `223797` | 6 | 12,4 | 2,9 |
| 6 | `224956` | 7 | 12,4 | 3,8 |
| 7 | `224483` | 7 | 11,9 | 2,9 |
| 8 | `224474` | 8 | 11,5 | 2,2 |
| 9 | `220632` | 4 | 11,5 | 5,5 |
| 10 | `223808` | 6 | 11,3 | 3,1 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220042` | 39 | 79,6 | 5,1 |
| 2 | `220262` | 33 | 71,3 | 7,2 |
| 3 | `223990` | 36 | 66,3 | 4,8 |
| 4 | `223686` | 33 | 65,7 | 4,5 |
| 5 | `222100` | 47 | 65,0 | 4,7 |
| 6 | `223924` | 37 | 62,8 | 5,3 |
| 7 | `220206` | 37 | 62,5 | 4,4 |
| 8 | `224550` | 34 | 62,5 | 5,5 |
| 9 | `223351` | 34 | 61,9 | 4,8 |
| 10 | `224302` | 29 | 61,9 | 6,0 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 54 | 109,6 | 6,0 |
| 2 | `223924` | 61 | 101,3 | 5,3 |
| 3 | `222641` | 52 | 94,5 | 6,5 |
| 4 | `220042` | 49 | 93,4 | 5,1 |
| 5 | `224450` | 51 | 92,6 | 6,3 |
| 6 | `224120` | 56 | 92,3 | 5,0 |
| 7 | `224678` | 53 | 91,7 | 4,8 |
| 8 | `222100` | 67 | 91,6 | 4,7 |
| 9 | `222676` | 43 | 91,1 | 8,6 |
| 10 | `223009` | 59 | 90,5 | 5,0 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 54 | 109,6 | 6,0 |
| 2 | `223924` | 61 | 101,3 | 5,3 |
| 3 | `222641` | 52 | 94,5 | 6,5 |
| 4 | `220042` | 49 | 93,4 | 5,1 |
| 5 | `224450` | 51 | 92,6 | 6,3 |
| 6 | `224120` | 56 | 92,3 | 5,0 |
| 7 | `224678` | 53 | 91,7 | 4,8 |
| 8 | `222100` | 67 | 91,6 | 4,7 |
| 9 | `222676` | 43 | 91,1 | 8,6 |
| 10 | `223009` | 59 | 90,5 | 5,0 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/5f571b58426896f928358b8d2a65bab692857295/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/5f571b58426896f928358b8d2a65bab692857295/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/5f571b58426896f928358b8d2a65bab692857295/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Mülheim | Mülheim | 129 | 18,0 |
| 2 | Lindenthal | Lindenthal | 114 | 14,9 |
| 3 | Altstadt/Nord | Innenstadt | 108 | 43,8 |
| 4 | Deutz | Innenstadt | 92 | 17,4 |
| 5 | Niehl | Nippes | 90 | 7,5 |
| 6 | Müngersdorf | Lindenthal | 89 | 17,6 |
| 7 | Sülz | Lindenthal | 82 | 15,9 |
| 8 | Ehrenfeld | Ehrenfeld | 78 | 20,6 |
| 9 | Zollstock | Rodenkirchen | 71 | 14,1 |
| 10 | Ossendorf | Ehrenfeld | 71 | 10,4 |
| 11 | Poll | Porz | 65 | 12,6 |
| 12 | Neustadt/Nord | Innenstadt | 65 | 18,8 |
| 13 | Nippes | Nippes | 61 | 20,3 |
| 14 | Altstadt/Süd | Innenstadt | 55 | 23,8 |
| 15 | Bickendorf | Ehrenfeld | 54 | 23,4 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Lindenthal | 411 | 18,8 % | 9,9 |
| Innenstadt | 365 | 16,7 % | 22,2 |
| Mülheim | 279 | 12,8 % | 5,3 |
| Ehrenfeld | 277 | 12,7 % | 11,5 |
| Nippes | 273 | 12,5 % | 8,7 |
| Rodenkirchen | 238 | 10,9 % | 4,4 |
| Kalk | 195 | 8,9 % | 5,2 |
| Porz | 105 | 4,8 % | 1,3 |
| Chorweiler | 43 | 2,0 % | 0,6 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/5f571b58426896f928358b8d2a65bab692857295/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **07–08 Uhr** (886 Fahrten). Ø Strecke heute: **1.616 m** Luftlinie, Ø Geschwindigkeit: **9,4 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 4 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 178 | 247,7 | 1.583 | 1.856 | 7,6 | 7,3 |
| 01–02 Uhr | 104 | 177,3 | 1.868 | 1.952 | 11,0 | 8,1 |
| 02–03 Uhr | 56 | 104,0 | 2.126 | 1.915 | 10,1 | 6,6 |
| 03–04 Uhr | 42 | 85,3 | 1.975 | 1.928 | 7,7 | 8,6 |
| 04–05 Uhr | 49 | 69,0 | 2.080 | 1.881 | 10,5 | 6,1 |
| 05–06 Uhr | 92 | 97,3 | 1.699 | 1.601 | 7,9 | 5,2 |
| 06–07 Uhr | 293 | 209,3 | 1.437 | 1.468 | 9,8 | 6,7 |
| 07–08 Uhr | 886 | 478,5 | 1.664 | 1.641 | 9,6 | 8,7 |
| 08–09 Uhr | 818 | 600,0 | 1.512 | 1.670 | 9,6 | 7,7 |
| 09–10 Uhr | 0 | 610,2 | – | 1.618 | – | 7,9 |
| 10–11 Uhr | 0 | 483,5 | – | 1.527 | – | 7,7 |
| 11–12 Uhr | 0 | 626,2 | – | 1.567 | – | 7,3 |
| 12–13 Uhr | 0 | 728,2 | – | 1.528 | – | 7,1 |
| 13–14 Uhr | 0 | 893,5 | – | 1.528 | – | 7,1 |
| 14–15 Uhr | 0 | 779,2 | – | 1.635 | – | 7,4 |
| 15–16 Uhr | 0 | 888,0 | – | 1.615 | – | 6,5 |
| 16–17 Uhr | 0 | 959,8 | – | 1.583 | – | 7,0 |
| 17–18 Uhr | 0 | 1.079,5 | – | 1.747 | – | 7,0 |
| 18–19 Uhr | 0 | 993,2 | – | 1.623 | – | 7,2 |
| 19–20 Uhr | 0 | 872,5 | – | 1.570 | – | 6,8 |
| 20–21 Uhr | 0 | 687,2 | – | 1.578 | – | 7,6 |
| 21–22 Uhr | 0 | 583,2 | – | 1.578 | – | 6,8 |
| 22–23 Uhr | 0 | 469,8 | – | 1.669 | – | 7,7 |
| 23–24 Uhr | 0 | 321,2 | – | 1.663 | – | 8,3 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/5f571b58426896f928358b8d2a65bab692857295/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 1553 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 1424 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 1286 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 1232 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 1194 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 990 | 1,1 |
| 7 | Ehrenfeld ↔ Lindenthal | 901 | 2,2 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 889 | 1,2 |
| 9 | Ehrenfeld ↔ Neustadt/Nord | 845 | 1,8 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 823 | 1,7 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225092` | Teufelsbergstraße/Kallbergstraße | 4,1 Tage |
| 2 | `224298` | Weidenpesch | 4,1 Tage |
| 3 | `224300` | (H) Auguste-Kowalski-Str. | 4,1 Tage |
| 4 | `224301` | Linnicher Straße  | 4,1 Tage |
| 5 | `220996` | (H) Humboldtstr | 4,1 Tage |
| 6 | `221024` | Merkenich | 4,1 Tage |
| 7 | `221028` | Bensberger Marktweg / Penningsfelder Weg | 4,1 Tage |
| 8 | `221213` | Westend - Clemens-Hastrich-Straße | 4,1 Tage |
| 9 | `221277` | Goffineweg   | 4,1 Tage |
| 10 | `221113` | Altstadt/Nord | 4,1 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/5f571b58426896f928358b8d2a65bab692857295/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Mi 16.12. | 2.518 | 4.068,1 | 35 | 2.361 | 109 |
| Di 15.12. | 16.736 | 26.860,1 | 91 | 2.324 | 289 |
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
