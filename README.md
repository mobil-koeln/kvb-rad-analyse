# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-22.%20Dezember%202026%2C%2017%3A47%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 22. Dezember 2026, 17:47 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.068-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.068"> <img src="https://img.shields.io/badge/Fahrten%20heute-9.969-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 9.969"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a2a1ada6a1d7b801574f99fa3415cc80f160dfd9/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.068 |
| … davon an einer Station | 765 |
| … davon frei im Stadtgebiet abgestellt | 1.303 |
| … davon außerhalb der Kölner Stadtgrenze | 45 |
| Fahrten heute | 9.969 |
| Bewegte Räder heute | 1.695 |
| Gefahrene Strecke heute (Luftlinie) | 15.498,6 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.555 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,8 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,7 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 148.719 |
| Abrufe des Live-Feeds | 3.033 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a2a1ada6a1d7b801574f99fa3415cc80f160dfd9/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Di, 22. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223621` | 14 | 31,5 | 5,1 |
| 2 | `223151` | 15 | 30,8 | 3,9 |
| 3 | `221653` | 9 | 30,6 | 6,8 |
| 4 | `222962` | 12 | 29,9 | 5,4 |
| 5 | `223434` | 16 | 29,9 | 4,0 |
| 6 | `221956` | 15 | 29,7 | 5,7 |
| 7 | `224132` | 11 | 29,3 | 7,3 |
| 8 | `223005` | 13 | 29,1 | 4,3 |
| 9 | `224328` | 14 | 28,4 | 5,2 |
| 10 | `224603` | 19 | 28,4 | 3,4 |

</td>
<td valign="top">

<b>Diese Woche (KW 52)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220213` | 31 | 60,7 | 4,8 |
| 2 | `224982` | 25 | 58,2 | 6,9 |
| 3 | `223638` | 32 | 57,0 | 3,6 |
| 4 | `223151` | 32 | 56,5 | 5,3 |
| 5 | `225083` | 30 | 56,5 | 3,6 |
| 6 | `225105` | 32 | 53,8 | 4,7 |
| 7 | `223621` | 29 | 53,5 | 5,1 |
| 8 | `224084` | 22 | 53,4 | 4,8 |
| 9 | `224259` | 26 | 53,3 | 5,1 |
| 10 | `223124` | 23 | 51,9 | 6,5 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222800` | 118 | 230,1 | 6,2 |
| 2 | `222641` | 130 | 223,9 | 6,5 |
| 3 | `220213` | 123 | 223,1 | 6,8 |
| 4 | `225082` | 129 | 217,0 | 5,1 |
| 5 | `224249` | 132 | 212,5 | 5,1 |
| 6 | `222126` | 117 | 209,9 | 5,3 |
| 7 | `220150` | 123 | 209,8 | 7,1 |
| 8 | `221705` | 120 | 208,7 | 6,8 |
| 9 | `225105` | 126 | 208,0 | 7,7 |
| 10 | `222225` | 115 | 207,9 | 6,4 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222800` | 118 | 230,1 | 6,2 |
| 2 | `222641` | 130 | 223,9 | 6,5 |
| 3 | `220213` | 123 | 223,1 | 6,8 |
| 4 | `225082` | 129 | 217,0 | 5,1 |
| 5 | `224249` | 132 | 212,5 | 5,1 |
| 6 | `222126` | 117 | 209,9 | 5,3 |
| 7 | `220150` | 123 | 209,8 | 7,1 |
| 8 | `221705` | 120 | 208,7 | 6,8 |
| 9 | `225105` | 126 | 208,0 | 7,7 |
| 10 | `222225` | 115 | 207,9 | 6,4 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a2a1ada6a1d7b801574f99fa3415cc80f160dfd9/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a2a1ada6a1d7b801574f99fa3415cc80f160dfd9/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a2a1ada6a1d7b801574f99fa3415cc80f160dfd9/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 154 | 62,4 |
| 2 | Müngersdorf | Lindenthal | 146 | 28,8 |
| 3 | Mülheim | Mülheim | 124 | 17,3 |
| 4 | Niehl | Nippes | 84 | 7,0 |
| 5 | Deutz | Innenstadt | 81 | 15,3 |
| 6 | Ossendorf | Ehrenfeld | 77 | 11,3 |
| 7 | Kalk | Kalk | 74 | 25,4 |
| 8 | Sülz | Lindenthal | 62 | 12,0 |
| 9 | Neustadt/Nord | Innenstadt | 60 | 17,3 |
| 10 | Poll | Porz | 59 | 11,4 |
| 11 | Braunsfeld | Lindenthal | 58 | 33,9 |
| 12 | Ehrenfeld | Ehrenfeld | 56 | 14,8 |
| 13 | Höhenhaus | Mülheim | 51 | 9,9 |
| 14 | Altstadt/Süd | Innenstadt | 51 | 22,0 |
| 15 | Neustadt/Süd | Innenstadt | 48 | 16,8 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 394 | 19,5 % | 24,0 |
| Lindenthal | 342 | 16,9 % | 8,2 |
| Mülheim | 304 | 15,0 % | 5,8 |
| Ehrenfeld | 245 | 12,1 % | 10,2 |
| Nippes | 235 | 11,6 % | 7,4 |
| Kalk | 221 | 10,9 % | 5,9 |
| Rodenkirchen | 137 | 6,8 % | 2,5 |
| Porz | 104 | 5,1 % | 1,3 |
| Chorweiler | 41 | 2,0 % | 0,6 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a2a1ada6a1d7b801574f99fa3415cc80f160dfd9/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **16–17 Uhr** (1.226 Fahrten). Ø Strecke heute: **1.555 m** Luftlinie, Ø Geschwindigkeit: **7,8 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 10 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 206 | 284,0 | 1.800 | 1.828 | 9,0 | 7,2 |
| 01–02 Uhr | 134 | 188,1 | 2.055 | 1.907 | 7,7 | 8,0 |
| 02–03 Uhr | 52 | 124,3 | 2.084 | 1.999 | 5,6 | 7,0 |
| 03–04 Uhr | 53 | 93,3 | 1.972 | 1.972 | 8,9 | 7,8 |
| 04–05 Uhr | 51 | 75,7 | 1.672 | 1.881 | 9,3 | 7,1 |
| 05–06 Uhr | 72 | 95,8 | 1.623 | 1.652 | 6,2 | 6,5 |
| 06–07 Uhr | 189 | 209,7 | 1.497 | 1.473 | 9,5 | 6,7 |
| 07–08 Uhr | 621 | 517,4 | 1.631 | 1.586 | 9,5 | 8,3 |
| 08–09 Uhr | 710 | 627,7 | 1.550 | 1.658 | 8,7 | 7,2 |
| 09–10 Uhr | 676 | 631,2 | 1.461 | 1.632 | 7,9 | 7,5 |
| 10–11 Uhr | 641 | 531,1 | 1.571 | 1.563 | 8,1 | 7,2 |
| 11–12 Uhr | 846 | 652,1 | 1.440 | 1.546 | 7,4 | 6,8 |
| 12–13 Uhr | 876 | 768,6 | 1.442 | 1.507 | 7,3 | 7,1 |
| 13–14 Uhr | 994 | 919,7 | 1.448 | 1.517 | 7,2 | 6,5 |
| 14–15 Uhr | 899 | 881,8 | 1.449 | 1.573 | 6,8 | 6,9 |
| 15–16 Uhr | 1.063 | 994,3 | 1.508 | 1.586 | 7,2 | 6,5 |
| 16–17 Uhr | 1.226 | 1.057,2 | 1.772 | 1.600 | 8,1 | 6,4 |
| 17–18 Uhr | 660 | 1.144,7 | 1.587 | 1.681 | 8,9 | 6,2 |
| 18–19 Uhr | 0 | 1.072,9 | – | 1.622 | – | 6,6 |
| 19–20 Uhr | 0 | 918,3 | – | 1.579 | – | 6,3 |
| 20–21 Uhr | 0 | 727,8 | – | 1.573 | – | 6,7 |
| 21–22 Uhr | 0 | 587,4 | – | 1.620 | – | 6,7 |
| 22–23 Uhr | 0 | 497,2 | – | 1.689 | – | 7,1 |
| 23–24 Uhr | 0 | 381,8 | – | 1.684 | – | 6,6 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a2a1ada6a1d7b801574f99fa3415cc80f160dfd9/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Altstadt/Nord ↔ Neustadt/Nord | 3942 | 1,1 |
| 2 | Lindenthal ↔ Neustadt/Süd | 3915 | 1,5 |
| 3 | Lindenthal ↔ Sülz | 3775 | 1,2 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 3636 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 3335 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 2808 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 2718 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 2478 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 2385 | 1,7 |
| 10 | Ehrenfeld ↔ Lindenthal | 2290 | 2,2 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225035` | (H) Humboldtstr | 10,4 Tage |
| 2 | `29852` | Bickendorf | 10,4 Tage |
| 3 | `224144` | Lindweiler | 10,4 Tage |
| 4 | `225010` | Klettenberg | 10,4 Tage |
| 5 | `224142` | Mengenich, Heinrich-Mann-Straße | 10,4 Tage |
| 6 | `224994` | Bhf Stümpen - KVB | 10,4 Tage |
| 7 | `221059` | Anna-Lindh-Str. | 10,4 Tage |
| 8 | `224127` | Aldi Sürth | 10,4 Tage |
| 9 | `221245` | Teufelsbergstraße/Kallbergstraße | 10,4 Tage |
| 10 | `224090` | Teufelsbergstraße/Kallbergstraße | 10,4 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a2a1ada6a1d7b801574f99fa3415cc80f160dfd9/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Di 22.12. | 9.969 | 15.498,6 | 136 | 2.230 | 216 |
| Mo 21.12. | 13.811 | 21.381,2 | 125 | 2.235 | 291 |
| So 20.12. | 10.583 | 18.294,2 | 120 | 2.271 | 293 |
| Sa 19.12. | 12.631 | 20.274,4 | 90 | 2.242 | 294 |
| Fr 18.12. | 16.803 | 26.846,2 | 99 | 2.271 | 291 |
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
