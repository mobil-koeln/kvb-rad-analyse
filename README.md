# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-19.%20Dezember%202026%2C%2000%3A35%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 19. Dezember 2026, 00:35 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.231-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.231"> <img src="https://img.shields.io/badge/Fahrten%20heute-218-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 218"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/869ba600143c8957e0881bb5e3447bffa83216e6/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.231 |
| … davon an einer Station | 637 |
| … davon frei im Stadtgebiet abgestellt | 1.594 |
| … davon außerhalb der Kölner Stadtgrenze | 50 |
| Fahrten heute | 218 |
| Bewegte Räder heute | 205 |
| Gefahrene Strecke heute (Luftlinie) | 327,9 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.504 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 9,4 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,0 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 101.893 |
| Abrufe des Live-Feeds | 1.947 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/869ba600143c8957e0881bb5e3447bffa83216e6/docs/images/top-raeder.svg" width="800"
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
| 1 | `223097` | 1 | 4,5 | 4,5 |
| 2 | `223012` | 1 | 4,1 | 4,1 |
| 3 | `224121` | 1 | 3,8 | 3,8 |
| 4 | `222140` | 1 | 3,6 | 3,6 |
| 5 | `220054` | 2 | 3,5 | 2,0 |
| 6 | `222528` | 1 | 3,3 | 3,3 |
| 7 | `220447` | 1 | 3,3 | 3,3 |
| 8 | `221453` | 1 | 3,3 | 3,3 |
| 9 | `221804` | 1 | 3,1 | 3,1 |
| 10 | `222695` | 1 | 3,1 | 3,1 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222178` | 74 | 131,6 | 5,2 |
| 2 | `221993` | 74 | 131,3 | 5,7 |
| 3 | `222238` | 67 | 127,4 | 7,3 |
| 4 | `221198` | 69 | 126,2 | 4,8 |
| 5 | `224962` | 71 | 125,9 | 4,8 |
| 6 | `222225` | 74 | 125,7 | 5,4 |
| 7 | `220387` | 70 | 124,6 | 7,4 |
| 8 | `222116` | 70 | 124,1 | 6,2 |
| 9 | `224271` | 77 | 123,6 | 4,9 |
| 10 | `221047` | 74 | 123,0 | 5,1 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223009` | 97 | 161,1 | 5,0 |
| 2 | `224302` | 75 | 153,1 | 6,0 |
| 3 | `221705` | 86 | 149,7 | 5,5 |
| 4 | `222641` | 86 | 149,4 | 6,5 |
| 5 | `224678` | 94 | 149,1 | 4,8 |
| 6 | `224962` | 81 | 148,7 | 10,8 |
| 7 | `222712` | 85 | 147,7 | 5,5 |
| 8 | `224696` | 84 | 147,5 | 13,4 |
| 9 | `222178` | 88 | 147,0 | 5,2 |
| 10 | `221198` | 82 | 146,9 | 4,8 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223009` | 97 | 161,1 | 5,0 |
| 2 | `224302` | 75 | 153,1 | 6,0 |
| 3 | `221705` | 86 | 149,7 | 5,5 |
| 4 | `222641` | 86 | 149,4 | 6,5 |
| 5 | `224678` | 94 | 149,1 | 4,8 |
| 6 | `224962` | 81 | 148,7 | 10,8 |
| 7 | `222712` | 85 | 147,7 | 5,5 |
| 8 | `224696` | 84 | 147,5 | 13,4 |
| 9 | `222178` | 88 | 147,0 | 5,2 |
| 10 | `221198` | 82 | 146,9 | 4,8 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/869ba600143c8957e0881bb5e3447bffa83216e6/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/869ba600143c8957e0881bb5e3447bffa83216e6/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/869ba600143c8957e0881bb5e3447bffa83216e6/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 12 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Mülheim | Mülheim | 126 | 17,6 |
| 2 | Neuehrenfeld | Ehrenfeld | 105 | 41,4 |
| 3 | Ehrenfeld | Ehrenfeld | 99 | 26,2 |
| 4 | Niehl | Nippes | 98 | 8,2 |
| 5 | Sülz | Lindenthal | 96 | 18,6 |
| 6 | Altstadt/Nord | Innenstadt | 92 | 37,3 |
| 7 | Ossendorf | Ehrenfeld | 80 | 11,8 |
| 8 | Zollstock | Rodenkirchen | 77 | 15,3 |
| 9 | Neustadt/Süd | Innenstadt | 77 | 26,9 |
| 10 | Kalk | Kalk | 71 | 24,4 |
| 11 | Altstadt/Süd | Innenstadt | 68 | 29,4 |
| 12 | Nippes | Nippes | 66 | 22,0 |
| 13 | Deutz | Innenstadt | 66 | 12,4 |
| 14 | Neustadt/Nord | Innenstadt | 58 | 16,8 |
| 15 | Bickendorf | Ehrenfeld | 58 | 25,1 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Ehrenfeld | 372 | 17,1 % | 15,4 |
| Innenstadt | 361 | 16,6 % | 22,0 |
| Nippes | 310 | 14,2 % | 9,8 |
| Lindenthal | 285 | 13,1 % | 6,8 |
| Mülheim | 274 | 12,6 % | 5,2 |
| Kalk | 243 | 11,1 % | 6,4 |
| Rodenkirchen | 203 | 9,3 % | 3,7 |
| Porz | 90 | 4,1 % | 1,1 |
| Chorweiler | 43 | 2,0 % | 0,6 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/869ba600143c8957e0881bb5e3447bffa83216e6/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **00–01 Uhr** (218 Fahrten). Ø Strecke heute: **1.504 m** Luftlinie, Ø Geschwindigkeit: **9,4 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 7 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 218 | 233,0 | 1.504 | 1.767 | 9,4 | 7,3 |
| 01–02 Uhr | 0 | 149,3 | – | 1.957 | – | 8,2 |
| 02–03 Uhr | 0 | 93,8 | – | 2.047 | – | 6,9 |
| 03–04 Uhr | 0 | 73,2 | – | 2.015 | – | 8,8 |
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
| 17–18 Uhr | 0 | 1.224,3 | – | 1.702 | – | 6,7 |
| 18–19 Uhr | 0 | 1.136,0 | – | 1.627 | – | 6,7 |
| 19–20 Uhr | 0 | 969,6 | – | 1.580 | – | 6,6 |
| 20–21 Uhr | 0 | 761,4 | – | 1.573 | – | 6,8 |
| 21–22 Uhr | 0 | 622,7 | – | 1.624 | – | 7,1 |
| 22–23 Uhr | 0 | 517,1 | – | 1.707 | – | 7,3 |
| 23–24 Uhr | 0 | 378,1 | – | 1.667 | – | 7,2 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/869ba600143c8957e0881bb5e3447bffa83216e6/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 2902 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 2803 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 2569 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 2415 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 2265 | 1,5 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 1891 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Nord | 1777 | 1,8 |
| 8 | Ehrenfeld ↔ Lindenthal | 1706 | 2,2 |
| 9 | Altstadt/Nord ↔ Altstadt/Süd | 1681 | 1,2 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 1609 | 1,6 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `223880` | (H) Auguste-Kowalski-Str. | 6,7 Tage |
| 2 | `223908` | Gremberghoven | 6,7 Tage |
| 3 | `220052` | Longericher Str/Hansenstraße | 6,7 Tage |
| 4 | `224261` | Worringen | 6,7 Tage |
| 5 | `224262` | Klinik Merheim | 6,7 Tage |
| 6 | `221024` | Merkenich | 6,7 Tage |
| 7 | `221028` | Bensberger Marktweg / Penningsfelder Weg | 6,7 Tage |
| 8 | `221059` | Anna-Lindh-Str. | 6,7 Tage |
| 9 | `222623` | Anna-Lindh-Str. | 6,7 Tage |
| 10 | `222706` | Breslauer Str./Benfleetstraße | 6,7 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/869ba600143c8957e0881bb5e3447bffa83216e6/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Sa 19.12. | 218 | 327,9 | 8 | 2.219 | 8 |
| Fr 18.12. | 16.753 | 26.752,4 | 99 | 2.271 | 291 |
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
