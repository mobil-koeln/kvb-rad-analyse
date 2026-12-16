# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-16.%20Dezember%202026%2C%2016%3A30%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 16. Dezember 2026, 16:30 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.144-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.144"> <img src="https://img.shields.io/badge/Fahrten%20heute-9.378-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 9.378"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/adcd3bacd869b0fb71f629d98d7478f490daf855/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.144 |
| … davon an einer Station | 705 |
| … davon frei im Stadtgebiet abgestellt | 1.439 |
| … davon außerhalb der Kölner Stadtgrenze | 75 |
| Fahrten heute | 9.378 |
| Bewegte Räder heute | 1.748 |
| Gefahrene Strecke heute (Luftlinie) | 14.803,2 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.578 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,8 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,2 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 60.574 |
| Abrufe des Live-Feeds | 1.265 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/adcd3bacd869b0fb71f629d98d7478f490daf855/docs/images/top-raeder.svg" width="800"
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
| 1 | `223870` | 12 | 28,6 | 4,6 |
| 2 | `224674` | 16 | 28,4 | 3,0 |
| 3 | `224455` | 12 | 27,7 | 6,8 |
| 4 | `221839` | 15 | 27,2 | 3,4 |
| 5 | `223246` | 14 | 27,2 | 4,5 |
| 6 | `223732` | 12 | 25,9 | 5,4 |
| 7 | `223797` | 14 | 25,3 | 3,8 |
| 8 | `220676` | 16 | 25,1 | 4,6 |
| 9 | `222056` | 10 | 24,7 | 5,2 |
| 10 | `223766` | 17 | 24,7 | 3,1 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220042` | 42 | 81,3 | 5,1 |
| 2 | `223990` | 45 | 79,2 | 4,8 |
| 3 | `223351` | 45 | 78,0 | 4,8 |
| 4 | `222178` | 39 | 75,2 | 5,0 |
| 5 | `220262` | 35 | 74,7 | 7,2 |
| 6 | `223246` | 40 | 74,6 | 5,0 |
| 7 | `224302` | 36 | 73,2 | 6,0 |
| 8 | `222128` | 39 | 73,0 | 6,4 |
| 9 | `224943` | 41 | 72,6 | 4,2 |
| 10 | `223686` | 38 | 72,1 | 4,5 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 61 | 121,0 | 6,0 |
| 2 | `223924` | 67 | 106,5 | 5,3 |
| 3 | `222676` | 49 | 105,2 | 8,6 |
| 4 | `224678` | 61 | 102,0 | 4,8 |
| 5 | `222740` | 65 | 101,6 | 4,3 |
| 6 | `223009` | 65 | 100,5 | 5,0 |
| 7 | `223990` | 61 | 99,9 | 4,8 |
| 8 | `224532` | 59 | 99,1 | 4,9 |
| 9 | `220945` | 54 | 98,7 | 4,9 |
| 10 | `224120` | 62 | 98,4 | 5,0 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 61 | 121,0 | 6,0 |
| 2 | `223924` | 67 | 106,5 | 5,3 |
| 3 | `222676` | 49 | 105,2 | 8,6 |
| 4 | `224678` | 61 | 102,0 | 4,8 |
| 5 | `222740` | 65 | 101,6 | 4,3 |
| 6 | `223009` | 65 | 100,5 | 5,0 |
| 7 | `223990` | 61 | 99,9 | 4,8 |
| 8 | `224532` | 59 | 99,1 | 4,9 |
| 9 | `220945` | 54 | 98,7 | 4,9 |
| 10 | `224120` | 62 | 98,4 | 5,0 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/adcd3bacd869b0fb71f629d98d7478f490daf855/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/adcd3bacd869b0fb71f629d98d7478f490daf855/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/adcd3bacd869b0fb71f629d98d7478f490daf855/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 12 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 154 | 62,4 |
| 2 | Mülheim | Mülheim | 112 | 15,6 |
| 3 | Deutz | Innenstadt | 87 | 16,4 |
| 4 | Neustadt/Süd | Innenstadt | 87 | 30,4 |
| 5 | Ehrenfeld | Ehrenfeld | 83 | 21,9 |
| 6 | Neustadt/Nord | Innenstadt | 79 | 22,8 |
| 7 | Sülz | Lindenthal | 78 | 15,1 |
| 8 | Niehl | Nippes | 77 | 6,4 |
| 9 | Ossendorf | Ehrenfeld | 70 | 10,3 |
| 10 | Kalk | Kalk | 68 | 23,4 |
| 11 | Poll | Porz | 62 | 12,0 |
| 12 | Altstadt/Süd | Innenstadt | 62 | 26,8 |
| 13 | Lindenthal | Lindenthal | 60 | 7,9 |
| 14 | Müngersdorf | Lindenthal | 60 | 11,8 |
| 15 | Bickendorf | Ehrenfeld | 57 | 24,7 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 469 | 22,7 % | 28,6 |
| Lindenthal | 316 | 15,3 % | 7,6 |
| Ehrenfeld | 279 | 13,5 % | 11,6 |
| Mülheim | 257 | 12,4 % | 4,9 |
| Nippes | 237 | 11,5 % | 7,5 |
| Kalk | 193 | 9,3 % | 5,1 |
| Rodenkirchen | 172 | 8,3 % | 3,2 |
| Porz | 101 | 4,9 % | 1,3 |
| Chorweiler | 45 | 2,2 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/adcd3bacd869b0fb71f629d98d7478f490daf855/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **15–16 Uhr** (1.142 Fahrten). Ø Strecke heute: **1.578 m** Luftlinie, Ø Geschwindigkeit: **7,8 km/h**.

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
| 07–08 Uhr | 890 | 478,5 | 1.665 | 1.641 | 8,5 | 8,7 |
| 08–09 Uhr | 982 | 600,0 | 1.683 | 1.670 | 7,6 | 7,7 |
| 09–10 Uhr | 850 | 610,2 | 1.723 | 1.618 | 8,1 | 7,9 |
| 10–11 Uhr | 613 | 483,8 | 1.612 | 1.527 | 7,7 | 7,2 |
| 11–12 Uhr | 782 | 626,2 | 1.510 | 1.567 | 7,6 | 7,3 |
| 12–13 Uhr | 902 | 728,2 | 1.520 | 1.528 | 7,1 | 7,1 |
| 13–14 Uhr | 1.022 | 893,5 | 1.496 | 1.528 | 7,3 | 7,1 |
| 14–15 Uhr | 979 | 779,2 | 1.535 | 1.635 | 7,6 | 7,4 |
| 15–16 Uhr | 1.142 | 888,5 | 1.538 | 1.615 | 8,0 | 6,2 |
| 16–17 Uhr | 399 | 960,0 | 1.290 | 1.582 | 9,3 | 6,9 |
| 17–18 Uhr | 0 | 1.079,5 | – | 1.747 | – | 7,0 |
| 18–19 Uhr | 0 | 993,2 | – | 1.623 | – | 7,2 |
| 19–20 Uhr | 0 | 872,5 | – | 1.570 | – | 6,8 |
| 20–21 Uhr | 0 | 687,8 | – | 1.578 | – | 7,1 |
| 21–22 Uhr | 0 | 583,2 | – | 1.578 | – | 6,8 |
| 22–23 Uhr | 0 | 470,0 | – | 1.669 | – | 7,4 |
| 23–24 Uhr | 0 | 322,0 | – | 1.663 | – | 7,0 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/adcd3bacd869b0fb71f629d98d7478f490daf855/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 1843 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 1733 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 1431 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 1388 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 1351 | 1,5 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 1062 | 1,1 |
| 7 | Ehrenfeld ↔ Lindenthal | 1051 | 2,2 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 1017 | 1,2 |
| 9 | Ehrenfeld ↔ Neustadt/Nord | 937 | 1,8 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 915 | 1,7 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `220000` | außerhalb Kölns | 4,4 Tage |
| 2 | `225041` | Feuerbachstraße/Böcklinstr | 4,4 Tage |
| 3 | `29852` | Bickendorf | 4,4 Tage |
| 4 | `220028` | Aldi Flittard | 4,4 Tage |
| 5 | `220024` | Klinik Merheim | 4,4 Tage |
| 6 | `224079` | Brück | 4,4 Tage |
| 7 | `224082` | (H) Merkenich Mitte (R) | 4,4 Tage |
| 8 | `224090` | Teufelsbergstraße/Kallbergstraße | 4,4 Tage |
| 9 | `224095` | Adolf-Menzel-Str./Lukas-Cranach-Str. | 4,4 Tage |
| 10 | `223995` | Fühlinger See/Stallagsbergweg | 4,4 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/adcd3bacd869b0fb71f629d98d7478f490daf855/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Mi 16.12. | 9.378 | 14.803,2 | 66 | 2.304 | 199 |
| Di 15.12. | 16.746 | 26.878,9 | 91 | 2.324 | 289 |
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
