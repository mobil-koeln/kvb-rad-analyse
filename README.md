# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-16.%20Dezember%202026%2C%2001%3A09%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 16. Dezember 2026, 01:09 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.386-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.386"> <img src="https://img.shields.io/badge/Fahrten%20heute-166-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 166"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a67e1ce7664de8e680b3d811de0f91cf8f30dd7f/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.386 |
| … davon an einer Station | 584 |
| … davon frei im Stadtgebiet abgestellt | 1.802 |
| … davon außerhalb der Kölner Stadtgrenze | 72 |
| Fahrten heute | 166 |
| Bewegte Räder heute | 141 |
| Gefahrene Strecke heute (Luftlinie) | 248,1 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.495 m |
| Typische Fahrzeit heute (Median, geschätzt) | 5 min |
| Ø Geschwindigkeit heute (Luftlinie) | 10,6 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,3 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 51.341 |
| Abrufe des Live-Feeds | 1.080 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a67e1ce7664de8e680b3d811de0f91cf8f30dd7f/docs/images/top-raeder.svg" width="800"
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
| 1 | `221955` | 5 | 6,6 | 1,5 |
| 2 | `222784` | 1 | 6,6 | 6,6 |
| 3 | `224121` | 2 | 6,3 | 4,2 |
| 4 | `222439` | 2 | 5,8 | 5,0 |
| 5 | `222605` | 2 | 5,7 | 3,4 |
| 6 | `224024` | 4 | 5,3 | 1,7 |
| 7 | `224929` | 1 | 5,0 | 5,0 |
| 8 | `223536` | 1 | 4,9 | 4,9 |
| 9 | `220949` | 1 | 4,5 | 4,5 |
| 10 | `224417` | 2 | 4,3 | 3,2 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220042` | 36 | 70,4 | 4,5 |
| 2 | `220262` | 32 | 67,2 | 7,2 |
| 3 | `222100` | 45 | 62,7 | 4,7 |
| 4 | `220206` | 36 | 62,2 | 4,4 |
| 5 | `223686` | 32 | 61,8 | 4,5 |
| 6 | `224302` | 28 | 60,5 | 6,0 |
| 7 | `223990` | 33 | 59,7 | 4,8 |
| 8 | `222024` | 29 | 59,3 | 6,2 |
| 9 | `223351` | 33 | 57,7 | 4,8 |
| 10 | `223469` | 25 | 57,1 | 5,5 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 53 | 108,3 | 6,0 |
| 2 | `222641` | 52 | 94,5 | 6,5 |
| 3 | `223924` | 56 | 91,3 | 5,3 |
| 4 | `221515` | 49 | 90,5 | 4,4 |
| 5 | `224450` | 49 | 90,3 | 6,3 |
| 6 | `222100` | 65 | 89,3 | 4,7 |
| 7 | `224120` | 51 | 87,0 | 5,0 |
| 8 | `222676` | 41 | 86,9 | 8,6 |
| 9 | `221642` | 48 | 86,4 | 6,0 |
| 10 | `223009` | 57 | 86,0 | 5,0 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 53 | 108,3 | 6,0 |
| 2 | `222641` | 52 | 94,5 | 6,5 |
| 3 | `223924` | 56 | 91,3 | 5,3 |
| 4 | `221515` | 49 | 90,5 | 4,4 |
| 5 | `224450` | 49 | 90,3 | 6,3 |
| 6 | `222100` | 65 | 89,3 | 4,7 |
| 7 | `224120` | 51 | 87,0 | 5,0 |
| 8 | `222676` | 41 | 86,9 | 8,6 |
| 9 | `221642` | 48 | 86,4 | 6,0 |
| 10 | `223009` | 57 | 86,0 | 5,0 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a67e1ce7664de8e680b3d811de0f91cf8f30dd7f/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a67e1ce7664de8e680b3d811de0f91cf8f30dd7f/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a67e1ce7664de8e680b3d811de0f91cf8f30dd7f/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Mülheim | Mülheim | 143 | 20,0 |
| 2 | Sülz | Lindenthal | 127 | 24,6 |
| 3 | Nippes | Nippes | 124 | 41,3 |
| 4 | Zollstock | Rodenkirchen | 108 | 21,4 |
| 5 | Neuehrenfeld | Ehrenfeld | 95 | 37,5 |
| 6 | Niehl | Nippes | 90 | 7,5 |
| 7 | Ehrenfeld | Ehrenfeld | 88 | 23,3 |
| 8 | Deutz | Innenstadt | 72 | 13,6 |
| 9 | Lindenthal | Lindenthal | 72 | 9,4 |
| 10 | Ossendorf | Ehrenfeld | 68 | 10,0 |
| 11 | Humboldt/Gremberg | Kalk | 67 | 23,5 |
| 12 | Kalk | Kalk | 67 | 23,0 |
| 13 | Poll | Porz | 66 | 12,8 |
| 14 | Bayenthal | Rodenkirchen | 56 | 43,5 |
| 15 | Bickendorf | Ehrenfeld | 54 | 23,4 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Lindenthal | 386 | 16,7 % | 9,3 |
| Nippes | 362 | 15,6 % | 11,5 |
| Ehrenfeld | 330 | 14,3 % | 13,7 |
| Mülheim | 298 | 12,9 % | 5,7 |
| Rodenkirchen | 287 | 12,4 % | 5,3 |
| Innenstadt | 259 | 11,2 % | 15,8 |
| Kalk | 240 | 10,4 % | 6,4 |
| Porz | 109 | 4,7 % | 1,4 |
| Chorweiler | 43 | 1,9 % | 0,6 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a67e1ce7664de8e680b3d811de0f91cf8f30dd7f/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **00–01 Uhr** (161 Fahrten). Ø Strecke heute: **1.495 m** Luftlinie, Ø Geschwindigkeit: **10,6 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 4 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 161 | 247,7 | 1.525 | 1.856 | 10,6 | 7,3 |
| 01–02 Uhr | 5 | 177,3 | 511 | 1.952 | 18,4 | 8,1 |
| 02–03 Uhr | 0 | 104,0 | – | 1.915 | – | 6,6 |
| 03–04 Uhr | 0 | 85,3 | – | 1.928 | – | 8,6 |
| 04–05 Uhr | 0 | 69,0 | – | 1.881 | – | 6,1 |
| 05–06 Uhr | 0 | 97,3 | – | 1.601 | – | 5,2 |
| 06–07 Uhr | 0 | 209,3 | – | 1.468 | – | 6,7 |
| 07–08 Uhr | 0 | 478,5 | – | 1.641 | – | 8,7 |
| 08–09 Uhr | 0 | 600,0 | – | 1.670 | – | 7,7 |
| 09–10 Uhr | 0 | 610,2 | – | 1.618 | – | 7,9 |
| 10–11 Uhr | 0 | 483,5 | – | 1.527 | – | 7,7 |
| 11–12 Uhr | 0 | 626,2 | – | 1.567 | – | 7,3 |
| 12–13 Uhr | 0 | 728,2 | – | 1.528 | – | 7,1 |
| 13–14 Uhr | 0 | 893,5 | – | 1.528 | – | 7,1 |
| 14–15 Uhr | 0 | 779,2 | – | 1.635 | – | 7,4 |
| 15–16 Uhr | 0 | 887,8 | – | 1.615 | – | 6,6 |
| 16–17 Uhr | 0 | 959,5 | – | 1.583 | – | 7,2 |
| 17–18 Uhr | 0 | 1.079,5 | – | 1.747 | – | 7,0 |
| 18–19 Uhr | 0 | 992,8 | – | 1.622 | – | 7,4 |
| 19–20 Uhr | 0 | 872,2 | – | 1.570 | – | 6,9 |
| 20–21 Uhr | 0 | 687,0 | – | 1.578 | – | 7,7 |
| 21–22 Uhr | 0 | 582,8 | – | 1.578 | – | 7,1 |
| 22–23 Uhr | 0 | 469,2 | – | 1.669 | – | 8,0 |
| 23–24 Uhr | 0 | 321,0 | – | 1.664 | – | 8,4 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a67e1ce7664de8e680b3d811de0f91cf8f30dd7f/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 1514 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 1382 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 1233 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 1185 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 1161 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 937 | 1,1 |
| 7 | Ehrenfeld ↔ Lindenthal | 869 | 2,2 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 854 | 1,2 |
| 9 | Ehrenfeld ↔ Neustadt/Nord | 819 | 1,8 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 800 | 1,7 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225041` | Feuerbachstraße/Böcklinstr | 3,7 Tage |
| 2 | `29852` | Bickendorf | 3,7 Tage |
| 3 | `220000` | außerhalb Kölns | 3,7 Tage |
| 4 | `220035` | Rösrather Str./Gröppersgasse | 3,7 Tage |
| 5 | `220028` | Aldi Flittard | 3,7 Tage |
| 6 | `220024` | Klinik Merheim | 3,7 Tage |
| 7 | `225092` | Teufelsbergstraße/Kallbergstraße | 3,7 Tage |
| 8 | `221207` | (H) Humboldtstr | 3,7 Tage |
| 9 | `220956` | Birkenweg (H) | 3,7 Tage |
| 10 | `221213` | Westend - Clemens-Hastrich-Straße | 3,7 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/a67e1ce7664de8e680b3d811de0f91cf8f30dd7f/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Mi 16.12. | 166 | 248,1 | 8 | 2.381 | 14 |
| Di 15.12. | 16.725 | 26.847,5 | 91 | 2.324 | 289 |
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
