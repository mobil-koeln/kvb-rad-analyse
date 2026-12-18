# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-18.%20Dezember%202026%2C%2012%3A29%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 18. Dezember 2026, 12:29 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.237-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.237"> <img src="https://img.shields.io/badge/Fahrten%20heute-5.049-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 5.049"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/40bd7dff5428b250b9dc213b084c801d4dda78ed/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.237 |
| … davon an einer Station | 709 |
| … davon frei im Stadtgebiet abgestellt | 1.528 |
| … davon außerhalb der Kölner Stadtgrenze | 58 |
| Fahrten heute | 5.049 |
| Bewegte Räder heute | 1.564 |
| Gefahrene Strecke heute (Luftlinie) | 8.086,0 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.602 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,6 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,0 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 89.964 |
| Abrufe des Live-Feeds | 1.800 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/40bd7dff5428b250b9dc213b084c801d4dda78ed/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Fr, 18. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220617` | 8 | 21,0 | 5,1 |
| 2 | `220691` | 12 | 19,4 | 4,0 |
| 3 | `223805` | 9 | 19,1 | 3,7 |
| 4 | `224886` | 8 | 18,2 | 2,9 |
| 5 | `224661` | 8 | 18,1 | 4,1 |
| 6 | `223184` | 7 | 18,0 | 4,9 |
| 7 | `222140` | 7 | 17,4 | 4,6 |
| 8 | `224866` | 8 | 17,4 | 3,1 |
| 9 | `222469` | 8 | 17,2 | 5,1 |
| 10 | `222465` | 11 | 17,2 | 3,7 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222178` | 67 | 120,2 | 5,2 |
| 2 | `222200` | 62 | 117,0 | 6,3 |
| 3 | `221993` | 65 | 114,7 | 5,7 |
| 4 | `221198` | 62 | 113,5 | 4,8 |
| 5 | `222116` | 60 | 112,1 | 6,2 |
| 6 | `220387` | 61 | 108,5 | 7,4 |
| 7 | `224696` | 59 | 107,9 | 13,4 |
| 8 | `222225` | 63 | 106,3 | 5,4 |
| 9 | `223966` | 74 | 106,0 | 4,7 |
| 10 | `224909` | 62 | 105,8 | 5,8 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 73 | 147,6 | 6,0 |
| 2 | `223009` | 89 | 143,8 | 5,0 |
| 3 | `224098` | 81 | 143,4 | 7,3 |
| 4 | `222200` | 77 | 141,8 | 6,3 |
| 5 | `224678` | 84 | 136,3 | 4,8 |
| 6 | `222712` | 74 | 136,0 | 5,5 |
| 7 | `222178` | 81 | 135,7 | 5,2 |
| 8 | `224696` | 75 | 135,0 | 13,4 |
| 9 | `221198` | 75 | 134,2 | 4,8 |
| 10 | `222348` | 78 | 132,3 | 7,8 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 73 | 147,6 | 6,0 |
| 2 | `223009` | 89 | 143,8 | 5,0 |
| 3 | `224098` | 81 | 143,4 | 7,3 |
| 4 | `222200` | 77 | 141,8 | 6,3 |
| 5 | `224678` | 84 | 136,3 | 4,8 |
| 6 | `222712` | 74 | 136,0 | 5,5 |
| 7 | `222178` | 81 | 135,7 | 5,2 |
| 8 | `224696` | 75 | 135,0 | 13,4 |
| 9 | `221198` | 75 | 134,2 | 4,8 |
| 10 | `222348` | 78 | 132,3 | 7,8 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/40bd7dff5428b250b9dc213b084c801d4dda78ed/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/40bd7dff5428b250b9dc213b084c801d4dda78ed/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/40bd7dff5428b250b9dc213b084c801d4dda78ed/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 12 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 172 | 69,7 |
| 2 | Lindenthal | Lindenthal | 139 | 18,2 |
| 3 | Mülheim | Mülheim | 120 | 16,8 |
| 4 | Ehrenfeld | Ehrenfeld | 100 | 26,4 |
| 5 | Deutz | Innenstadt | 98 | 18,5 |
| 6 | Niehl | Nippes | 88 | 7,4 |
| 7 | Sülz | Lindenthal | 83 | 16,1 |
| 8 | Ossendorf | Ehrenfeld | 82 | 12,0 |
| 9 | Neustadt/Nord | Innenstadt | 77 | 22,3 |
| 10 | Bickendorf | Ehrenfeld | 73 | 31,6 |
| 11 | Nippes | Nippes | 67 | 22,3 |
| 12 | Neustadt/Süd | Innenstadt | 67 | 23,4 |
| 13 | Kalk | Kalk | 61 | 21,0 |
| 14 | Poll | Porz | 51 | 9,9 |
| 15 | Altstadt/Süd | Innenstadt | 49 | 21,2 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 463 | 21,2 % | 28,2 |
| Lindenthal | 360 | 16,5 % | 8,6 |
| Ehrenfeld | 309 | 14,2 % | 12,8 |
| Mülheim | 282 | 12,9 % | 5,3 |
| Nippes | 279 | 12,8 % | 8,8 |
| Kalk | 185 | 8,5 % | 4,9 |
| Rodenkirchen | 162 | 7,4 % | 3,0 |
| Porz | 95 | 4,4 % | 1,2 |
| Chorweiler | 44 | 2,0 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/40bd7dff5428b250b9dc213b084c801d4dda78ed/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **08–09 Uhr** (870 Fahrten). Ø Strecke heute: **1.602 m** Luftlinie, Ø Geschwindigkeit: **8,6 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 6 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 257 | 228,0 | 1.652 | 1.792 | 9,9 | 7,2 |
| 01–02 Uhr | 141 | 151,0 | 2.040 | 1.941 | 9,0 | 8,1 |
| 02–03 Uhr | 112 | 90,2 | 2.265 | 1.992 | 8,4 | 6,6 |
| 03–04 Uhr | 81 | 71,6 | 2.288 | 1.954 | 9,7 | 8,6 |
| 04–05 Uhr | 65 | 66,0 | 1.909 | 1.908 | 6,6 | 6,2 |
| 05–06 Uhr | 88 | 96,4 | 1.450 | 1.618 | 7,8 | 5,2 |
| 06–07 Uhr | 259 | 246,0 | 1.355 | 1.483 | 8,0 | 7,1 |
| 07–08 Uhr | 777 | 602,2 | 1.516 | 1.614 | 8,2 | 8,3 |
| 08–09 Uhr | 870 | 723,5 | 1.686 | 1.672 | 9,2 | 7,5 |
| 09–10 Uhr | 807 | 699,0 | 1.644 | 1.641 | 8,7 | 7,9 |
| 10–11 Uhr | 635 | 524,3 | 1.514 | 1.555 | 8,2 | 7,2 |
| 11–12 Uhr | 752 | 678,5 | 1.544 | 1.534 | 8,5 | 7,0 |
| 12–13 Uhr | 205 | 772,5 | 1.160 | 1.513 | 9,3 | 7,0 |
| 13–14 Uhr | 0 | 938,3 | – | 1.500 | – | 6,7 |
| 14–15 Uhr | 0 | 852,0 | – | 1.584 | – | 7,3 |
| 15–16 Uhr | 0 | 995,2 | – | 1.594 | – | 6,5 |
| 16–17 Uhr | 0 | 1.085,5 | – | 1.605 | – | 6,8 |
| 17–18 Uhr | 0 | 1.223,3 | – | 1.711 | – | 6,8 |
| 18–19 Uhr | 0 | 1.131,8 | – | 1.626 | – | 6,7 |
| 19–20 Uhr | 0 | 961,2 | – | 1.581 | – | 6,6 |
| 20–21 Uhr | 0 | 737,0 | – | 1.558 | – | 6,6 |
| 21–22 Uhr | 0 | 608,2 | – | 1.605 | – | 6,9 |
| 22–23 Uhr | 0 | 495,5 | – | 1.703 | – | 7,1 |
| 23–24 Uhr | 0 | 333,5 | – | 1.650 | – | 6,7 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/40bd7dff5428b250b9dc213b084c801d4dda78ed/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 2601 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 2558 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 2233 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 2088 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 1974 | 1,5 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 1625 | 1,1 |
| 7 | Ehrenfeld ↔ Lindenthal | 1557 | 2,2 |
| 8 | Ehrenfeld ↔ Neustadt/Nord | 1508 | 1,8 |
| 9 | Altstadt/Nord ↔ Altstadt/Süd | 1487 | 1,2 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 1366 | 1,7 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225092` | Teufelsbergstraße/Kallbergstraße | 6,2 Tage |
| 2 | `220028` | Aldi Flittard | 6,2 Tage |
| 3 | `225039` | Lindenthal | 6,2 Tage |
| 4 | `29852` | Bickendorf | 6,2 Tage |
| 5 | `225035` | (H) Humboldtstr | 6,2 Tage |
| 6 | `223760` | Mülheim | 6,2 Tage |
| 7 | `223796` | Anna-Lindh-Str. | 6,2 Tage |
| 8 | `223781` | Teufelsbergstraße/Kallbergstraße | 6,2 Tage |
| 9 | `223713` | Teufelsbergstraße/Kallbergstraße | 6,2 Tage |
| 10 | `223790` | Franz Kremer Stadion (R) | 6,2 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/40bd7dff5428b250b9dc213b084c801d4dda78ed/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Fr 18.12. | 5.049 | 8.086,0 | 76 | 2.368 | 152 |
| Do 17.12. | 16.768 | 26.668,5 | 154 | 2.303 | 293 |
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
