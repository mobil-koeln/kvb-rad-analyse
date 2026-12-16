# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-16.%20Dezember%202026%2C%2011%3A35%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 16. Dezember 2026, 11:35 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.272-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.272"> <img src="https://img.shields.io/badge/Fahrten%20heute-4.394-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 4.394"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/189ab81d362e900d730159067b7800e8690b9cf7/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.272 |
| … davon an einer Station | 729 |
| … davon frei im Stadtgebiet abgestellt | 1.543 |
| … davon außerhalb der Kölner Stadtgrenze | 77 |
| Fahrten heute | 4.394 |
| Bewegte Räder heute | 1.508 |
| Gefahrene Strecke heute (Luftlinie) | 7.226,2 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.645 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,9 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,3 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 55.582 |
| Abrufe des Live-Feeds | 1.206 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/189ab81d362e900d730159067b7800e8690b9cf7/docs/images/top-raeder.svg" width="800"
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
| 1 | `224455` | 5 | 20,3 | 6,8 |
| 2 | `220824` | 9 | 19,5 | 4,7 |
| 3 | `221777` | 9 | 19,4 | 4,1 |
| 4 | `221730` | 14 | 19,2 | 2,7 |
| 5 | `224547` | 6 | 17,4 | 5,2 |
| 6 | `222116` | 8 | 17,3 | 3,7 |
| 7 | `223732` | 7 | 16,7 | 3,8 |
| 8 | `221477` | 8 | 16,7 | 5,0 |
| 9 | `223267` | 6 | 16,0 | 4,4 |
| 10 | `223517` | 6 | 15,9 | 4,5 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220042` | 39 | 79,6 | 5,1 |
| 2 | `220262` | 34 | 72,6 | 7,2 |
| 3 | `223990` | 40 | 71,7 | 4,8 |
| 4 | `223686` | 35 | 68,9 | 4,5 |
| 5 | `224302` | 32 | 67,8 | 6,0 |
| 6 | `222024` | 33 | 66,8 | 6,2 |
| 7 | `222100` | 48 | 65,3 | 4,7 |
| 8 | `224550` | 36 | 64,9 | 5,5 |
| 9 | `224120` | 40 | 64,4 | 4,1 |
| 10 | `223246` | 35 | 62,8 | 5,0 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 57 | 115,6 | 6,0 |
| 2 | `223924` | 61 | 101,3 | 5,3 |
| 3 | `222676` | 45 | 96,5 | 8,6 |
| 4 | `224120` | 58 | 95,3 | 5,0 |
| 5 | `224450` | 53 | 94,7 | 6,3 |
| 6 | `222641` | 52 | 94,5 | 6,5 |
| 7 | `224678` | 55 | 93,9 | 4,8 |
| 8 | `220042` | 49 | 93,4 | 5,1 |
| 9 | `224317` | 56 | 93,0 | 4,2 |
| 10 | `223990` | 56 | 92,4 | 4,8 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 57 | 115,6 | 6,0 |
| 2 | `223924` | 61 | 101,3 | 5,3 |
| 3 | `222676` | 45 | 96,5 | 8,6 |
| 4 | `224120` | 58 | 95,3 | 5,0 |
| 5 | `224450` | 53 | 94,7 | 6,3 |
| 6 | `222641` | 52 | 94,5 | 6,5 |
| 7 | `224678` | 55 | 93,9 | 4,8 |
| 8 | `220042` | 49 | 93,4 | 5,1 |
| 9 | `224317` | 56 | 93,0 | 4,2 |
| 10 | `223990` | 56 | 92,4 | 4,8 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/189ab81d362e900d730159067b7800e8690b9cf7/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/189ab81d362e900d730159067b7800e8690b9cf7/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/189ab81d362e900d730159067b7800e8690b9cf7/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Lindenthal | Lindenthal | 213 | 27,9 |
| 2 | Altstadt/Nord | Innenstadt | 141 | 57,1 |
| 3 | Mülheim | Mülheim | 130 | 18,2 |
| 4 | Deutz | Innenstadt | 110 | 20,7 |
| 5 | Müngersdorf | Lindenthal | 86 | 17,0 |
| 6 | Niehl | Nippes | 82 | 6,9 |
| 7 | Sülz | Lindenthal | 74 | 14,3 |
| 8 | Ossendorf | Ehrenfeld | 69 | 10,1 |
| 9 | Poll | Porz | 63 | 12,2 |
| 10 | Bickendorf | Ehrenfeld | 62 | 26,9 |
| 11 | Ehrenfeld | Ehrenfeld | 61 | 16,1 |
| 12 | Neustadt/Nord | Innenstadt | 60 | 17,3 |
| 13 | Neustadt/Süd | Innenstadt | 57 | 19,9 |
| 14 | Kalk | Kalk | 52 | 17,9 |
| 15 | Altstadt/Süd | Innenstadt | 50 | 21,6 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Lindenthal | 499 | 22,7 % | 12,0 |
| Innenstadt | 418 | 19,0 % | 25,5 |
| Mülheim | 281 | 12,8 % | 5,3 |
| Nippes | 247 | 11,3 % | 7,8 |
| Ehrenfeld | 245 | 11,2 % | 10,2 |
| Rodenkirchen | 182 | 8,3 % | 3,3 |
| Kalk | 176 | 8,0 % | 4,7 |
| Porz | 104 | 4,7 % | 1,3 |
| Chorweiler | 43 | 2,0 % | 0,6 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/189ab81d362e900d730159067b7800e8690b9cf7/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **08–09 Uhr** (976 Fahrten). Ø Strecke heute: **1.645 m** Luftlinie, Ø Geschwindigkeit: **8,9 km/h**.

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
| 06–07 Uhr | 294 | 209,3 | 1.442 | 1.468 | 9,4 | 6,7 |
| 07–08 Uhr | 887 | 478,5 | 1.662 | 1.641 | 9,4 | 8,7 |
| 08–09 Uhr | 976 | 600,0 | 1.674 | 1.670 | 8,7 | 7,7 |
| 09–10 Uhr | 845 | 610,2 | 1.716 | 1.618 | 9,0 | 7,9 |
| 10–11 Uhr | 606 | 483,8 | 1.608 | 1.527 | 8,7 | 7,2 |
| 11–12 Uhr | 264 | 626,2 | 1.256 | 1.567 | 9,3 | 7,3 |
| 12–13 Uhr | 0 | 728,2 | – | 1.528 | – | 7,1 |
| 13–14 Uhr | 0 | 893,5 | – | 1.528 | – | 7,1 |
| 14–15 Uhr | 0 | 779,2 | – | 1.635 | – | 7,4 |
| 15–16 Uhr | 0 | 888,2 | – | 1.615 | – | 6,4 |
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/189ab81d362e900d730159067b7800e8690b9cf7/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 1611 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 1517 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 1317 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 1267 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 1225 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 1011 | 1,1 |
| 7 | Ehrenfeld ↔ Lindenthal | 951 | 2,2 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 928 | 1,2 |
| 9 | Ehrenfeld ↔ Neustadt/Nord | 869 | 1,8 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 845 | 1,7 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `222821` | Niehl | 4,2 Tage |
| 2 | `222842` | (H) Auguste-Kowalski-Str. | 4,2 Tage |
| 3 | `222762` | (H) Humboldtstr | 4,2 Tage |
| 4 | `222706` | Breslauer Str./Benfleetstraße | 4,2 Tage |
| 5 | `222637` | Am Springborn (H) | 4,2 Tage |
| 6 | `222819` | Bhf Stümpen - KVB | 4,2 Tage |
| 7 | `222733` | Klinik Merheim | 4,2 Tage |
| 8 | `222736` | S Volkhovener Weg (R) | 4,2 Tage |
| 9 | `222695` | Neustadt/Nord | 4,2 Tage |
| 10 | `222891` | Bhf Stümpen - KVB | 4,2 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/189ab81d362e900d730159067b7800e8690b9cf7/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Mi 16.12. | 4.394 | 7.226,2 | 45 | 2.343 | 140 |
| Di 15.12. | 16.738 | 26.862,6 | 91 | 2.324 | 289 |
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
