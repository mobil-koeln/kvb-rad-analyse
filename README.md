# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-16.%20Dezember%202026%2C%2019%3A36%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 16. Dezember 2026, 19:36 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.196-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.196"> <img src="https://img.shields.io/badge/Fahrten%20heute-13.698-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 13.698"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/caf191239edb704ce1037640eaacfbcb3a2eb2a2/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.196 |
| … davon an einer Station | 660 |
| … davon frei im Stadtgebiet abgestellt | 1.536 |
| … davon außerhalb der Kölner Stadtgrenze | 73 |
| Fahrten heute | 13.698 |
| Bewegte Räder heute | 1.882 |
| Gefahrene Strecke heute (Luftlinie) | 21.896,3 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.599 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,6 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,2 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 64.896 |
| Abrufe des Live-Feeds | 1.303 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/caf191239edb704ce1037640eaacfbcb3a2eb2a2/docs/images/top-raeder.svg" width="800"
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
| 1 | `222200` | 19 | 40,3 | 4,9 |
| 2 | `224455` | 16 | 36,3 | 6,8 |
| 3 | `223732` | 18 | 36,1 | 5,4 |
| 4 | `220507` | 17 | 33,8 | 3,2 |
| 5 | `221839` | 18 | 33,0 | 3,4 |
| 6 | `224696` | 9 | 32,5 | 13,4 |
| 7 | `221918` | 25 | 32,5 | 3,9 |
| 8 | `222116` | 19 | 32,3 | 5,1 |
| 9 | `220927` | 16 | 32,1 | 4,6 |
| 10 | `223766` | 19 | 32,0 | 3,7 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223351` | 51 | 86,3 | 4,8 |
| 2 | `223990` | 48 | 85,2 | 4,8 |
| 3 | `222178` | 42 | 82,0 | 5,2 |
| 4 | `224302` | 40 | 81,8 | 6,0 |
| 5 | `220042` | 42 | 81,3 | 5,1 |
| 6 | `223469` | 43 | 80,1 | 5,5 |
| 7 | `224943` | 44 | 80,0 | 4,2 |
| 8 | `224008` | 50 | 79,0 | 5,9 |
| 9 | `224550` | 45 | 78,9 | 5,5 |
| 10 | `223686` | 43 | 78,8 | 4,5 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 65 | 129,6 | 6,0 |
| 2 | `224678` | 67 | 110,6 | 4,8 |
| 3 | `223924` | 69 | 108,9 | 5,3 |
| 4 | `222676` | 51 | 108,8 | 8,6 |
| 5 | `222740` | 67 | 106,6 | 4,3 |
| 6 | `223990` | 64 | 105,9 | 4,8 |
| 7 | `223009` | 67 | 104,5 | 5,0 |
| 8 | `224098` | 64 | 104,1 | 4,9 |
| 9 | `222096` | 54 | 103,7 | 7,3 |
| 10 | `224532` | 60 | 102,4 | 4,9 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 65 | 129,6 | 6,0 |
| 2 | `224678` | 67 | 110,6 | 4,8 |
| 3 | `223924` | 69 | 108,9 | 5,3 |
| 4 | `222676` | 51 | 108,8 | 8,6 |
| 5 | `222740` | 67 | 106,6 | 4,3 |
| 6 | `223990` | 64 | 105,9 | 4,8 |
| 7 | `223009` | 67 | 104,5 | 5,0 |
| 8 | `224098` | 64 | 104,1 | 4,9 |
| 9 | `222096` | 54 | 103,7 | 7,3 |
| 10 | `224532` | 60 | 102,4 | 4,9 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/caf191239edb704ce1037640eaacfbcb3a2eb2a2/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/caf191239edb704ce1037640eaacfbcb3a2eb2a2/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/caf191239edb704ce1037640eaacfbcb3a2eb2a2/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 11 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Neustadt/Nord | Innenstadt | 122 | 35,3 |
| 2 | Mülheim | Mülheim | 117 | 16,3 |
| 3 | Altstadt/Nord | Innenstadt | 106 | 42,9 |
| 4 | Ehrenfeld | Ehrenfeld | 93 | 24,6 |
| 5 | Neustadt/Süd | Innenstadt | 84 | 29,3 |
| 6 | Deutz | Innenstadt | 80 | 15,1 |
| 7 | Altstadt/Süd | Innenstadt | 77 | 33,3 |
| 8 | Niehl | Nippes | 77 | 6,4 |
| 9 | Sülz | Lindenthal | 74 | 14,3 |
| 10 | Ossendorf | Ehrenfeld | 72 | 10,6 |
| 11 | Nippes | Nippes | 66 | 22,0 |
| 12 | Kalk | Kalk | 66 | 22,7 |
| 13 | Zollstock | Rodenkirchen | 61 | 12,1 |
| 14 | Bickendorf | Ehrenfeld | 61 | 26,4 |
| 15 | Poll | Porz | 61 | 11,8 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 469 | 22,1 % | 28,6 |
| Ehrenfeld | 305 | 14,4 % | 12,7 |
| Lindenthal | 279 | 13,2 % | 6,7 |
| Mülheim | 271 | 12,8 % | 5,1 |
| Nippes | 255 | 12,0 % | 8,1 |
| Kalk | 206 | 9,7 % | 5,5 |
| Rodenkirchen | 191 | 9,0 % | 3,5 |
| Porz | 102 | 4,8 % | 1,3 |
| Chorweiler | 43 | 2,0 % | 0,6 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/caf191239edb704ce1037640eaacfbcb3a2eb2a2/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **17–18 Uhr** (1.527 Fahrten). Ø Strecke heute: **1.599 m** Luftlinie, Ø Geschwindigkeit: **7,6 km/h**.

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
| 08–09 Uhr | 983 | 600,0 | 1.685 | 1.670 | 7,4 | 7,7 |
| 09–10 Uhr | 851 | 610,2 | 1.721 | 1.618 | 7,8 | 7,9 |
| 10–11 Uhr | 613 | 483,8 | 1.612 | 1.527 | 7,7 | 7,2 |
| 11–12 Uhr | 782 | 626,2 | 1.510 | 1.567 | 7,6 | 7,3 |
| 12–13 Uhr | 902 | 728,2 | 1.520 | 1.528 | 7,1 | 7,1 |
| 13–14 Uhr | 1.024 | 893,5 | 1.495 | 1.528 | 7,1 | 7,1 |
| 14–15 Uhr | 983 | 779,2 | 1.536 | 1.635 | 7,3 | 7,4 |
| 15–16 Uhr | 1.168 | 888,5 | 1.554 | 1.615 | 7,0 | 6,2 |
| 16–17 Uhr | 1.334 | 960,0 | 1.614 | 1.582 | 7,3 | 6,9 |
| 17–18 Uhr | 1.527 | 1.079,5 | 1.687 | 1.747 | 7,8 | 7,0 |
| 18–19 Uhr | 1.368 | 993,2 | 1.606 | 1.623 | 8,4 | 7,2 |
| 19–20 Uhr | 456 | 872,8 | 1.338 | 1.570 | 9,2 | 6,7 |
| 20–21 Uhr | 0 | 688,0 | – | 1.578 | – | 6,9 |
| 21–22 Uhr | 0 | 583,2 | – | 1.578 | – | 6,8 |
| 22–23 Uhr | 0 | 470,0 | – | 1.669 | – | 7,4 |
| 23–24 Uhr | 0 | 322,0 | – | 1.663 | – | 7,0 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/caf191239edb704ce1037640eaacfbcb3a2eb2a2/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 1949 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 1817 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 1564 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 1517 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 1459 | 1,5 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 1137 | 1,1 |
| 7 | Ehrenfeld ↔ Lindenthal | 1115 | 2,2 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 1111 | 1,2 |
| 9 | Ehrenfeld ↔ Neustadt/Nord | 1039 | 1,8 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 1005 | 1,6 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `220000` | außerhalb Kölns | 4,5 Tage |
| 2 | `224090` | Teufelsbergstraße/Kallbergstraße | 4,5 Tage |
| 3 | `224095` | Adolf-Menzel-Str./Lukas-Cranach-Str. | 4,5 Tage |
| 4 | `221024` | Merkenich | 4,5 Tage |
| 5 | `221028` | Bensberger Marktweg / Penningsfelder Weg | 4,5 Tage |
| 6 | `224135` | Klinik Merheim | 4,5 Tage |
| 7 | `224142` | Mengenich, Heinrich-Mann-Straße | 4,5 Tage |
| 8 | `224082` | (H) Merkenich Mitte (R) | 4,5 Tage |
| 9 | `224071` | DLR | 4,5 Tage |
| 10 | `224040` | Bhf Stümpen - KVB | 4,5 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/caf191239edb704ce1037640eaacfbcb3a2eb2a2/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Mi 16.12. | 13.698 | 21.896,3 | 73 | 2.277 | 237 |
| Di 15.12. | 16.748 | 26.883,1 | 91 | 2.324 | 289 |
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
