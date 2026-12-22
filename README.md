# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-22.%20Dezember%202026%2C%2006%3A37%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 22. Dezember 2026, 06:37 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.297-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.297"> <img src="https://img.shields.io/badge/Fahrten%20heute-641-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 641"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/b9e3cc2ee599d5ddba6d902e8a478434111fd89a/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.297 |
| … davon an einer Station | 664 |
| … davon frei im Stadtgebiet abgestellt | 1.633 |
| … davon außerhalb der Kölner Stadtgrenze | 50 |
| Fahrten heute | 641 |
| Bewegte Räder heute | 452 |
| Gefahrene Strecke heute (Luftlinie) | 1.135,0 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.771 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 9,3 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 6,7 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 139.372 |
| Abrufe des Live-Feeds | 2.898 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/b9e3cc2ee599d5ddba6d902e8a478434111fd89a/docs/images/top-raeder.svg" width="800"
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
| 1 | `221653` | 3 | 16,6 | 6,8 |
| 2 | `222962` | 3 | 13,7 | 5,4 |
| 3 | `223638` | 5 | 12,2 | 3,3 |
| 4 | `223005` | 3 | 8,9 | 4,0 |
| 5 | `222634` | 2 | 8,8 | 8,7 |
| 6 | `222521` | 2 | 8,7 | 6,0 |
| 7 | `223621` | 4 | 8,6 | 4,1 |
| 8 | `220945` | 3 | 8,1 | 4,1 |
| 9 | `223434` | 3 | 8,0 | 4,0 |
| 10 | `220613` | 3 | 7,9 | 3,9 |

</td>
<td valign="top">

