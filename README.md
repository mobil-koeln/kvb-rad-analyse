# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-17.%20Dezember%202026%2C%2011%3A52%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 17. Dezember 2026, 11:52 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.279-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.279"> <img src="https://img.shields.io/badge/Fahrten%20heute-4.662-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 4.662"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/7971ec11c4430e936e8f86705323d614d177cfc2/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.279 |
| … davon an einer Station | 715 |
| … davon frei im Stadtgebiet abgestellt | 1.564 |
| … davon außerhalb der Kölner Stadtgrenze | 76 |
| Fahrten heute | 4.662 |
| Bewegte Räder heute | 1.577 |
| Gefahrene Strecke heute (Luftlinie) | 7.461,7 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.601 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,9 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,1 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 72.795 |
| Abrufe des Live-Feeds | 1.501 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/7971ec11c4430e936e8f86705323d614d177cfc2/docs/images/top-raeder.svg" width="800"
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
| 1 | `222834` | 12 | 22,6 | 4,5 |
| 2 | `220658` | 8 | 21,1 | 6,0 |
| 3 | `220267` | 8 | 20,1 | 4,5 |
| 4 | `221460` | 11 | 19,5 | 3,1 |
| 5 | `223954` | 7 | 19,3 | 6,0 |
| 6 | `224097` | 8 | 19,1 | 5,3 |
| 7 | `224498` | 9 | 18,0 | 4,3 |
| 8 | `221671` | 9 | 17,7 | 4,5 |
| 9 | `224415` | 9 | 16,7 | 4,8 |
| 10 | `221327` | 6 | 16,5 | 3,9 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223990` | 53 | 95,7 | 4,8 |
| 2 | `223469` | 50 | 92,5 | 5,5 |
| 3 | `222225` | 55 | 92,0 | 5,4 |
| 4 | `222178` | 50 | 91,8 | 5,2 |
| 5 | `224008` | 55 | 89,8 | 5,9 |
| 6 | `224678` | 52 | 89,7 | 4,8 |
| 7 | `221460` | 55 | 89,4 | 4,9 |
| 8 | `222116` | 44 | 89,0 | 6,2 |
| 9 | `221993` | 50 | 87,9 | 5,7 |
| 10 | `223351` | 52 | 87,8 | 4,8 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 67 | 134,7 | 6,0 |
| 2 | `223924` | 78 | 125,6 | 5,3 |
| 3 | `224678` | 74 | 122,6 | 4,8 |
| 4 | `224098` | 71 | 121,9 | 7,3 |
| 5 | `222676` | 59 | 120,2 | 8,6 |
| 6 | `223990` | 69 | 116,4 | 4,8 |
| 7 | `222096` | 63 | 116,4 | 7,3 |
| 8 | `223009` | 72 | 115,6 | 5,0 |
| 9 | `220080` | 69 | 114,9 | 5,5 |
| 10 | `222200` | 61 | 112,2 | 6,3 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 67 | 134,7 | 6,0 |
| 2 | `223924` | 78 | 125,6 | 5,3 |
| 3 | `224678` | 74 | 122,6 | 4,8 |
| 4 | `224098` | 71 | 121,9 | 7,3 |
| 5 | `222676` | 59 | 120,2 | 8,6 |
| 6 | `223990` | 69 | 116,4 | 4,8 |
| 7 | `222096` | 63 | 116,4 | 7,3 |
| 8 | `223009` | 72 | 115,6 | 5,0 |
| 9 | `220080` | 69 | 114,9 | 5,5 |
| 10 | `222200` | 61 | 112,2 | 6,3 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/7971ec11c4430e936e8f86705323d614d177cfc2/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/7971ec11c4430e936e8f86705323d614d177cfc2/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/7971ec11c4430e936e8f86705323d614d177cfc2/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 9 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Lindenthal | Lindenthal | 216 | 28,3 |
| 2 | Altstadt/Nord | Innenstadt | 158 | 64,0 |
| 3 | Mülheim | Mülheim | 126 | 17,6 |
| 4 | Deutz | Innenstadt | 112 | 21,1 |
| 5 | Niehl | Nippes | 80 | 6,7 |
| 6 | Sülz | Lindenthal | 78 | 15,1 |
| 7 | Ehrenfeld | Ehrenfeld | 68 | 18,0 |
| 8 | Ossendorf | Ehrenfeld | 66 | 9,7 |
| 9 | Bickendorf | Ehrenfeld | 66 | 28,6 |
| 10 | Neustadt/Süd | Innenstadt | 65 | 22,7 |
| 11 | Poll | Porz | 60 | 11,6 |
| 12 | Müngersdorf | Lindenthal | 59 | 11,6 |
| 13 | Nippes | Nippes | 54 | 18,0 |
| 14 | Altstadt/Süd | Innenstadt | 50 | 21,6 |
| 15 | Kalk | Kalk | 48 | 16,5 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Lindenthal | 471 | 21,4 % | 11,3 |
| Innenstadt | 430 | 19,5 % | 26,2 |
| Mülheim | 281 | 12,8 % | 5,3 |
| Ehrenfeld | 268 | 12,2 % | 11,1 |
| Nippes | 258 | 11,7 % | 8,2 |
| Rodenkirchen | 177 | 8,0 % | 3,3 |
| Kalk | 172 | 7,8 % | 4,6 |
| Porz | 102 | 4,6 % | 1,3 |
| Chorweiler | 44 | 2,0 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/7971ec11c4430e936e8f86705323d614d177cfc2/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **08–09 Uhr** (956 Fahrten). Ø Strecke heute: **1.601 m** Luftlinie, Ø Geschwindigkeit: **8,9 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 5 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 218 | 230,2 | 1.741 | 1.803 | 9,8 | 7,3 |
| 01–02 Uhr | 118 | 159,0 | 1.955 | 1.939 | 9,8 | 8,4 |
| 02–03 Uhr | 82 | 92,2 | 2.210 | 1.944 | 6,8 | 6,5 |
| 03–04 Uhr | 60 | 74,5 | 2.048 | 1.935 | 9,7 | 8,4 |
| 04–05 Uhr | 73 | 64,0 | 1.874 | 1.919 | 7,8 | 6,7 |
| 05–06 Uhr | 96 | 96,0 | 1.566 | 1.625 | 7,3 | 5,7 |
| 06–07 Uhr | 305 | 230,8 | 1.552 | 1.459 | 9,3 | 7,1 |
| 07–08 Uhr | 806 | 561,0 | 1.496 | 1.648 | 8,9 | 8,4 |
| 08–09 Uhr | 956 | 677,0 | 1.666 | 1.674 | 8,6 | 7,3 |
| 09–10 Uhr | 896 | 658,6 | 1.630 | 1.645 | 9,2 | 7,7 |
| 10–11 Uhr | 590 | 509,6 | 1.589 | 1.547 | 9,0 | 7,4 |
| 11–12 Uhr | 462 | 657,8 | 1.277 | 1.554 | 8,8 | 7,2 |
| 12–13 Uhr | 0 | 763,0 | – | 1.526 | – | 7,1 |
| 13–14 Uhr | 0 | 920,2 | – | 1.522 | – | 6,8 |
| 14–15 Uhr | 0 | 820,2 | – | 1.612 | – | 7,3 |
| 15–16 Uhr | 0 | 945,0 | – | 1.600 | – | 6,2 |
| 16–17 Uhr | 0 | 1.035,4 | – | 1.591 | – | 6,9 |
| 17–18 Uhr | 0 | 1.170,4 | – | 1.732 | – | 6,9 |
| 18–19 Uhr | 0 | 1.072,4 | – | 1.619 | – | 7,2 |
| 19–20 Uhr | 0 | 925,8 | – | 1.573 | – | 6,7 |
| 20–21 Uhr | 0 | 728,4 | – | 1.564 | – | 6,9 |
| 21–22 Uhr | 0 | 605,0 | – | 1.595 | – | 7,0 |
| 22–23 Uhr | 0 | 490,6 | – | 1.690 | – | 7,3 |
| 23–24 Uhr | 0 | 328,8 | – | 1.632 | – | 6,7 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/7971ec11c4430e936e8f86705323d614d177cfc2/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 2159 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 2006 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 1756 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 1672 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 1611 | 1,5 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 1274 | 1,1 |
| 7 | Ehrenfeld ↔ Lindenthal | 1256 | 2,1 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 1221 | 1,2 |
| 9 | Ehrenfeld ↔ Neustadt/Nord | 1151 | 1,8 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 1105 | 1,6 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `223760` | Mülheim | 5,2 Tage |
| 2 | `223781` | Teufelsbergstraße/Kallbergstraße | 5,2 Tage |
| 3 | `225041` | Feuerbachstraße/Böcklinstr | 5,2 Tage |
| 4 | `223748` | Raderthal | 5,2 Tage |
| 5 | `220976` | Adolf-Menzel-Str./Lukas-Cranach-Str. | 5,2 Tage |
| 6 | `221059` | Anna-Lindh-Str. | 5,2 Tage |
| 7 | `224746` | Worringen | 5,2 Tage |
| 8 | `224766` | Klinik Merheim | 5,2 Tage |
| 9 | `221024` | Merkenich | 5,2 Tage |
| 10 | `221028` | Bensberger Marktweg / Penningsfelder Weg | 5,2 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/7971ec11c4430e936e8f86705323d614d177cfc2/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Do 17.12. | 4.662 | 7.461,7 | 98 | 2.357 | 146 |
| Mi 16.12. | 16.934 | 27.217,6 | 77 | 2.275 | 289 |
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
