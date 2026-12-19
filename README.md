# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-19.%20Dezember%202026%2C%2003%3A35%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 19. Dezember 2026, 03:35 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.309-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.309"> <img src="https://img.shields.io/badge/Fahrten%20heute-1.252-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 1.252"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/966313e2a731d1665e38532768aaa536ab527932/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.309 |
| … davon an einer Station | 627 |
| … davon frei im Stadtgebiet abgestellt | 1.682 |
| … davon außerhalb der Kölner Stadtgrenze | 49 |
| Fahrten heute | 1.252 |
| Bewegte Räder heute | 724 |
| Gefahrene Strecke heute (Luftlinie) | 2.274,4 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.817 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 9,0 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,9 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 102.944 |
| Abrufe des Live-Feeds | 1.984 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/966313e2a731d1665e38532768aaa536ab527932/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Sa, 19. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221708` | 7 | 13,0 | 2,8 |
| 2 | `221855` | 5 | 11,3 | 2,9 |
| 3 | `224120` | 5 | 11,2 | 4,3 |
| 4 | `220511` | 4 | 10,9 | 3,7 |
| 5 | `224097` | 4 | 10,8 | 3,8 |
| 6 | `223831` | 5 | 10,8 | 3,3 |
| 7 | `220587` | 3 | 10,5 | 5,9 |
| 8 | `223491` | 3 | 10,4 | 5,3 |
| 9 | `224415` | 3 | 10,3 | 4,4 |
| 10 | `224979` | 7 | 10,3 | 2,1 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222178` | 75 | 136,1 | 5,2 |
| 2 | `221993` | 74 | 131,3 | 5,7 |
| 3 | `224962` | 72 | 130,1 | 4,8 |
| 4 | `222238` | 67 | 127,4 | 7,3 |
| 5 | `221198` | 69 | 126,2 | 4,8 |
| 6 | `222225` | 74 | 125,7 | 5,4 |
| 7 | `224271` | 78 | 125,3 | 4,9 |
| 8 | `222116` | 71 | 125,3 | 6,2 |
| 9 | `221899` | 61 | 125,2 | 7,9 |
| 10 | `220387` | 70 | 124,6 | 7,4 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223009` | 99 | 162,4 | 5,0 |
| 2 | `222641` | 89 | 155,6 | 6,5 |
| 3 | `221705` | 89 | 153,6 | 5,5 |
| 4 | `224302` | 75 | 153,1 | 6,0 |
| 5 | `224962` | 82 | 153,0 | 10,8 |
| 6 | `224678` | 95 | 151,7 | 4,8 |
| 7 | `222178` | 89 | 151,6 | 5,2 |
| 8 | `221899` | 80 | 149,3 | 7,9 |
| 9 | `222712` | 85 | 147,7 | 5,5 |
| 10 | `224696` | 84 | 147,5 | 13,4 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223009` | 99 | 162,4 | 5,0 |
| 2 | `222641` | 89 | 155,6 | 6,5 |
| 3 | `221705` | 89 | 153,6 | 5,5 |
| 4 | `224302` | 75 | 153,1 | 6,0 |
| 5 | `224962` | 82 | 153,0 | 10,8 |
| 6 | `224678` | 95 | 151,7 | 4,8 |
| 7 | `222178` | 89 | 151,6 | 5,2 |
| 8 | `221899` | 80 | 149,3 | 7,9 |
| 9 | `222712` | 85 | 147,7 | 5,5 |
| 10 | `224696` | 84 | 147,5 | 13,4 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/966313e2a731d1665e38532768aaa536ab527932/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/966313e2a731d1665e38532768aaa536ab527932/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/966313e2a731d1665e38532768aaa536ab527932/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 12 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Neuehrenfeld | Ehrenfeld | 128 | 50,5 |
| 2 | Mülheim | Mülheim | 122 | 17,0 |
| 3 | Sülz | Lindenthal | 114 | 22,1 |
| 4 | Nippes | Nippes | 107 | 35,7 |
| 5 | Zollstock | Rodenkirchen | 104 | 20,6 |
| 6 | Niehl | Nippes | 101 | 8,4 |
| 7 | Ossendorf | Ehrenfeld | 88 | 12,9 |
| 8 | Ehrenfeld | Ehrenfeld | 83 | 21,9 |
| 9 | Kalk | Kalk | 73 | 25,1 |
| 10 | Humboldt/Gremberg | Kalk | 69 | 24,2 |
| 11 | Lindenthal | Lindenthal | 68 | 8,9 |
| 12 | Altstadt/Nord | Innenstadt | 66 | 26,7 |
| 13 | Deutz | Innenstadt | 63 | 11,9 |
| 14 | Altstadt/Süd | Innenstadt | 54 | 23,3 |
| 15 | Bickendorf | Ehrenfeld | 53 | 23,0 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Ehrenfeld | 384 | 17,0 % | 15,9 |
| Nippes | 364 | 16,1 % | 11,5 |
| Lindenthal | 334 | 14,8 % | 8,0 |
| Mülheim | 280 | 12,4 % | 5,3 |
| Kalk | 261 | 11,6 % | 6,9 |
| Rodenkirchen | 253 | 11,2 % | 4,6 |
| Innenstadt | 248 | 11,0 % | 15,1 |
| Porz | 91 | 4,0 % | 1,2 |
| Chorweiler | 44 | 1,9 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/966313e2a731d1665e38532768aaa536ab527932/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **00–01 Uhr** (543 Fahrten). Ø Strecke heute: **1.817 m** Luftlinie, Ø Geschwindigkeit: **9,0 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 7 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 543 | 233,0 | 1.872 | 1.767 | 8,9 | 7,3 |
| 01–02 Uhr | 399 | 149,3 | 1.830 | 1.957 | 9,1 | 8,2 |
| 02–03 Uhr | 241 | 93,8 | 1.771 | 2.047 | 8,9 | 6,9 |
| 03–04 Uhr | 69 | 73,2 | 1.463 | 2.015 | 9,5 | 8,8 |
| 04–05 Uhr | 0 | 65,8 | – | 1.908 | – | 6,2 |
| 05–06 Uhr | 0 | 95,0 | – | 1.592 | – | 5,4 |
| 06–07 Uhr | 0 | 248,3 | – | 1.463 | – | 6,9 |
| 07–08 Uhr | 0 | 627,4 | – | 1.597 | – | 8,2 |
| 08–09 Uhr | 0 | 744,7 | – | 1.674 | – | 7,7 |
| 09–10 Uhr | 0 | 715,1 | – | 1.641 | – | 7,8 |
| 10–11 Uhr | 0 | 540,6 | – | 1.549 | – | 7,3 |
| 11–12 Uhr | 0 | 693,7 | – | 1.540 | – | 6,9 |
| 12–13 Uhr | 0 | 801,1 | – | 1.495 | – | 7,0 |
| 13–14 Uhr | 0 | 976,6 | – | 1.492 | – | 6,7 |
| 14–15 Uhr | 0 | 875,1 | – | 1.569 | – | 7,3 |
| 15–16 Uhr | 0 | 1.026,6 | – | 1.586 | – | 6,6 |
| 16–17 Uhr | 0 | 1.093,1 | – | 1.603 | – | 6,6 |
| 17–18 Uhr | 0 | 1.224,4 | – | 1.702 | – | 6,7 |
| 18–19 Uhr | 0 | 1.136,1 | – | 1.627 | – | 6,7 |
| 19–20 Uhr | 0 | 970,1 | – | 1.581 | – | 6,5 |
| 20–21 Uhr | 0 | 762,1 | – | 1.574 | – | 6,7 |
| 21–22 Uhr | 0 | 622,9 | – | 1.624 | – | 7,1 |
| 22–23 Uhr | 0 | 517,1 | – | 1.707 | – | 7,3 |
| 23–24 Uhr | 0 | 378,9 | – | 1.668 | – | 7,1 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/966313e2a731d1665e38532768aaa536ab527932/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 2925 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 2831 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 2581 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 2439 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 2289 | 1,5 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 1925 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 1811 | 1,8 |
| 8 | Ehrenfeld ↔ Lindenthal | 1726 | 2,2 |
| 9 | Altstadt/Nord ↔ Altstadt/Süd | 1685 | 1,2 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 1618 | 1,7 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225039` | Lindenthal | 6,8 Tage |
| 2 | `225035` | (H) Humboldtstr | 6,8 Tage |
| 3 | `220028` | Aldi Flittard | 6,8 Tage |
| 4 | `225010` | Klettenberg | 6,8 Tage |
| 5 | `224996` | Rodenkirchenbad (R) | 6,8 Tage |
| 6 | `224994` | Bhf Stümpen - KVB | 6,8 Tage |
| 7 | `224993` | Buchforst | 6,8 Tage |
| 8 | `224946` | Birkenweg (H) | 6,8 Tage |
| 9 | `224940` | Dellbrück | 6,8 Tage |
| 10 | `224939` | Embergweg / Oderweg | 6,8 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/966313e2a731d1665e38532768aaa536ab527932/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Sa 19.12. | 1.252 | 2.274,4 | 19 | 2.262 | 45 |
| Fr 18.12. | 16.770 | 26.789,0 | 99 | 2.271 | 291 |
| Do 17.12. | 16.775 | 26.683,3 | 154 | 2.303 | 293 |
| Mi 16.12. | 16.948 | 27.260,8 | 77 | 2.275 | 289 |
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
