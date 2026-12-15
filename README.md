# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-15.%20Dezember%202026%2C%2018%3A29%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 15. Dezember 2026, 18:29 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.159-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.159"> <img src="https://img.shields.io/badge/Fahrten%20heute-11.996-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 11.996"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/41f55caf6357e9fb276eac1ac91217d86cad9825/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.159 |
| … davon an einer Station | 662 |
| … davon frei im Stadtgebiet abgestellt | 1.497 |
| … davon außerhalb der Kölner Stadtgrenze | 70 |
| Fahrten heute | 11.996 |
| Bewegte Räder heute | 1.850 |
| Gefahrene Strecke heute (Luftlinie) | 18.937,8 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.579 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,9 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,3 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 46.446 |
| Abrufe des Live-Feeds | 1.000 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/41f55caf6357e9fb276eac1ac91217d86cad9825/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Di, 15. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222959` | 20 | 38,6 | 5,9 |
| 2 | `220426` | 17 | 32,3 | 3,3 |
| 3 | `220206` | 16 | 32,2 | 4,1 |
| 4 | `223686` | 16 | 31,9 | 4,5 |
| 5 | `222740` | 21 | 31,7 | 4,1 |
| 6 | `223033` | 16 | 30,5 | 4,5 |
| 7 | `221974` | 11 | 30,3 | 7,9 |
| 8 | `220201` | 10 | 30,3 | 6,2 |
| 9 | `221860` | 15 | 29,8 | 4,8 |
| 10 | `224805` | 18 | 29,7 | 3,8 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220206` | 34 | 60,9 | 4,4 |
| 2 | `220262` | 28 | 55,1 | 6,3 |
| 3 | `220042` | 27 | 53,9 | 4,5 |
| 4 | `224302` | 24 | 53,3 | 6,0 |
| 5 | `222959` | 32 | 53,0 | 5,9 |
| 6 | `223686` | 28 | 52,9 | 4,5 |
| 7 | `222091` | 31 | 52,7 | 8,8 |
| 8 | `222100` | 39 | 51,3 | 4,7 |
| 9 | `223388` | 27 | 50,8 | 3,8 |
| 10 | `221860` | 26 | 50,6 | 4,8 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 49 | 101,1 | 6,0 |
| 2 | `222288` | 39 | 85,4 | 7,4 |
| 3 | `220124` | 49 | 84,3 | 5,0 |
| 4 | `223924` | 52 | 83,5 | 5,3 |
| 5 | `221515` | 45 | 83,2 | 4,4 |
| 6 | `220206` | 48 | 82,8 | 4,4 |
| 7 | `221810` | 50 | 82,6 | 4,3 |
| 8 | `222720` | 43 | 81,5 | 5,9 |
| 9 | `221471` | 47 | 81,2 | 4,3 |
| 10 | `223419` | 49 | 80,6 | 5,5 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 49 | 101,1 | 6,0 |
| 2 | `222288` | 39 | 85,4 | 7,4 |
| 3 | `220124` | 49 | 84,3 | 5,0 |
| 4 | `223924` | 52 | 83,5 | 5,3 |
| 5 | `221515` | 45 | 83,2 | 4,4 |
| 6 | `220206` | 48 | 82,8 | 4,4 |
| 7 | `221810` | 50 | 82,6 | 4,3 |
| 8 | `222720` | 43 | 81,5 | 5,9 |
| 9 | `221471` | 47 | 81,2 | 4,3 |
| 10 | `223419` | 49 | 80,6 | 5,5 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/41f55caf6357e9fb276eac1ac91217d86cad9825/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/41f55caf6357e9fb276eac1ac91217d86cad9825/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/41f55caf6357e9fb276eac1ac91217d86cad9825/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Mülheim | Mülheim | 146 | 20,4 |
| 2 | Altstadt/Nord | Innenstadt | 123 | 49,8 |
| 3 | Sülz | Lindenthal | 100 | 19,4 |
| 4 | Neustadt/Süd | Innenstadt | 92 | 32,1 |
| 5 | Niehl | Nippes | 87 | 7,3 |
| 6 | Neustadt/Nord | Innenstadt | 87 | 25,2 |
| 7 | Deutz | Innenstadt | 78 | 14,7 |
| 8 | Lindenthal | Lindenthal | 68 | 8,9 |
| 9 | Altstadt/Süd | Innenstadt | 67 | 28,9 |
| 10 | Kalk | Kalk | 66 | 22,7 |
| 11 | Nippes | Nippes | 66 | 22,0 |
| 12 | Ossendorf | Ehrenfeld | 65 | 9,5 |
| 13 | Poll | Porz | 65 | 12,6 |
| 14 | Ehrenfeld | Ehrenfeld | 61 | 16,1 |
| 15 | Bickendorf | Ehrenfeld | 56 | 24,3 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 447 | 21,4 % | 27,2 |
| Lindenthal | 331 | 15,8 % | 8,0 |
| Mülheim | 290 | 13,9 % | 5,5 |
| Nippes | 259 | 12,4 % | 8,2 |
| Ehrenfeld | 238 | 11,4 % | 9,9 |
| Kalk | 205 | 9,8 % | 5,4 |
| Rodenkirchen | 166 | 7,9 % | 3,0 |
| Porz | 108 | 5,2 % | 1,4 |
| Chorweiler | 45 | 2,2 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/41f55caf6357e9fb276eac1ac91217d86cad9825/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **17–18 Uhr** (1.430 Fahrten). Ø Strecke heute: **1.579 m** Luftlinie, Ø Geschwindigkeit: **7,9 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 3 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 139 | 302,0 | 1.512 | 1.935 | 9,0 | 7,0 |
| 01–02 Uhr | 77 | 227,5 | 1.754 | 1.986 | 9,7 | 7,9 |
| 02–03 Uhr | 47 | 132,5 | 2.424 | 1.824 | 9,8 | 6,2 |
| 03–04 Uhr | 34 | 111,0 | 2.472 | 1.845 | 9,7 | 8,4 |
| 04–05 Uhr | 51 | 78,0 | 1.999 | 1.842 | 4,8 | 6,7 |
| 05–06 Uhr | 103 | 94,5 | 1.577 | 1.614 | 8,1 | 4,4 |
| 06–07 Uhr | 315 | 156,5 | 1.498 | 1.438 | 7,7 | 5,9 |
| 07–08 Uhr | 929 | 328,3 | 1.667 | 1.617 | 8,9 | 8,5 |
| 08–09 Uhr | 1.018 | 460,7 | 1.722 | 1.632 | 7,7 | 7,7 |
| 09–10 Uhr | 858 | 527,0 | 1.613 | 1.619 | 8,6 | 8,0 |
| 10–11 Uhr | 541 | 464,3 | 1.590 | 1.502 | 7,9 | 7,6 |
| 11–12 Uhr | 796 | 569,3 | 1.605 | 1.549 | 7,8 | 7,4 |
| 12–13 Uhr | 785 | 709,3 | 1.404 | 1.574 | 7,1 | 7,0 |
| 13–14 Uhr | 1.077 | 832,3 | 1.412 | 1.578 | 7,4 | 6,9 |
| 14–15 Uhr | 948 | 723,0 | 1.469 | 1.707 | 7,9 | 7,2 |
| 15–16 Uhr | 1.213 | 778,7 | 1.639 | 1.601 | 7,7 | 6,2 |
| 16–17 Uhr | 1.312 | 841,0 | 1.613 | 1.566 | 7,6 | 7,1 |
| 17–18 Uhr | 1.430 | 952,0 | 1.615 | 1.808 | 8,1 | 6,8 |
| 18–19 Uhr | 323 | 855,0 | 1.256 | 1.601 | 9,5 | 7,2 |
| 19–20 Uhr | 0 | 792,0 | – | 1.567 | – | 6,7 |
| 20–21 Uhr | 0 | 630,0 | – | 1.549 | – | 7,7 |
| 21–22 Uhr | 0 | 530,0 | – | 1.544 | – | 6,5 |
| 22–23 Uhr | 0 | 431,3 | – | 1.653 | – | 7,6 |
| 23–24 Uhr | 0 | 324,3 | – | 1.675 | – | 8,1 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/41f55caf6357e9fb276eac1ac91217d86cad9825/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 1416 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 1264 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 1115 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 1064 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 1036 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 836 | 1,1 |
| 7 | Ehrenfeld ↔ Lindenthal | 809 | 2,1 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 779 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 703 | 1,7 |
| 10 | Ehrenfeld ↔ Neustadt/Nord | 696 | 1,8 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `220066` | Niehl | 3,5 Tage |
| 2 | `220095` | (H) Immendorf (R) | 3,5 Tage |
| 3 | `220096` | Westend - Clemens-Hastrich-Straße | 3,5 Tage |
| 4 | `225035` | (H) Humboldtstr | 3,5 Tage |
| 5 | `225085` | Bergisch Gladbach S/Busbahnhof KVB | 3,5 Tage |
| 6 | `224996` | Rodenkirchenbad (R) | 3,5 Tage |
| 7 | `224998` | außerhalb Kölns | 3,5 Tage |
| 8 | `225039` | Lindenthal | 3,5 Tage |
| 9 | `225041` | Feuerbachstraße/Böcklinstr | 3,5 Tage |
| 10 | `29852` | Bickendorf | 3,5 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/41f55caf6357e9fb276eac1ac91217d86cad9825/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Di 15.12. | 11.996 | 18.937,8 | 76 | 2.343 | 223 |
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
