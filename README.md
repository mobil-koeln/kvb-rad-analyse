# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-15.%20Dezember%202026%2C%2008%3A18%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 15. Dezember 2026, 08:18 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.288-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.288"> <img src="https://img.shields.io/badge/Fahrten%20heute-1.772-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 1.772"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f61f8ebbf57d4f6e174d22456b14aea4d17f4cb4/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.288 |
| … davon an einer Station | 673 |
| … davon frei im Stadtgebiet abgestellt | 1.615 |
| … davon außerhalb der Kölner Stadtgrenze | 78 |
| Fahrten heute | 1.772 |
| Bewegte Räder heute | 1.003 |
| Gefahrene Strecke heute (Luftlinie) | 2.807,8 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.585 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 9,5 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,3 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 36.212 |
| Abrufe des Live-Feeds | 877 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f61f8ebbf57d4f6e174d22456b14aea4d17f4cb4/docs/images/top-raeder.svg" width="800"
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
| 1 | `224634` | 5 | 14,7 | 7,7 |
| 2 | `223499` | 4 | 13,8 | 6,9 |
| 3 | `223124` | 3 | 12,7 | 4,6 |
| 4 | `223999` | 2 | 10,9 | 10,1 |
| 5 | `220823` | 4 | 10,7 | 3,4 |
| 6 | `223667` | 4 | 10,6 | 5,7 |
| 7 | `220125` | 2 | 10,6 | 7,5 |
| 8 | `224399` | 6 | 10,6 | 3,8 |
| 9 | `221095` | 5 | 9,9 | 3,2 |
| 10 | `224019` | 4 | 9,6 | 4,0 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224872` | 15 | 39,8 | 7,2 |
| 2 | `222128` | 18 | 38,9 | 6,4 |
| 3 | `224271` | 22 | 38,5 | 3,2 |
| 4 | `224591` | 17 | 38,0 | 5,4 |
| 5 | `220972` | 19 | 37,7 | 5,7 |
| 6 | `222852` | 24 | 36,6 | 3,8 |
| 7 | `224550` | 17 | 35,9 | 5,5 |
| 8 | `222359` | 21 | 35,8 | 4,4 |
| 9 | `223251` | 19 | 35,2 | 3,7 |
| 10 | `221471` | 20 | 35,2 | 4,3 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221515` | 42 | 78,1 | 4,4 |
| 2 | `220124` | 42 | 74,2 | 5,0 |
| 3 | `220155` | 50 | 72,9 | 5,1 |
| 4 | `224302` | 36 | 72,6 | 5,0 |
| 5 | `220198` | 32 | 72,4 | 7,5 |
| 6 | `222720` | 40 | 72,3 | 4,5 |
| 7 | `224583` | 41 | 70,9 | 6,0 |
| 8 | `224605` | 41 | 70,8 | 6,2 |
| 9 | `222641` | 36 | 69,6 | 6,5 |
| 10 | `223092` | 32 | 69,5 | 5,7 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221515` | 42 | 78,1 | 4,4 |
| 2 | `220124` | 42 | 74,2 | 5,0 |
| 3 | `220155` | 50 | 72,9 | 5,1 |
| 4 | `224302` | 36 | 72,6 | 5,0 |
| 5 | `220198` | 32 | 72,4 | 7,5 |
| 6 | `222720` | 40 | 72,3 | 4,5 |
| 7 | `224583` | 41 | 70,9 | 6,0 |
| 8 | `224605` | 41 | 70,8 | 6,2 |
| 9 | `222641` | 36 | 69,6 | 6,5 |
| 10 | `223092` | 32 | 69,5 | 5,7 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f61f8ebbf57d4f6e174d22456b14aea4d17f4cb4/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f61f8ebbf57d4f6e174d22456b14aea4d17f4cb4/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f61f8ebbf57d4f6e174d22456b14aea4d17f4cb4/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 9 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Lindenthal | Lindenthal | 144 | 18,9 |
| 2 | Mülheim | Mülheim | 127 | 17,7 |
| 3 | Niehl | Nippes | 100 | 8,4 |
| 4 | Deutz | Innenstadt | 98 | 18,5 |
| 5 | Sülz | Lindenthal | 90 | 17,4 |
| 6 | Zollstock | Rodenkirchen | 78 | 15,5 |
| 7 | Altstadt/Nord | Innenstadt | 78 | 31,6 |
| 8 | Nippes | Nippes | 73 | 24,3 |
| 9 | Poll | Porz | 72 | 13,9 |
| 10 | Ehrenfeld | Ehrenfeld | 67 | 17,7 |
| 11 | Müngersdorf | Lindenthal | 67 | 13,2 |
| 12 | Ossendorf | Ehrenfeld | 66 | 9,7 |
| 13 | Neuehrenfeld | Ehrenfeld | 58 | 22,9 |
| 14 | Neustadt/Nord | Innenstadt | 58 | 16,8 |
| 15 | Neustadt/Süd | Innenstadt | 57 | 19,9 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Lindenthal | 454 | 20,5 % | 10,9 |
| Innenstadt | 338 | 15,3 % | 20,6 |
| Nippes | 300 | 13,6 % | 9,5 |
| Mülheim | 273 | 12,4 % | 5,2 |
| Ehrenfeld | 262 | 11,9 % | 10,9 |
| Rodenkirchen | 233 | 10,5 % | 4,3 |
| Kalk | 189 | 8,6 % | 5,0 |
| Porz | 117 | 5,3 % | 1,5 |
| Chorweiler | 44 | 2,0 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f61f8ebbf57d4f6e174d22456b14aea4d17f4cb4/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **07–08 Uhr** (902 Fahrten). Ø Strecke heute: **1.585 m** Luftlinie, Ø Geschwindigkeit: **9,5 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 3 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 139 | 302,0 | 1.512 | 1.935 | 9,0 | 7,0 |
| 01–02 Uhr | 77 | 227,5 | 1.754 | 1.986 | 9,7 | 7,9 |
| 02–03 Uhr | 47 | 132,5 | 2.424 | 1.824 | 9,8 | 6,2 |
| 03–04 Uhr | 34 | 111,0 | 2.472 | 1.845 | 9,7 | 8,4 |
| 04–05 Uhr | 50 | 78,0 | 2.019 | 1.842 | 8,9 | 6,7 |
| 05–06 Uhr | 103 | 94,5 | 1.577 | 1.614 | 8,1 | 4,4 |
| 06–07 Uhr | 313 | 156,5 | 1.499 | 1.438 | 9,8 | 5,9 |
| 07–08 Uhr | 902 | 328,3 | 1.600 | 1.617 | 9,6 | 8,5 |
| 08–09 Uhr | 107 | 460,7 | 830 | 1.632 | 10,0 | 7,7 |
| 09–10 Uhr | 0 | 527,0 | – | 1.619 | – | 8,0 |
| 10–11 Uhr | 0 | 464,3 | – | 1.502 | – | 7,6 |
| 11–12 Uhr | 0 | 569,3 | – | 1.549 | – | 7,4 |
| 12–13 Uhr | 0 | 709,3 | – | 1.574 | – | 7,0 |
| 13–14 Uhr | 0 | 832,3 | – | 1.578 | – | 6,9 |
| 14–15 Uhr | 0 | 723,0 | – | 1.707 | – | 7,2 |
| 15–16 Uhr | 0 | 778,3 | – | 1.601 | – | 6,4 |
| 16–17 Uhr | 0 | 840,3 | – | 1.566 | – | 7,6 |
| 17–18 Uhr | 0 | 951,7 | – | 1.807 | – | 7,0 |
| 18–19 Uhr | 0 | 854,7 | – | 1.601 | – | 7,5 |
| 19–20 Uhr | 0 | 791,7 | – | 1.567 | – | 7,0 |
| 20–21 Uhr | 0 | 629,7 | – | 1.549 | – | 7,9 |
| 21–22 Uhr | 0 | 529,3 | – | 1.542 | – | 6,9 |
| 22–23 Uhr | 0 | 431,0 | – | 1.652 | – | 8,0 |
| 23–24 Uhr | 0 | 324,3 | – | 1.675 | – | 8,1 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f61f8ebbf57d4f6e174d22456b14aea4d17f4cb4/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 986 | 1,6 |
| 2 | Lindenthal ↔ Sülz | 930 | 1,2 |
| 3 | Altstadt/Süd ↔ Neustadt/Süd | 860 | 1,1 |
| 4 | Neustadt/Süd ↔ Sülz | 830 | 1,6 |
| 5 | Altstadt/Nord ↔ Neustadt/Nord | 820 | 1,1 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 681 | 1,1 |
| 7 | Ehrenfeld ↔ Lindenthal | 615 | 2,1 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 612 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 581 | 1,7 |
| 10 | Ehrenfeld ↔ Neustadt/Nord | 571 | 1,8 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `29852` | Bickendorf | 3,0 Tage |
| 2 | `220000` | außerhalb Kölns | 3,0 Tage |
| 3 | `225085` | Bergisch Gladbach S/Busbahnhof KVB | 3,0 Tage |
| 4 | `225092` | Teufelsbergstraße/Kallbergstraße | 3,0 Tage |
| 5 | `225100` | Longerich (R) | 3,0 Tage |
| 6 | `222252` | Niehl | 3,0 Tage |
| 7 | `222271` | Rösrather Str./Gröppersgasse | 3,0 Tage |
| 8 | `222277` | Rodenkirchen | 3,0 Tage |
| 9 | `222325` | Müngersdorf | 3,0 Tage |
| 10 | `222326` | Heinrich-Rohlmann-Str. | 3,0 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f61f8ebbf57d4f6e174d22456b14aea4d17f4cb4/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Di 15.12. | 1.772 | 2.807,8 | 16 | 2.422 | 100 |
| Mo 14.12. | 13.860 | 21.355,7 | 73 | 2.394 | 290 |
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
