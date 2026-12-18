# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-18.%20Dezember%202026%2C%2006%3A44%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 18. Dezember 2026, 06:44 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.397-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.397"> <img src="https://img.shields.io/badge/Fahrten%20heute-843-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 843"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/71a0a560e659c966256815cfe7a49fc43052e3a9/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.397 |
| … davon an einer Station | 654 |
| … davon frei im Stadtgebiet abgestellt | 1.743 |
| … davon außerhalb der Kölner Stadtgrenze | 75 |
| Fahrten heute | 843 |
| Bewegte Räder heute | 569 |
| Gefahrene Strecke heute (Luftlinie) | 1.511,1 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.793 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 9,5 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,0 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 85.748 |
| Abrufe des Live-Feeds | 1.730 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/71a0a560e659c966256815cfe7a49fc43052e3a9/docs/images/top-raeder.svg" width="800"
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
| 1 | `224323` | 5 | 12,8 | 4,4 |
| 2 | `224661` | 4 | 11,7 | 4,1 |
| 3 | `223845` | 1 | 10,9 | 10,9 |
| 4 | `220832` | 3 | 10,1 | 4,9 |
| 5 | `222017` | 3 | 10,1 | 4,9 |
| 6 | `224811` | 5 | 9,9 | 3,6 |
| 7 | `224047` | 5 | 9,7 | 2,9 |
| 8 | `220691` | 4 | 9,6 | 4,0 |
| 9 | `222188` | 4 | 9,3 | 4,4 |
| 10 | `224728` | 2 | 9,2 | 4,9 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222178` | 63 | 113,8 | 5,2 |
| 2 | `220387` | 59 | 106,3 | 7,4 |
| 3 | `221993` | 60 | 105,0 | 5,7 |
| 4 | `222116` | 56 | 105,0 | 6,2 |
| 5 | `223990` | 61 | 104,6 | 4,8 |
| 6 | `222200` | 54 | 104,4 | 6,3 |
| 7 | `221198` | 58 | 104,1 | 4,8 |
| 8 | `222225` | 60 | 103,9 | 5,4 |
| 9 | `223966` | 72 | 102,4 | 4,7 |
| 10 | `223351` | 63 | 102,2 | 4,8 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 73 | 147,6 | 6,0 |
| 2 | `224098` | 78 | 140,8 | 7,3 |
| 3 | `222712` | 73 | 134,5 | 5,5 |
| 4 | `224678` | 82 | 133,8 | 4,8 |
| 5 | `223009` | 81 | 132,8 | 5,0 |
| 6 | `222348` | 78 | 132,3 | 7,8 |
| 7 | `222676` | 63 | 132,2 | 8,6 |
| 8 | `220945` | 74 | 130,1 | 4,9 |
| 9 | `224497` | 71 | 129,6 | 8,0 |
| 10 | `222178` | 77 | 129,2 | 5,2 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 73 | 147,6 | 6,0 |
| 2 | `224098` | 78 | 140,8 | 7,3 |
| 3 | `222712` | 73 | 134,5 | 5,5 |
| 4 | `224678` | 82 | 133,8 | 4,8 |
| 5 | `223009` | 81 | 132,8 | 5,0 |
| 6 | `222348` | 78 | 132,3 | 7,8 |
| 7 | `222676` | 63 | 132,2 | 8,6 |
| 8 | `220945` | 74 | 130,1 | 4,9 |
| 9 | `224497` | 71 | 129,6 | 8,0 |
| 10 | `222178` | 77 | 129,2 | 5,2 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/71a0a560e659c966256815cfe7a49fc43052e3a9/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/71a0a560e659c966256815cfe7a49fc43052e3a9/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/71a0a560e659c966256815cfe7a49fc43052e3a9/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 11 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Nippes | Nippes | 162 | 54,0 |
| 2 | Mülheim | Mülheim | 149 | 20,8 |
| 3 | Sülz | Lindenthal | 117 | 22,7 |
| 4 | Ehrenfeld | Ehrenfeld | 105 | 27,7 |
| 5 | Niehl | Nippes | 96 | 8,0 |
| 6 | Lindenthal | Lindenthal | 88 | 11,5 |
| 7 | Ossendorf | Ehrenfeld | 88 | 12,9 |
| 8 | Neuehrenfeld | Ehrenfeld | 78 | 30,8 |
| 9 | Zollstock | Rodenkirchen | 70 | 13,9 |
| 10 | Deutz | Innenstadt | 68 | 12,8 |
| 11 | Bickendorf | Ehrenfeld | 66 | 28,6 |
| 12 | Neustadt/Nord | Innenstadt | 63 | 18,2 |
| 13 | Altstadt/Nord | Innenstadt | 62 | 25,1 |
| 14 | Humboldt/Gremberg | Kalk | 59 | 20,7 |
| 15 | Kalk | Kalk | 58 | 19,9 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Nippes | 401 | 17,3 % | 12,7 |
| Lindenthal | 365 | 15,7 % | 8,8 |
| Ehrenfeld | 358 | 15,4 % | 14,9 |
| Mülheim | 306 | 13,2 % | 5,8 |
| Innenstadt | 278 | 12,0 % | 16,9 |
| Rodenkirchen | 243 | 10,5 % | 4,5 |
| Kalk | 224 | 9,6 % | 5,9 |
| Porz | 101 | 4,3 % | 1,3 |
| Chorweiler | 47 | 2,0 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/71a0a560e659c966256815cfe7a49fc43052e3a9/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **00–01 Uhr** (257 Fahrten). Ø Strecke heute: **1.793 m** Luftlinie, Ø Geschwindigkeit: **9,5 km/h**.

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
| 05–06 Uhr | 86 | 96,4 | 1.446 | 1.618 | 9,4 | 5,2 |
| 06–07 Uhr | 102 | 246,0 | 1.143 | 1.483 | 10,6 | 7,1 |
| 07–08 Uhr | 0 | 602,2 | – | 1.614 | – | 8,3 |
| 08–09 Uhr | 0 | 723,5 | – | 1.672 | – | 7,5 |
| 09–10 Uhr | 0 | 699,0 | – | 1.641 | – | 7,9 |
| 10–11 Uhr | 0 | 524,3 | – | 1.555 | – | 7,2 |
| 11–12 Uhr | 0 | 678,5 | – | 1.534 | – | 7,0 |
| 12–13 Uhr | 0 | 772,5 | – | 1.513 | – | 7,0 |
| 13–14 Uhr | 0 | 938,2 | – | 1.500 | – | 6,8 |
| 14–15 Uhr | 0 | 852,0 | – | 1.584 | – | 7,3 |
| 15–16 Uhr | 0 | 995,2 | – | 1.594 | – | 6,5 |
| 16–17 Uhr | 0 | 1.085,0 | – | 1.604 | – | 7,0 |
| 17–18 Uhr | 0 | 1.223,3 | – | 1.711 | – | 6,8 |
| 18–19 Uhr | 0 | 1.131,5 | – | 1.626 | – | 6,8 |
| 19–20 Uhr | 0 | 961,2 | – | 1.581 | – | 6,6 |
| 20–21 Uhr | 0 | 736,8 | – | 1.558 | – | 6,7 |
| 21–22 Uhr | 0 | 608,2 | – | 1.605 | – | 6,9 |
| 22–23 Uhr | 0 | 495,3 | – | 1.703 | – | 7,2 |
| 23–24 Uhr | 0 | 333,2 | – | 1.650 | – | 7,0 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/71a0a560e659c966256815cfe7a49fc43052e3a9/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 2481 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 2399 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 2130 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 1994 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 1881 | 1,5 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 1548 | 1,1 |
| 7 | Ehrenfeld ↔ Lindenthal | 1463 | 2,2 |
| 8 | Ehrenfeld ↔ Neustadt/Nord | 1441 | 1,8 |
| 9 | Altstadt/Nord ↔ Altstadt/Süd | 1422 | 1,2 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 1323 | 1,6 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225092` | Teufelsbergstraße/Kallbergstraße | 6,0 Tage |
| 2 | `221359` | Klinik Merheim | 6,0 Tage |
| 3 | `221382` | Anna-Lindh-Str. | 6,0 Tage |
| 4 | `221024` | Merkenich | 6,0 Tage |
| 5 | `221028` | Bensberger Marktweg / Penningsfelder Weg | 6,0 Tage |
| 6 | `221059` | Anna-Lindh-Str. | 6,0 Tage |
| 7 | `221399` | außerhalb Kölns | 6,0 Tage |
| 8 | `221415` | (H) Auguste-Kowalski-Str. | 6,0 Tage |
| 9 | `220048` | (H) Widdersdorf | 6,0 Tage |
| 10 | `220052` | Longericher Str/Hansenstraße | 6,0 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/71a0a560e659c966256815cfe7a49fc43052e3a9/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Fr 18.12. | 843 | 1.511,1 | 0 | 2.415 | 82 |
| Do 17.12. | 16.758 | 26.648,0 | 154 | 2.303 | 293 |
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
