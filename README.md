# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-17.%20Dezember%202026%2C%2012%3A27%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 17. Dezember 2026, 12:27 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.286-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.286"> <img src="https://img.shields.io/badge/Fahrten%20heute-5.162-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 5.162"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a2c8c153adc378c1c9e28c211ed5b82f41fea98c/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.286 |
| … davon an einer Station | 727 |
| … davon frei im Stadtgebiet abgestellt | 1.559 |
| … davon außerhalb der Kölner Stadtgrenze | 76 |
| Fahrten heute | 5.162 |
| Bewegte Räder heute | 1.609 |
| Gefahrene Strecke heute (Luftlinie) | 8.188,7 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.586 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,7 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,1 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 73.296 |
| Abrufe des Live-Feeds | 1.508 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a2c8c153adc378c1c9e28c211ed5b82f41fea98c/docs/images/top-raeder.svg" width="800"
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
| 1 | `222834` | 13 | 22,9 | 4,5 |
| 2 | `223954` | 8 | 21,9 | 6,0 |
| 3 | `220267` | 10 | 21,9 | 4,5 |
| 4 | `220658` | 8 | 21,1 | 6,0 |
| 5 | `224097` | 9 | 19,8 | 5,3 |
| 6 | `221460` | 11 | 19,5 | 3,1 |
| 7 | `223333` | 6 | 19,3 | 4,6 |
| 8 | `222465` | 6 | 19,1 | 5,2 |
| 9 | `224498` | 10 | 19,1 | 4,3 |
| 10 | `223151` | 10 | 18,6 | 4,4 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223990` | 53 | 95,7 | 4,8 |
| 2 | `222225` | 56 | 94,2 | 5,4 |
| 3 | `223469` | 51 | 92,8 | 5,5 |
| 4 | `222178` | 50 | 91,8 | 5,2 |
| 5 | `224008` | 55 | 89,8 | 5,9 |
| 6 | `224678` | 52 | 89,7 | 4,8 |
| 7 | `221460` | 55 | 89,4 | 4,9 |
| 8 | `222116` | 44 | 89,0 | 6,2 |
| 9 | `220042` | 49 | 88,9 | 5,1 |
| 10 | `221993` | 50 | 87,9 | 5,7 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 67 | 134,7 | 6,0 |
| 2 | `223924` | 78 | 125,6 | 5,3 |
| 3 | `224098` | 72 | 123,4 | 7,3 |
| 4 | `224678` | 74 | 122,6 | 4,8 |
| 5 | `222676` | 59 | 120,2 | 8,6 |
| 6 | `222096` | 64 | 117,5 | 7,3 |
| 7 | `223990` | 69 | 116,4 | 4,8 |
| 8 | `223009` | 72 | 115,6 | 5,0 |
| 9 | `220080` | 69 | 114,9 | 5,5 |
| 10 | `222712` | 61 | 113,8 | 5,5 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 67 | 134,7 | 6,0 |
| 2 | `223924` | 78 | 125,6 | 5,3 |
| 3 | `224098` | 72 | 123,4 | 7,3 |
| 4 | `224678` | 74 | 122,6 | 4,8 |
| 5 | `222676` | 59 | 120,2 | 8,6 |
| 6 | `222096` | 64 | 117,5 | 7,3 |
| 7 | `223990` | 69 | 116,4 | 4,8 |
| 8 | `223009` | 72 | 115,6 | 5,0 |
| 9 | `220080` | 69 | 114,9 | 5,5 |
| 10 | `222712` | 61 | 113,8 | 5,5 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a2c8c153adc378c1c9e28c211ed5b82f41fea98c/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a2c8c153adc378c1c9e28c211ed5b82f41fea98c/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a2c8c153adc378c1c9e28c211ed5b82f41fea98c/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 9 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Lindenthal | Lindenthal | 217 | 28,4 |
| 2 | Altstadt/Nord | Innenstadt | 160 | 64,8 |
| 3 | Mülheim | Mülheim | 120 | 16,8 |
| 4 | Deutz | Innenstadt | 114 | 21,5 |
| 5 | Sülz | Lindenthal | 84 | 16,3 |
| 6 | Niehl | Nippes | 80 | 6,7 |
| 7 | Bickendorf | Ehrenfeld | 72 | 31,2 |
| 8 | Ossendorf | Ehrenfeld | 68 | 10,0 |
| 9 | Müngersdorf | Lindenthal | 65 | 12,8 |
| 10 | Ehrenfeld | Ehrenfeld | 63 | 16,6 |
| 11 | Poll | Porz | 61 | 11,8 |
| 12 | Neustadt/Süd | Innenstadt | 55 | 19,2 |
| 13 | Kalk | Kalk | 52 | 17,9 |
| 14 | Neustadt/Nord | Innenstadt | 52 | 15,0 |
| 15 | Altstadt/Süd | Innenstadt | 51 | 22,0 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Lindenthal | 486 | 22,0 % | 11,7 |
| Innenstadt | 432 | 19,5 % | 26,3 |
| Mülheim | 271 | 12,3 % | 5,1 |
| Ehrenfeld | 267 | 12,1 % | 11,1 |
| Nippes | 249 | 11,3 % | 7,9 |
| Rodenkirchen | 181 | 8,2 % | 3,3 |
| Kalk | 178 | 8,1 % | 4,7 |
| Porz | 102 | 4,6 % | 1,3 |
| Chorweiler | 44 | 2,0 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a2c8c153adc378c1c9e28c211ed5b82f41fea98c/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **08–09 Uhr** (956 Fahrten). Ø Strecke heute: **1.586 m** Luftlinie, Ø Geschwindigkeit: **8,7 km/h**.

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
| 06–07 Uhr | 306 | 230,8 | 1.559 | 1.459 | 8,4 | 7,1 |
| 07–08 Uhr | 806 | 561,0 | 1.496 | 1.648 | 8,9 | 8,4 |
| 08–09 Uhr | 956 | 677,0 | 1.666 | 1.674 | 8,6 | 7,3 |
| 09–10 Uhr | 899 | 658,6 | 1.627 | 1.645 | 8,9 | 7,7 |
| 10–11 Uhr | 590 | 509,6 | 1.589 | 1.547 | 9,0 | 7,4 |
| 11–12 Uhr | 765 | 657,8 | 1.436 | 1.554 | 8,3 | 7,2 |
| 12–13 Uhr | 193 | 763,0 | 1.099 | 1.526 | 8,7 | 7,1 |
| 13–14 Uhr | 0 | 920,2 | – | 1.522 | – | 6,8 |
| 14–15 Uhr | 0 | 820,2 | – | 1.612 | – | 7,3 |
| 15–16 Uhr | 0 | 945,0 | – | 1.600 | – | 6,2 |
| 16–17 Uhr | 0 | 1.035,4 | – | 1.591 | – | 6,9 |
| 17–18 Uhr | 0 | 1.170,4 | – | 1.732 | – | 6,9 |
| 18–19 Uhr | 0 | 1.072,4 | – | 1.619 | – | 7,2 |
| 19–20 Uhr | 0 | 925,8 | – | 1.573 | – | 6,7 |
| 20–21 Uhr | 0 | 728,6 | – | 1.564 | – | 6,8 |
| 21–22 Uhr | 0 | 605,0 | – | 1.595 | – | 7,0 |
| 22–23 Uhr | 0 | 490,6 | – | 1.690 | – | 7,3 |
| 23–24 Uhr | 0 | 328,8 | – | 1.632 | – | 6,7 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a2c8c153adc378c1c9e28c211ed5b82f41fea98c/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 2187 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 2037 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 1771 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 1680 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 1624 | 1,5 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 1275 | 1,1 |
| 7 | Ehrenfeld ↔ Lindenthal | 1261 | 2,1 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 1225 | 1,2 |
| 9 | Ehrenfeld ↔ Neustadt/Nord | 1156 | 1,8 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 1108 | 1,6 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `220625` | Bensberger Marktweg / Penningsfelder Weg | 5,2 Tage |
| 2 | `225092` | Teufelsbergstraße/Kallbergstraße | 5,2 Tage |
| 3 | `29852` | Bickendorf | 5,2 Tage |
| 4 | `220000` | außerhalb Kölns | 5,2 Tage |
| 5 | `225041` | Feuerbachstraße/Böcklinstr | 5,2 Tage |
| 6 | `220035` | Rösrather Str./Gröppersgasse | 5,2 Tage |
| 7 | `220028` | Aldi Flittard | 5,2 Tage |
| 8 | `220024` | Klinik Merheim | 5,2 Tage |
| 9 | `225039` | Lindenthal | 5,2 Tage |
| 10 | `225035` | (H) Humboldtstr | 5,2 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a2c8c153adc378c1c9e28c211ed5b82f41fea98c/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Do 17.12. | 5.162 | 8.188,7 | 102 | 2.354 | 153 |
| Mi 16.12. | 16.935 | 27.221,9 | 77 | 2.275 | 289 |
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
