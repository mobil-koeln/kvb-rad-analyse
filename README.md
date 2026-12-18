# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-18.%20Dezember%202026%2C%2011%3A34%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 18. Dezember 2026, 11:34 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.266-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.266"> <img src="https://img.shields.io/badge/Fahrten%20heute-4.276-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 4.276"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/46e7e8ea768e8715ce135f45ca759f79d5b1366f/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.266 |
| … davon an einer Station | 706 |
| … davon frei im Stadtgebiet abgestellt | 1.560 |
| … davon außerhalb der Kölner Stadtgrenze | 58 |
| Fahrten heute | 4.276 |
| Bewegte Räder heute | 1.497 |
| Gefahrene Strecke heute (Luftlinie) | 6.915,6 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.617 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,9 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,0 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 89.191 |
| Abrufe des Live-Feeds | 1.789 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/46e7e8ea768e8715ce135f45ca759f79d5b1366f/docs/images/top-raeder.svg" width="800"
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
| 2 | `220691` | 11 | 18,2 | 4,0 |
| 3 | `224661` | 8 | 18,1 | 4,1 |
| 4 | `223805` | 8 | 17,6 | 3,7 |
| 5 | `222017` | 5 | 17,2 | 4,9 |
| 6 | `224886` | 7 | 16,9 | 2,9 |
| 7 | `221962` | 6 | 16,8 | 4,5 |
| 8 | `224323` | 7 | 15,8 | 4,4 |
| 9 | `222171` | 9 | 15,6 | 3,9 |
| 10 | `223184` | 6 | 15,5 | 4,9 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222178` | 66 | 119,0 | 5,2 |
| 2 | `222200` | 60 | 112,6 | 6,3 |
| 3 | `222116` | 60 | 112,1 | 6,2 |
| 4 | `221993` | 64 | 111,9 | 5,7 |
| 5 | `221198` | 60 | 109,6 | 4,8 |
| 6 | `220387` | 61 | 108,5 | 7,4 |
| 7 | `222225` | 63 | 106,3 | 5,4 |
| 8 | `223966` | 74 | 106,0 | 4,7 |
| 9 | `224909` | 62 | 105,8 | 5,8 |
| 10 | `223990` | 64 | 105,6 | 4,8 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 73 | 147,6 | 6,0 |
| 2 | `223009` | 89 | 143,8 | 5,0 |
| 3 | `224098` | 80 | 141,7 | 7,3 |
| 4 | `222200` | 75 | 137,5 | 6,3 |
| 5 | `222712` | 74 | 136,0 | 5,5 |
| 6 | `224678` | 83 | 135,6 | 4,8 |
| 7 | `222178` | 80 | 134,5 | 5,2 |
| 8 | `222348` | 78 | 132,3 | 7,8 |
| 9 | `222676` | 63 | 132,2 | 8,6 |
| 10 | `220945` | 75 | 130,9 | 4,9 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 73 | 147,6 | 6,0 |
| 2 | `223009` | 89 | 143,8 | 5,0 |
| 3 | `224098` | 80 | 141,7 | 7,3 |
| 4 | `222200` | 75 | 137,5 | 6,3 |
| 5 | `222712` | 74 | 136,0 | 5,5 |
| 6 | `224678` | 83 | 135,6 | 4,8 |
| 7 | `222178` | 80 | 134,5 | 5,2 |
| 8 | `222348` | 78 | 132,3 | 7,8 |
| 9 | `222676` | 63 | 132,2 | 8,6 |
| 10 | `220945` | 75 | 130,9 | 4,9 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/46e7e8ea768e8715ce135f45ca759f79d5b1366f/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/46e7e8ea768e8715ce135f45ca759f79d5b1366f/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/46e7e8ea768e8715ce135f45ca759f79d5b1366f/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 164 | 66,4 |
| 2 | Lindenthal | Lindenthal | 144 | 18,9 |
| 3 | Mülheim | Mülheim | 126 | 17,6 |
| 4 | Sülz | Lindenthal | 101 | 19,6 |
| 5 | Deutz | Innenstadt | 101 | 19,1 |
| 6 | Niehl | Nippes | 94 | 7,9 |
| 7 | Ossendorf | Ehrenfeld | 88 | 12,9 |
| 8 | Bickendorf | Ehrenfeld | 87 | 37,7 |
| 9 | Ehrenfeld | Ehrenfeld | 82 | 21,7 |
| 10 | Neustadt/Nord | Innenstadt | 74 | 21,4 |
| 11 | Nippes | Nippes | 64 | 21,3 |
| 12 | Kalk | Kalk | 58 | 19,9 |
| 13 | Müngersdorf | Lindenthal | 56 | 11,1 |
| 14 | Poll | Porz | 52 | 10,1 |
| 15 | Bilderstöckchen | Nippes | 50 | 13,4 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 427 | 19,3 % | 26,0 |
| Lindenthal | 395 | 17,9 % | 9,5 |
| Ehrenfeld | 317 | 14,4 % | 13,2 |
| Mülheim | 288 | 13,0 % | 5,5 |
| Nippes | 286 | 13,0 % | 9,1 |
| Kalk | 182 | 8,2 % | 4,8 |
| Rodenkirchen | 171 | 7,7 % | 3,1 |
| Porz | 97 | 4,4 % | 1,2 |
| Chorweiler | 45 | 2,0 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/46e7e8ea768e8715ce135f45ca759f79d5b1366f/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **08–09 Uhr** (869 Fahrten). Ø Strecke heute: **1.617 m** Luftlinie, Ø Geschwindigkeit: **8,9 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 6 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 257 | 228,0 | 1.652 | 1.792 | 9,9 | 7,2 |
| 01–02 Uhr | 141 | 151,0 | 2.040 | 1.941 | 9,0 | 8,1 |
| 02–03 Uhr | 112 | 90,2 | 2.265 | 1.992 | 8,4 | 6,6 |
| 03–04 Uhr | 81 | 71,6 | 2.288 | 1.954 | 9,7 | 8,6 |
| 04–05 Uhr | 64 | 66,0 | 1.856 | 1.908 | 10,3 | 6,2 |
| 05–06 Uhr | 88 | 96,4 | 1.450 | 1.618 | 7,8 | 5,2 |
| 06–07 Uhr | 259 | 246,0 | 1.355 | 1.483 | 8,0 | 7,1 |
| 07–08 Uhr | 777 | 602,2 | 1.516 | 1.614 | 8,2 | 8,3 |
| 08–09 Uhr | 869 | 723,5 | 1.686 | 1.672 | 9,4 | 7,5 |
| 09–10 Uhr | 806 | 699,0 | 1.645 | 1.641 | 8,8 | 7,9 |
| 10–11 Uhr | 630 | 524,3 | 1.510 | 1.555 | 8,6 | 7,2 |
| 11–12 Uhr | 192 | 678,5 | 1.287 | 1.534 | 9,7 | 7,0 |
| 12–13 Uhr | 0 | 772,5 | – | 1.513 | – | 7,0 |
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/46e7e8ea768e8715ce135f45ca759f79d5b1366f/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 2570 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 2526 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 2212 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 2072 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 1958 | 1,5 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 1614 | 1,1 |
| 7 | Ehrenfeld ↔ Lindenthal | 1534 | 2,2 |
| 8 | Ehrenfeld ↔ Neustadt/Nord | 1495 | 1,8 |
| 9 | Altstadt/Nord ↔ Altstadt/Süd | 1474 | 1,2 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 1350 | 1,7 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `220028` | Aldi Flittard | 6,2 Tage |
| 2 | `220048` | (H) Widdersdorf | 6,2 Tage |
| 3 | `29852` | Bickendorf | 6,2 Tage |
| 4 | `225092` | Teufelsbergstraße/Kallbergstraße | 6,2 Tage |
| 5 | `221505` | (H) Merkenich Mitte (R) | 6,2 Tage |
| 6 | `221415` | (H) Auguste-Kowalski-Str. | 6,2 Tage |
| 7 | `221687` | S Volkhovener Weg (R) | 6,2 Tage |
| 8 | `220996` | (H) Humboldtstr | 6,2 Tage |
| 9 | `220976` | Adolf-Menzel-Str./Lukas-Cranach-Str. | 6,2 Tage |
| 10 | `220956` | Birkenweg (H) | 6,2 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/46e7e8ea768e8715ce135f45ca759f79d5b1366f/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Fr 18.12. | 4.276 | 6.915,6 | 61 | 2.377 | 141 |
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
