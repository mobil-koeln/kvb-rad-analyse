# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-16.%20Dezember%202026%2C%2014%3A25%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 16. Dezember 2026, 14:25 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.249-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.249"> <img src="https://img.shields.io/badge/Fahrten%20heute-7.067-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 7.067"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d20ee67cbabd379c0bce6354c1269427d5030bd4/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.249 |
| … davon an einer Station | 719 |
| … davon frei im Stadtgebiet abgestellt | 1.530 |
| … davon außerhalb der Kölner Stadtgrenze | 78 |
| Fahrten heute | 7.067 |
| Bewegte Räder heute | 1.651 |
| Gefahrene Strecke heute (Luftlinie) | 11.242,8 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.591 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,2 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,3 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 58.256 |
| Abrufe des Live-Feeds | 1.240 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d20ee67cbabd379c0bce6354c1269427d5030bd4/docs/images/top-raeder.svg" width="800"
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
| 1 | `224674` | 14 | 25,4 | 3,0 |
| 2 | `223246` | 12 | 23,8 | 4,5 |
| 3 | `220824` | 11 | 23,5 | 4,7 |
| 4 | `221839` | 13 | 23,5 | 3,4 |
| 5 | `224455` | 9 | 23,4 | 6,8 |
| 6 | `224956` | 15 | 23,1 | 4,1 |
| 7 | `223797` | 11 | 22,3 | 3,8 |
| 8 | `221730` | 16 | 21,7 | 2,7 |
| 9 | `221777` | 11 | 21,6 | 4,1 |
| 10 | `225064` | 11 | 20,8 | 4,2 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220042` | 42 | 81,3 | 5,1 |
| 2 | `223990` | 44 | 78,1 | 4,8 |
| 3 | `220262` | 35 | 74,7 | 7,2 |
| 4 | `223351` | 42 | 74,3 | 4,8 |
| 5 | `223246` | 38 | 71,2 | 5,0 |
| 6 | `224302` | 34 | 70,4 | 6,0 |
| 7 | `223686` | 36 | 69,7 | 4,5 |
| 8 | `222178` | 34 | 68,7 | 5,0 |
| 9 | `224943` | 37 | 67,9 | 4,2 |
| 10 | `224956` | 41 | 67,8 | 4,7 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 59 | 118,2 | 6,0 |
| 2 | `223924` | 65 | 105,0 | 5,3 |
| 3 | `222676` | 47 | 101,8 | 8,6 |
| 4 | `223990` | 60 | 98,8 | 4,8 |
| 5 | `224678` | 59 | 98,8 | 4,8 |
| 6 | `222740` | 63 | 98,0 | 4,3 |
| 7 | `224120` | 60 | 97,0 | 5,0 |
| 8 | `224450` | 54 | 96,7 | 6,3 |
| 9 | `220042` | 52 | 95,1 | 5,1 |
| 10 | `224098` | 57 | 94,8 | 4,9 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 59 | 118,2 | 6,0 |
| 2 | `223924` | 65 | 105,0 | 5,3 |
| 3 | `222676` | 47 | 101,8 | 8,6 |
| 4 | `223990` | 60 | 98,8 | 4,8 |
| 5 | `224678` | 59 | 98,8 | 4,8 |
| 6 | `222740` | 63 | 98,0 | 4,3 |
| 7 | `224120` | 60 | 97,0 | 5,0 |
| 8 | `224450` | 54 | 96,7 | 6,3 |
| 9 | `220042` | 52 | 95,1 | 5,1 |
| 10 | `224098` | 57 | 94,8 | 4,9 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d20ee67cbabd379c0bce6354c1269427d5030bd4/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d20ee67cbabd379c0bce6354c1269427d5030bd4/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d20ee67cbabd379c0bce6354c1269427d5030bd4/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Lindenthal | Lindenthal | 140 | 18,3 |
| 2 | Mülheim | Mülheim | 127 | 17,7 |
| 3 | Altstadt/Nord | Innenstadt | 122 | 49,4 |
| 4 | Deutz | Innenstadt | 107 | 20,2 |
| 5 | Sülz | Lindenthal | 97 | 18,8 |
| 6 | Müngersdorf | Lindenthal | 85 | 16,8 |
| 7 | Neustadt/Süd | Innenstadt | 79 | 27,6 |
| 8 | Niehl | Nippes | 79 | 6,6 |
| 9 | Neustadt/Nord | Innenstadt | 75 | 21,7 |
| 10 | Ehrenfeld | Ehrenfeld | 72 | 19,0 |
| 11 | Ossendorf | Ehrenfeld | 67 | 9,8 |
| 12 | Bickendorf | Ehrenfeld | 65 | 28,2 |
| 13 | Poll | Porz | 62 | 12,0 |
| 14 | Altstadt/Süd | Innenstadt | 61 | 26,3 |
| 15 | Kalk | Kalk | 53 | 18,2 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 444 | 20,4 % | 27,1 |
| Lindenthal | 442 | 20,3 % | 10,6 |
| Mülheim | 279 | 12,8 % | 5,3 |
| Ehrenfeld | 262 | 12,1 % | 10,9 |
| Nippes | 238 | 11,0 % | 7,5 |
| Rodenkirchen | 186 | 8,6 % | 3,4 |
| Kalk | 174 | 8,0 % | 4,6 |
| Porz | 102 | 4,7 % | 1,3 |
| Chorweiler | 45 | 2,1 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d20ee67cbabd379c0bce6354c1269427d5030bd4/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **13–14 Uhr** (1.010 Fahrten). Ø Strecke heute: **1.591 m** Luftlinie, Ø Geschwindigkeit: **8,2 km/h**.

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
| 07–08 Uhr | 889 | 478,5 | 1.665 | 1.641 | 8,8 | 8,7 |
| 08–09 Uhr | 981 | 600,0 | 1.682 | 1.670 | 7,9 | 7,7 |
| 09–10 Uhr | 848 | 610,2 | 1.724 | 1.618 | 8,6 | 7,9 |
| 10–11 Uhr | 611 | 483,8 | 1.610 | 1.527 | 8,3 | 7,2 |
| 11–12 Uhr | 781 | 626,2 | 1.512 | 1.567 | 7,8 | 7,3 |
| 12–13 Uhr | 896 | 728,2 | 1.517 | 1.528 | 7,7 | 7,1 |
| 13–14 Uhr | 1.010 | 893,5 | 1.489 | 1.528 | 7,9 | 7,1 |
| 14–15 Uhr | 234 | 779,2 | 1.120 | 1.635 | 9,3 | 7,4 |
| 15–16 Uhr | 0 | 888,2 | – | 1.615 | – | 6,4 |
| 16–17 Uhr | 0 | 959,8 | – | 1.583 | – | 7,0 |
| 17–18 Uhr | 0 | 1.079,5 | – | 1.747 | – | 7,0 |
| 18–19 Uhr | 0 | 993,2 | – | 1.623 | – | 7,2 |
| 19–20 Uhr | 0 | 872,5 | – | 1.570 | – | 6,8 |
| 20–21 Uhr | 0 | 687,2 | – | 1.578 | – | 7,6 |
| 21–22 Uhr | 0 | 583,2 | – | 1.578 | – | 6,8 |
| 22–23 Uhr | 0 | 469,8 | – | 1.669 | – | 7,7 |
| 23–24 Uhr | 0 | 321,5 | – | 1.663 | – | 7,9 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d20ee67cbabd379c0bce6354c1269427d5030bd4/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 1743 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 1648 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 1380 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 1328 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 1293 | 1,5 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 1025 | 1,1 |
| 7 | Ehrenfeld ↔ Lindenthal | 999 | 2,2 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 974 | 1,2 |
| 9 | Ehrenfeld ↔ Neustadt/Nord | 900 | 1,8 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 878 | 1,7 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `220095` | (H) Immendorf (R) | 4,3 Tage |
| 2 | `220024` | Klinik Merheim | 4,3 Tage |
| 3 | `220035` | Rösrather Str./Gröppersgasse | 4,3 Tage |
| 4 | `29852` | Bickendorf | 4,3 Tage |
| 5 | `220000` | außerhalb Kölns | 4,3 Tage |
| 6 | `225035` | (H) Humboldtstr | 4,3 Tage |
| 7 | `225039` | Lindenthal | 4,3 Tage |
| 8 | `225041` | Feuerbachstraße/Böcklinstr | 4,3 Tage |
| 9 | `224998` | außerhalb Kölns | 4,3 Tage |
| 10 | `221917` | Rodenkirchenbad (R) | 4,3 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d20ee67cbabd379c0bce6354c1269427d5030bd4/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Mi 16.12. | 7.067 | 11.242,8 | 58 | 2.322 | 174 |
| Di 15.12. | 16.739 | 26.863,5 | 91 | 2.324 | 289 |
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