<b>Diese Woche (KW 52)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224259` | 20 | 47,7 | 5,1 |
| 2 | `223638` | 26 | 46,4 | 3,6 |
| 3 | `224982` | 18 | 43,6 | 6,9 |
| 4 | `225083` | 19 | 39,5 | 3,6 |
| 5 | `220213` | 18 | 39,4 | 4,8 |
| 6 | `222518` | 14 | 38,5 | 6,1 |
| 7 | `221193` | 18 | 38,1 | 5,9 |
| 8 | `222388` | 22 | 37,5 | 4,1 |
| 9 | `223588` | 18 | 37,5 | 6,2 |
| 10 | `223045` | 23 | 37,3 | 3,3 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222800` | 112 | 222,1 | 6,2 |
| 2 | `222641` | 123 | 214,2 | 6,5 |
| 3 | `220150` | 118 | 203,5 | 7,1 |
| 4 | `224120` | 119 | 203,3 | 5,3 |
| 5 | `221705` | 116 | 202,9 | 6,8 |
| 6 | `220213` | 110 | 201,7 | 6,8 |
| 7 | `222178` | 117 | 201,6 | 5,2 |
| 8 | `225082` | 117 | 200,2 | 5,1 |
| 9 | `224249` | 120 | 199,5 | 5,1 |
| 10 | `224047` | 108 | 198,4 | 5,9 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222800` | 112 | 222,1 | 6,2 |
| 2 | `222641` | 123 | 214,2 | 6,5 |
| 3 | `220150` | 118 | 203,5 | 7,1 |
| 4 | `224120` | 119 | 203,3 | 5,3 |
| 5 | `221705` | 116 | 202,9 | 6,8 |
| 6 | `220213` | 110 | 201,7 | 6,8 |
| 7 | `222178` | 117 | 201,6 | 5,2 |
| 8 | `225082` | 117 | 200,2 | 5,1 |
| 9 | `224249` | 120 | 199,5 | 5,1 |
| 10 | `224047` | 108 | 198,4 | 5,9 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/b9e3cc2ee599d5ddba6d902e8a478434111fd89a/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/b9e3cc2ee599d5ddba6d902e8a478434111fd89a/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/b9e3cc2ee599d5ddba6d902e8a478434111fd89a/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Mülheim | Mülheim | 116 | 16,2 |
| 2 | Ehrenfeld | Ehrenfeld | 105 | 27,7 |
| 3 | Nippes | Nippes | 96 | 32,0 |
| 4 | Niehl | Nippes | 96 | 8,0 |
| 5 | Neuehrenfeld | Ehrenfeld | 94 | 37,1 |
| 6 | Kalk | Kalk | 92 | 31,6 |
| 7 | Altstadt/Nord | Innenstadt | 91 | 36,9 |
| 8 | Lindenthal | Lindenthal | 87 | 11,4 |
| 9 | Zollstock | Rodenkirchen | 82 | 16,3 |
| 10 | Sülz | Lindenthal | 76 | 14,7 |
| 11 | Deutz | Innenstadt | 73 | 13,8 |
| 12 | Ossendorf | Ehrenfeld | 73 | 10,7 |
| 13 | Altstadt/Süd | Innenstadt | 60 | 25,9 |
| 14 | Poll | Porz | 59 | 11,4 |
| 15 | Höhenhaus | Mülheim | 58 | 11,3 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Ehrenfeld | 360 | 16,0 % | 15,0 |
| Innenstadt | 323 | 14,4 % | 19,7 |
| Nippes | 319 | 14,2 % | 10,1 |
| Mülheim | 307 | 13,7 % | 5,8 |
| Lindenthal | 286 | 12,7 % | 6,9 |
| Kalk | 269 | 12,0 % | 7,1 |
| Rodenkirchen | 237 | 10,5 % | 4,4 |
| Porz | 106 | 4,7 % | 1,3 |
| Chorweiler | 40 | 1,8 % | 0,6 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/b9e3cc2ee599d5ddba6d902e8a478434111fd89a/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **00–01 Uhr** (206 Fahrten). Ø Strecke heute: **1.771 m** Luftlinie, Ø Geschwindigkeit: **9,3 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 10 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 206 | 284,0 | 1.800 | 1.828 | 9,0 | 7,2 |
| 01–02 Uhr | 133 | 188,1 | 2.063 | 1.907 | 9,7 | 8,0 |
| 02–03 Uhr | 51 | 124,3 | 2.033 | 1.999 | 9,6 | 7,0 |
| 03–04 Uhr | 53 | 93,3 | 1.972 | 1.972 | 8,9 | 7,8 |
| 04–05 Uhr | 51 | 75,7 | 1.672 | 1.881 | 9,3 | 7,1 |
| 05–06 Uhr | 70 | 95,8 | 1.653 | 1.652 | 9,9 | 6,5 |
| 06–07 Uhr | 77 | 209,7 | 1.047 | 1.473 | 9,3 | 6,7 |
| 07–08 Uhr | 0 | 517,4 | – | 1.586 | – | 8,3 |
| 08–09 Uhr | 0 | 627,7 | – | 1.658 | – | 7,2 |
| 09–10 Uhr | 0 | 631,1 | – | 1.632 | – | 7,7 |
| 10–11 Uhr | 0 | 531,1 | – | 1.563 | – | 7,2 |
| 11–12 Uhr | 0 | 652,0 | – | 1.547 | – | 6,9 |
| 12–13 Uhr | 0 | 768,6 | – | 1.507 | – | 7,1 |
| 13–14 Uhr | 0 | 919,4 | – | 1.516 | – | 6,7 |
| 14–15 Uhr | 0 | 881,8 | – | 1.573 | – | 6,9 |
| 15–16 Uhr | 0 | 994,2 | – | 1.586 | – | 6,5 |
| 16–17 Uhr | 0 | 1.057,0 | – | 1.601 | – | 6,5 |
| 17–18 Uhr | 0 | 1.144,3 | – | 1.681 | – | 6,4 |
| 18–19 Uhr | 0 | 1.072,9 | – | 1.622 | – | 6,6 |
| 19–20 Uhr | 0 | 918,1 | – | 1.579 | – | 6,4 |
| 20–21 Uhr | 0 | 727,6 | – | 1.573 | – | 6,8 |
| 21–22 Uhr | 0 | 587,3 | – | 1.620 | – | 6,8 |
| 22–23 Uhr | 0 | 497,1 | – | 1.689 | – | 7,2 |
| 23–24 Uhr | 0 | 381,7 | – | 1.683 | – | 6,7 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/b9e3cc2ee599d5ddba6d902e8a478434111fd89a/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 3716 | 1,5 |
| 2 | Altstadt/Nord ↔ Neustadt/Nord | 3627 | 1,1 |
| 3 | Lindenthal ↔ Sülz | 3578 | 1,2 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 3410 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 3158 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 2617 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 2589 | 1,8 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 2308 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 2251 | 1,7 |
| 10 | Ehrenfeld ↔ Lindenthal | 2165 | 2,2 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225092` | Teufelsbergstraße/Kallbergstraße | 10,0 Tage |
| 2 | `223665` | Longericher Str/Hansenstraße | 10,0 Tage |
| 3 | `220956` | Birkenweg (H) | 10,0 Tage |
| 4 | `223713` | Teufelsbergstraße/Kallbergstraße | 10,0 Tage |
| 5 | `223620` | Teufelsbergstraße/Kallbergstraße | 10,0 Tage |
| 6 | `223602` | Bhf Stümpen - KVB | 10,0 Tage |
| 7 | `220893` | Birkenweg (H) | 10,0 Tage |
| 8 | `223573` | Mülheim | 10,0 Tage |
| 9 | `223579` | Bhf Stümpen - KVB | 10,0 Tage |
| 10 | `223582` | (H) Merkenich Mitte (R) | 10,0 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/b9e3cc2ee599d5ddba6d902e8a478434111fd89a/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Di 22.12. | 641 | 1.135,0 | 4 | 2.300 | 81 |
| Mo 21.12. | 13.792 | 21.337,7 | 125 | 2.235 | 291 |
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
