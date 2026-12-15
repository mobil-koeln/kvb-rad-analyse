# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-15.%20Dezember%202026%2C%2016%3A34%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 15. Dezember 2026, 16:34 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.181-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.181"> <img src="https://img.shields.io/badge/Fahrten%20heute-9.295-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 9.295"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/be82c045ac17bd3fc5ef77abca7524a55f1b6c67/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.181 |
| … davon an einer Station | 703 |
| … davon frei im Stadtgebiet abgestellt | 1.478 |
| … davon außerhalb der Kölner Stadtgrenze | 75 |
| Fahrten heute | 9.295 |
| Bewegte Räder heute | 1.763 |
| Gefahrene Strecke heute (Luftlinie) | 14.526,9 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.563 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,1 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,3 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 43.745 |
| Abrufe des Live-Feeds | 977 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/be82c045ac17bd3fc5ef77abca7524a55f1b6c67/docs/images/top-raeder.svg" width="800"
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
| 1 | `222959` | 17 | 32,6 | 5,9 |
| 2 | `221558` | 17 | 29,0 | 4,7 |
| 3 | `224897` | 12 | 28,5 | 6,4 |
| 4 | `222288` | 9 | 27,1 | 7,4 |
| 5 | `224805` | 15 | 26,8 | 3,8 |
| 6 | `220426` | 14 | 26,4 | 3,3 |
| 7 | `223033` | 15 | 26,0 | 2,8 |
| 8 | `220206` | 12 | 25,8 | 4,1 |
| 9 | `220556` | 14 | 25,3 | 3,8 |
| 10 | `224002` | 11 | 25,1 | 4,8 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220206` | 30 | 54,6 | 4,4 |
| 2 | `220262` | 26 | 52,3 | 6,3 |
| 3 | `222091` | 28 | 49,6 | 8,8 |
| 4 | `223388` | 26 | 48,2 | 3,8 |
| 5 | `221471` | 26 | 48,1 | 4,3 |
| 6 | `222959` | 29 | 47,0 | 5,9 |
| 7 | `222128` | 24 | 46,9 | 6,4 |
| 8 | `222100` | 36 | 46,5 | 4,7 |
| 9 | `224271` | 27 | 46,3 | 3,2 |
| 10 | `222178` | 22 | 46,3 | 5,0 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 45 | 88,6 | 5,0 |
| 2 | `220124` | 49 | 84,3 | 5,0 |
| 3 | `222288` | 36 | 83,1 | 7,4 |
| 4 | `221515` | 43 | 82,0 | 4,4 |
| 5 | `222720` | 43 | 81,5 | 5,9 |
| 6 | `221471` | 47 | 81,2 | 4,3 |
| 7 | `221810` | 48 | 79,9 | 4,3 |
| 8 | `223924` | 50 | 79,0 | 5,3 |
| 9 | `220155` | 55 | 77,7 | 5,1 |
| 10 | `220198` | 36 | 77,0 | 7,5 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 45 | 88,6 | 5,0 |
| 2 | `220124` | 49 | 84,3 | 5,0 |
| 3 | `222288` | 36 | 83,1 | 7,4 |
| 4 | `221515` | 43 | 82,0 | 4,4 |
| 5 | `222720` | 43 | 81,5 | 5,9 |
| 6 | `221471` | 47 | 81,2 | 4,3 |
| 7 | `221810` | 48 | 79,9 | 4,3 |
| 8 | `223924` | 50 | 79,0 | 5,3 |
| 9 | `220155` | 55 | 77,7 | 5,1 |
| 10 | `220198` | 36 | 77,0 | 7,5 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/be82c045ac17bd3fc5ef77abca7524a55f1b6c67/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/be82c045ac17bd3fc5ef77abca7524a55f1b6c67/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/be82c045ac17bd3fc5ef77abca7524a55f1b6c67/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Mülheim | Mülheim | 137 | 19,1 |
| 2 | Altstadt/Nord | Innenstadt | 131 | 53,1 |
| 3 | Neustadt/Süd | Innenstadt | 97 | 33,9 |
| 4 | Niehl | Nippes | 91 | 7,6 |
| 5 | Sülz | Lindenthal | 90 | 17,4 |
| 6 | Deutz | Innenstadt | 89 | 16,8 |
| 7 | Neustadt/Nord | Innenstadt | 89 | 25,7 |
| 8 | Lindenthal | Lindenthal | 71 | 9,3 |
| 9 | Altstadt/Süd | Innenstadt | 68 | 29,4 |
| 10 | Ehrenfeld | Ehrenfeld | 67 | 17,7 |
| 11 | Müngersdorf | Lindenthal | 66 | 13,0 |
| 12 | Kalk | Kalk | 66 | 22,7 |
| 13 | Poll | Porz | 65 | 12,6 |
| 14 | Ossendorf | Ehrenfeld | 64 | 9,4 |
| 15 | Nippes | Nippes | 60 | 20,0 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 474 | 22,5 % | 28,9 |
| Lindenthal | 355 | 16,9 % | 8,5 |
| Mülheim | 274 | 13,0 % | 5,2 |
| Nippes | 271 | 12,9 % | 8,6 |
| Ehrenfeld | 238 | 11,3 % | 9,9 |
| Kalk | 187 | 8,9 % | 5,0 |
| Rodenkirchen | 154 | 7,3 % | 2,8 |
| Porz | 109 | 5,2 % | 1,4 |
| Chorweiler | 44 | 2,1 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/be82c045ac17bd3fc5ef77abca7524a55f1b6c67/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **15–16 Uhr** (1.203 Fahrten). Ø Strecke heute: **1.563 m** Luftlinie, Ø Geschwindigkeit: **8,1 km/h**.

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
| 06–07 Uhr | 314 | 156,5 | 1.496 | 1.438 | 9,4 | 5,9 |
| 07–08 Uhr | 929 | 328,3 | 1.667 | 1.617 | 8,9 | 8,5 |
| 08–09 Uhr | 1.016 | 460,7 | 1.724 | 1.632 | 8,5 | 7,7 |
| 09–10 Uhr | 858 | 527,0 | 1.613 | 1.619 | 8,6 | 8,0 |
| 10–11 Uhr | 541 | 464,3 | 1.590 | 1.502 | 7,9 | 7,6 |
| 11–12 Uhr | 796 | 569,3 | 1.605 | 1.549 | 7,8 | 7,4 |
| 12–13 Uhr | 784 | 709,3 | 1.405 | 1.574 | 7,3 | 7,0 |
| 13–14 Uhr | 1.076 | 832,3 | 1.413 | 1.578 | 7,5 | 6,9 |
| 14–15 Uhr | 946 | 723,0 | 1.465 | 1.707 | 8,0 | 7,2 |
| 15–16 Uhr | 1.203 | 778,7 | 1.616 | 1.601 | 8,1 | 6,2 |
| 16–17 Uhr | 381 | 841,0 | 1.251 | 1.566 | 8,9 | 7,1 |
| 17–18 Uhr | 0 | 952,0 | – | 1.808 | – | 6,8 |
| 18–19 Uhr | 0 | 855,0 | – | 1.601 | – | 7,2 |
| 19–20 Uhr | 0 | 792,0 | – | 1.567 | – | 6,7 |
| 20–21 Uhr | 0 | 630,0 | – | 1.549 | – | 7,7 |
| 21–22 Uhr | 0 | 530,0 | – | 1.544 | – | 6,5 |
| 22–23 Uhr | 0 | 431,3 | – | 1.653 | – | 7,6 |
| 23–24 Uhr | 0 | 324,3 | – | 1.675 | – | 8,1 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/be82c045ac17bd3fc5ef77abca7524a55f1b6c67/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 1355 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 1210 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 1021 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 1007 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 969 | 1,5 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 783 | 1,1 |
| 7 | Ehrenfeld ↔ Lindenthal | 773 | 2,1 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 734 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 658 | 1,7 |
| 10 | Ehrenfeld ↔ Neustadt/Nord | 656 | 1,8 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225085` | Bergisch Gladbach S/Busbahnhof KVB | 3,4 Tage |
| 2 | `225106` | Urbach | 3,4 Tage |
| 3 | `29852` | Bickendorf | 3,4 Tage |
| 4 | `220000` | außerhalb Kölns | 3,4 Tage |
| 5 | `225092` | Teufelsbergstraße/Kallbergstraße | 3,4 Tage |
| 6 | `225100` | Longerich (R) | 3,4 Tage |
| 7 | `221880` | Klettenberg | 3,4 Tage |
| 8 | `221889` | Birkenweg (H) | 3,4 Tage |
| 9 | `221913` | (H) Buschfeldstr. | 3,4 Tage |
| 10 | `221917` | Rodenkirchenbad (R) | 3,4 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/be82c045ac17bd3fc5ef77abca7524a55f1b6c67/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Di 15.12. | 9.295 | 14.526,9 | 68 | 2.365 | 200 |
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
