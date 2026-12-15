# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-15.%20Dezember%202026%2C%2018%3A44%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 15. Dezember 2026, 18:44 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.161-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.161"> <img src="https://img.shields.io/badge/Fahrten%20heute-12.349-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 12.349"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8b3f9fe9e81ef7b48ba584392620e239723c741d/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.161 |
| … davon an einer Station | 666 |
| … davon frei im Stadtgebiet abgestellt | 1.495 |
| … davon außerhalb der Kölner Stadtgrenze | 69 |
| Fahrten heute | 12.349 |
| Bewegte Räder heute | 1.859 |
| Gefahrene Strecke heute (Luftlinie) | 19.525,3 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.581 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,9 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,3 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 46.799 |
| Abrufe des Live-Feeds | 1.003 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8b3f9fe9e81ef7b48ba584392620e239723c741d/docs/images/top-raeder.svg" width="800"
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
| 2 | `220426` | 18 | 34,5 | 3,3 |
| 3 | `220206` | 17 | 32,7 | 4,1 |
| 4 | `223033` | 17 | 32,6 | 4,5 |
| 5 | `223686` | 16 | 31,9 | 4,5 |
| 6 | `222740` | 21 | 31,7 | 4,1 |
| 7 | `222116` | 12 | 30,9 | 6,2 |
| 8 | `221974` | 11 | 30,3 | 7,9 |
| 9 | `220201` | 10 | 30,3 | 6,2 |
| 10 | `221860` | 15 | 29,8 | 4,8 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220206` | 35 | 61,5 | 4,4 |
| 2 | `220262` | 29 | 56,0 | 6,3 |
| 3 | `220042` | 28 | 55,7 | 4,5 |
| 4 | `224302` | 24 | 53,3 | 6,0 |
| 5 | `222959` | 32 | 53,0 | 5,9 |
| 6 | `223686` | 28 | 52,9 | 4,5 |
| 7 | `222100` | 40 | 52,8 | 4,7 |
| 8 | `222091` | 31 | 52,7 | 8,8 |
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
| 5 | `220206` | 49 | 83,4 | 4,4 |
| 6 | `221515` | 45 | 83,2 | 4,4 |
| 7 | `221810` | 50 | 82,6 | 4,3 |
| 8 | `224456` | 43 | 82,4 | 4,9 |
| 9 | `222720` | 43 | 81,5 | 5,9 |
| 10 | `221471` | 47 | 81,2 | 4,3 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 49 | 101,1 | 6,0 |
| 2 | `222288` | 39 | 85,4 | 7,4 |
| 3 | `220124` | 49 | 84,3 | 5,0 |
| 4 | `223924` | 52 | 83,5 | 5,3 |
| 5 | `220206` | 49 | 83,4 | 4,4 |
| 6 | `221515` | 45 | 83,2 | 4,4 |
| 7 | `221810` | 50 | 82,6 | 4,3 |
| 8 | `224456` | 43 | 82,4 | 4,9 |
| 9 | `222720` | 43 | 81,5 | 5,9 |
| 10 | `221471` | 47 | 81,2 | 4,3 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8b3f9fe9e81ef7b48ba584392620e239723c741d/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8b3f9fe9e81ef7b48ba584392620e239723c741d/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8b3f9fe9e81ef7b48ba584392620e239723c741d/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Mülheim | Mülheim | 139 | 19,4 |
| 2 | Altstadt/Nord | Innenstadt | 127 | 51,4 |
| 3 | Neustadt/Nord | Innenstadt | 94 | 27,2 |
| 4 | Sülz | Lindenthal | 92 | 17,8 |
| 5 | Neustadt/Süd | Innenstadt | 90 | 31,4 |
| 6 | Niehl | Nippes | 88 | 7,4 |
| 7 | Deutz | Innenstadt | 80 | 15,1 |
| 8 | Nippes | Nippes | 78 | 26,0 |
| 9 | Altstadt/Süd | Innenstadt | 73 | 31,5 |
| 10 | Ehrenfeld | Ehrenfeld | 69 | 18,2 |
| 11 | Poll | Porz | 67 | 13,0 |
| 12 | Ossendorf | Ehrenfeld | 66 | 9,7 |
| 13 | Kalk | Kalk | 64 | 22,0 |
| 14 | Lindenthal | Lindenthal | 61 | 8,0 |
| 15 | Bickendorf | Ehrenfeld | 53 | 23,0 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 464 | 22,2 % | 28,3 |
| Lindenthal | 306 | 14,6 % | 7,4 |
| Mülheim | 283 | 13,5 % | 5,4 |
| Nippes | 269 | 12,9 % | 8,5 |
| Ehrenfeld | 245 | 11,7 % | 10,2 |
| Kalk | 209 | 10,0 % | 5,5 |
| Rodenkirchen | 161 | 7,7 % | 3,0 |
| Porz | 110 | 5,3 % | 1,4 |
| Chorweiler | 45 | 2,2 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8b3f9fe9e81ef7b48ba584392620e239723c741d/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **17–18 Uhr** (1.448 Fahrten). Ø Strecke heute: **1.581 m** Luftlinie, Ø Geschwindigkeit: **7,9 km/h**.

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
| 17–18 Uhr | 1.448 | 952,0 | 1.622 | 1.808 | 7,8 | 6,8 |
| 18–19 Uhr | 658 | 855,0 | 1.450 | 1.601 | 9,0 | 7,2 |
| 19–20 Uhr | 0 | 792,0 | – | 1.567 | – | 6,7 |
| 20–21 Uhr | 0 | 630,0 | – | 1.549 | – | 7,7 |
| 21–22 Uhr | 0 | 530,0 | – | 1.544 | – | 6,5 |
| 22–23 Uhr | 0 | 431,3 | – | 1.653 | – | 7,6 |
| 23–24 Uhr | 0 | 324,3 | – | 1.675 | – | 8,1 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8b3f9fe9e81ef7b48ba584392620e239723c741d/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 1418 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 1270 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 1126 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 1078 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 1042 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 843 | 1,1 |
| 7 | Ehrenfeld ↔ Lindenthal | 813 | 2,1 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 793 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 717 | 1,7 |
| 10 | Ehrenfeld ↔ Neustadt/Nord | 710 | 1,8 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `224998` | außerhalb Kölns | 3,5 Tage |
| 2 | `220028` | Aldi Flittard | 3,5 Tage |
| 3 | `225106` | Urbach | 3,5 Tage |
| 4 | `29852` | Bickendorf | 3,5 Tage |
| 5 | `220000` | außerhalb Kölns | 3,5 Tage |
| 6 | `225100` | Longerich (R) | 3,5 Tage |
| 7 | `220024` | Klinik Merheim | 3,5 Tage |
| 8 | `225035` | (H) Humboldtstr | 3,5 Tage |
| 9 | `220035` | Rösrather Str./Gröppersgasse | 3,5 Tage |
| 10 | `220048` | (H) Widdersdorf | 3,5 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8b3f9fe9e81ef7b48ba584392620e239723c741d/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Di 15.12. | 12.349 | 19.525,3 | 79 | 2.341 | 226 |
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
