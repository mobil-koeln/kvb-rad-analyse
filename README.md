# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-15.%20Dezember%202026%2C%2017%3A44%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 15. Dezember 2026, 17:44 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.127-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.127"> <img src="https://img.shields.io/badge/Fahrten%20heute-10.883-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 10.883"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/3e2ce6cd968b0ff83e9b1aac225d59eeb13cebe3/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.127 |
| … davon an einer Station | 678 |
| … davon frei im Stadtgebiet abgestellt | 1.449 |
| … davon außerhalb der Kölner Stadtgrenze | 72 |
| Fahrten heute | 10.883 |
| Bewegte Räder heute | 1.825 |
| Gefahrene Strecke heute (Luftlinie) | 17.103,5 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.572 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,1 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,3 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 45.333 |
| Abrufe des Live-Feeds | 991 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/3e2ce6cd968b0ff83e9b1aac225d59eeb13cebe3/docs/images/top-raeder.svg" width="800"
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
| 1 | `222959` | 19 | 36,9 | 5,9 |
| 2 | `220426` | 16 | 29,5 | 3,3 |
| 3 | `220206` | 14 | 29,4 | 4,1 |
| 4 | `221558` | 17 | 29,0 | 4,7 |
| 5 | `222288` | 11 | 28,9 | 7,4 |
| 6 | `224897` | 12 | 28,5 | 6,4 |
| 7 | `222740` | 19 | 28,3 | 4,1 |
| 8 | `224805` | 16 | 28,1 | 3,8 |
| 9 | `223945` | 8 | 28,0 | 6,7 |
| 10 | `220823` | 14 | 27,9 | 3,9 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220206` | 32 | 58,2 | 4,4 |
| 2 | `220262` | 27 | 54,7 | 6,3 |
| 3 | `220042` | 26 | 52,0 | 4,5 |
| 4 | `222959` | 31 | 51,3 | 5,9 |
| 5 | `222091` | 30 | 50,9 | 8,8 |
| 6 | `223388` | 27 | 50,8 | 3,8 |
| 7 | `223351` | 29 | 49,3 | 4,8 |
| 8 | `222128` | 26 | 49,1 | 6,4 |
| 9 | `224302` | 22 | 48,4 | 6,0 |
| 10 | `223686` | 26 | 48,3 | 4,5 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 47 | 96,2 | 6,0 |
| 2 | `222288` | 38 | 84,9 | 7,4 |
| 3 | `220124` | 49 | 84,3 | 5,0 |
| 4 | `221515` | 45 | 83,2 | 4,4 |
| 5 | `221810` | 49 | 81,8 | 4,3 |
| 6 | `222720` | 43 | 81,5 | 5,9 |
| 7 | `221471` | 47 | 81,2 | 4,3 |
| 8 | `223924` | 51 | 80,5 | 5,3 |
| 9 | `220206` | 46 | 80,1 | 4,4 |
| 10 | `224770` | 44 | 79,8 | 5,4 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 47 | 96,2 | 6,0 |
| 2 | `222288` | 38 | 84,9 | 7,4 |
| 3 | `220124` | 49 | 84,3 | 5,0 |
| 4 | `221515` | 45 | 83,2 | 4,4 |
| 5 | `221810` | 49 | 81,8 | 4,3 |
| 6 | `222720` | 43 | 81,5 | 5,9 |
| 7 | `221471` | 47 | 81,2 | 4,3 |
| 8 | `223924` | 51 | 80,5 | 5,3 |
| 9 | `220206` | 46 | 80,1 | 4,4 |
| 10 | `224770` | 44 | 79,8 | 5,4 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/3e2ce6cd968b0ff83e9b1aac225d59eeb13cebe3/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/3e2ce6cd968b0ff83e9b1aac225d59eeb13cebe3/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/3e2ce6cd968b0ff83e9b1aac225d59eeb13cebe3/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 11 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 147 | 59,6 |
| 2 | Mülheim | Mülheim | 131 | 18,3 |
| 3 | Sülz | Lindenthal | 91 | 17,6 |
| 4 | Niehl | Nippes | 89 | 7,4 |
| 5 | Neustadt/Nord | Innenstadt | 86 | 24,9 |
| 6 | Deutz | Innenstadt | 85 | 16,0 |
| 7 | Neustadt/Süd | Innenstadt | 75 | 26,2 |
| 8 | Altstadt/Süd | Innenstadt | 73 | 31,5 |
| 9 | Ehrenfeld | Ehrenfeld | 67 | 17,7 |
| 10 | Poll | Porz | 67 | 13,0 |
| 11 | Ossendorf | Ehrenfeld | 66 | 9,7 |
| 12 | Nippes | Nippes | 61 | 20,3 |
| 13 | Kalk | Kalk | 59 | 20,3 |
| 14 | Lindenthal | Lindenthal | 58 | 7,6 |
| 15 | Müngersdorf | Lindenthal | 45 | 8,9 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 466 | 22,7 % | 28,4 |
| Lindenthal | 318 | 15,5 % | 7,6 |
| Mülheim | 277 | 13,5 % | 5,3 |
| Nippes | 256 | 12,5 % | 8,1 |
| Ehrenfeld | 238 | 11,6 % | 9,9 |
| Kalk | 192 | 9,3 % | 5,1 |
| Rodenkirchen | 157 | 7,6 % | 2,9 |
| Porz | 108 | 5,3 % | 1,4 |
| Chorweiler | 43 | 2,1 % | 0,6 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/3e2ce6cd968b0ff83e9b1aac225d59eeb13cebe3/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **16–17 Uhr** (1.301 Fahrten). Ø Strecke heute: **1.572 m** Luftlinie, Ø Geschwindigkeit: **8,1 km/h**.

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
| 12–13 Uhr | 785 | 709,3 | 1.404 | 1.574 | 7,1 | 7,0 |
| 13–14 Uhr | 1.076 | 832,3 | 1.413 | 1.578 | 7,5 | 6,9 |
| 14–15 Uhr | 948 | 723,0 | 1.469 | 1.707 | 7,9 | 7,2 |
| 15–16 Uhr | 1.211 | 778,7 | 1.636 | 1.601 | 7,9 | 6,2 |
| 16–17 Uhr | 1.301 | 841,0 | 1.611 | 1.566 | 7,9 | 7,1 |
| 17–18 Uhr | 657 | 952,0 | 1.389 | 1.808 | 8,8 | 6,8 |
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/3e2ce6cd968b0ff83e9b1aac225d59eeb13cebe3/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 1388 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 1240 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 1074 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 1041 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 1009 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 818 | 1,1 |
| 7 | Ehrenfeld ↔ Lindenthal | 793 | 2,1 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 753 | 1,2 |
| 9 | Ehrenfeld ↔ Neustadt/Nord | 683 | 1,8 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 679 | 1,7 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `223526` | Höhenberg | 3,4 Tage |
| 2 | `223537` | Bhf Stümpen - KVB | 3,4 Tage |
| 3 | `225092` | Teufelsbergstraße/Kallbergstraße | 3,4 Tage |
| 4 | `223573` | Mülheim | 3,4 Tage |
| 5 | `223454` | außerhalb Kölns | 3,4 Tage |
| 6 | `223579` | Bhf Stümpen - KVB | 3,4 Tage |
| 7 | `223582` | (H) Merkenich Mitte (R) | 3,4 Tage |
| 8 | `223588` | Westend - Clemens-Hastrich-Straße | 3,4 Tage |
| 9 | `220149` | (H) Auguste-Kowalski-Str. | 3,4 Tage |
| 10 | `220160` | Kalk | 3,4 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/3e2ce6cd968b0ff83e9b1aac225d59eeb13cebe3/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Di 15.12. | 10.883 | 17.103,5 | 73 | 2.352 | 214 |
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
