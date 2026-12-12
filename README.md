# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-12.%20Dezember%202026%2C%2021%3A13%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 12. Dezember 2026, 21:13 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.406-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.406"> <img src="https://img.shields.io/badge/Fahrten%20heute-9.369-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 9.369"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ced17e9b90d751b5c0113c3021e9bbb723d23e40/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.406 |
| … davon an einer Station | 710 |
| … davon frei im Stadtgebiet abgestellt | 1.696 |
| … davon außerhalb der Kölner Stadtgrenze | 82 |
| Fahrten heute | 9.369 |
| Bewegte Räder heute | 1.798 |
| Gefahrene Strecke heute (Luftlinie) | 15.742,5 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.680 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,9 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,9 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 9.369 |
| Abrufe des Live-Feeds | 165 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ced17e9b90d751b5c0113c3021e9bbb723d23e40/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Sa, 12. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220630` | 10 | 28,8 | 4,9 |
| 2 | `222158` | 13 | 27,1 | 5,0 |
| 3 | `224904` | 13 | 27,0 | 4,5 |
| 4 | `224157` | 11 | 26,2 | 6,8 |
| 5 | `224249` | 13 | 26,1 | 3,9 |
| 6 | `220044` | 15 | 26,0 | 4,0 |
| 7 | `220315` | 12 | 26,0 | 4,7 |
| 8 | `221926` | 15 | 25,9 | 3,3 |
| 9 | `220083` | 14 | 25,5 | 5,1 |
| 10 | `224583` | 11 | 25,4 | 6,0 |

</td>
<td valign="top">

<b>Diese Woche (KW 50)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220630` | 10 | 28,8 | 4,9 |
| 2 | `222158` | 13 | 27,1 | 5,0 |
| 3 | `224904` | 13 | 27,0 | 4,5 |
| 4 | `224157` | 11 | 26,2 | 6,8 |
| 5 | `224249` | 13 | 26,1 | 3,9 |
| 6 | `220044` | 15 | 26,0 | 4,0 |
| 7 | `220315` | 12 | 26,0 | 4,7 |
| 8 | `221926` | 15 | 25,9 | 3,3 |
| 9 | `220083` | 14 | 25,5 | 5,1 |
| 10 | `224583` | 11 | 25,4 | 6,0 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220630` | 10 | 28,8 | 4,9 |
| 2 | `222158` | 13 | 27,1 | 5,0 |
| 3 | `224904` | 13 | 27,0 | 4,5 |
| 4 | `224157` | 11 | 26,2 | 6,8 |
| 5 | `224249` | 13 | 26,1 | 3,9 |
| 6 | `220044` | 15 | 26,0 | 4,0 |
| 7 | `220315` | 12 | 26,0 | 4,7 |
| 8 | `221926` | 15 | 25,9 | 3,3 |
| 9 | `220083` | 14 | 25,5 | 5,1 |
| 10 | `224583` | 11 | 25,4 | 6,0 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220630` | 10 | 28,8 | 4,9 |
| 2 | `222158` | 13 | 27,1 | 5,0 |
| 3 | `224904` | 13 | 27,0 | 4,5 |
| 4 | `224157` | 11 | 26,2 | 6,8 |
| 5 | `224249` | 13 | 26,1 | 3,9 |
| 6 | `220044` | 15 | 26,0 | 4,0 |
| 7 | `220315` | 12 | 26,0 | 4,7 |
| 8 | `221926` | 15 | 25,9 | 3,3 |
| 9 | `220083` | 14 | 25,5 | 5,1 |
| 10 | `224583` | 11 | 25,4 | 6,0 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ced17e9b90d751b5c0113c3021e9bbb723d23e40/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ced17e9b90d751b5c0113c3021e9bbb723d23e40/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ced17e9b90d751b5c0113c3021e9bbb723d23e40/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 13 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 231 | 93,6 |
| 2 | Mülheim | Mülheim | 155 | 21,6 |
| 3 | Neustadt/Süd | Innenstadt | 143 | 49,9 |
| 4 | Altstadt/Süd | Innenstadt | 107 | 46,2 |
| 5 | Neustadt/Nord | Innenstadt | 107 | 30,9 |
| 6 | Deutz | Innenstadt | 102 | 19,2 |
| 7 | Ehrenfeld | Ehrenfeld | 86 | 22,7 |
| 8 | Neuehrenfeld | Ehrenfeld | 82 | 32,4 |
| 9 | Kalk | Kalk | 73 | 25,1 |
| 10 | Bickendorf | Ehrenfeld | 72 | 31,2 |
| 11 | Niehl | Nippes | 68 | 5,7 |
| 12 | Sülz | Lindenthal | 67 | 13,0 |
| 13 | Nippes | Nippes | 66 | 22,0 |
| 14 | Zollstock | Rodenkirchen | 55 | 10,9 |
| 15 | Poll | Porz | 49 | 9,5 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 690 | 29,7 % | 42,1 |
| Ehrenfeld | 308 | 13,2 % | 12,8 |
| Mülheim | 300 | 12,9 % | 5,7 |
| Nippes | 270 | 11,6 % | 8,6 |
| Lindenthal | 242 | 10,4 % | 5,8 |
| Kalk | 194 | 8,3 % | 5,1 |
| Rodenkirchen | 189 | 8,1 % | 3,5 |
| Porz | 85 | 3,7 % | 1,1 |
| Chorweiler | 47 | 2,0 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ced17e9b90d751b5c0113c3021e9bbb723d23e40/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **17–18 Uhr** (1.033 Fahrten). Ø Strecke heute: **1.680 m** Luftlinie, Ø Geschwindigkeit: **7,9 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

Noch keine Vortage erfasst.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 0 | – | – | – | – | – |
| 01–02 Uhr | 0 | – | – | – | – | – |
| 02–03 Uhr | 0 | – | – | – | – | – |
| 03–04 Uhr | 0 | – | – | – | – | – |
| 04–05 Uhr | 0 | – | – | – | – | – |
| 05–06 Uhr | 0 | – | – | – | – | – |
| 06–07 Uhr | 0 | – | – | – | – | – |
| 07–08 Uhr | 80 | – | 1.696 | – | 10,4 | – |
| 08–09 Uhr | 297 | – | 1.488 | – | 7,3 | – |
| 09–10 Uhr | 456 | – | 1.535 | – | 8,6 | – |
| 10–11 Uhr | 470 | – | 1.431 | – | 7,4 | – |
| 11–12 Uhr | 461 | – | 1.518 | – | 7,9 | – |
| 12–13 Uhr | 690 | – | 1.586 | – | 7,5 | – |
| 13–14 Uhr | 897 | – | 1.685 | – | 7,6 | – |
| 14–15 Uhr | 936 | – | 2.004 | – | 8,2 | – |
| 15–16 Uhr | 781 | – | 1.573 | – | 7,4 | – |
| 16–17 Uhr | 750 | – | 1.585 | – | 7,5 | – |
| 17–18 Uhr | 1.033 | – | 2.129 | – | 8,1 | – |
| 18–19 Uhr | 975 | – | 1.735 | – | 8,1 | – |
| 19–20 Uhr | 854 | – | 1.544 | – | 7,9 | – |
| 20–21 Uhr | 669 | – | 1.452 | – | 8,4 | – |
| 21–22 Uhr | 20 | – | 652 | – | 9,8 | – |
| 22–23 Uhr | 0 | – | – | – | – | – |
| 23–24 Uhr | 0 | – | – | – | – | – |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ced17e9b90d751b5c0113c3021e9bbb723d23e40/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Altstadt/Süd ↔ Neustadt/Süd | 223 | 1,1 |
| 2 | Ehrenfeld ↔ Neuehrenfeld | 213 | 1,1 |
| 3 | Neustadt/Süd ↔ Sülz | 210 | 1,6 |
| 4 | Altstadt/Nord ↔ Neustadt/Nord | 209 | 1,1 |
| 5 | Lindenthal ↔ Neustadt/Süd | 200 | 1,6 |
| 6 | Neustadt/Nord ↔ Neustadt/Süd | 160 | 1,7 |
| 7 | Lindenthal ↔ Sülz | 159 | 1,2 |
| 8 | Altstadt/Nord ↔ Neustadt/Süd | 145 | 1,7 |
| 9 | Altstadt/Nord ↔ Altstadt/Süd | 142 | 1,2 |
| 10 | Ehrenfeld ↔ Lindenthal | 134 | 2,1 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `220090` | Anna-Lindh-Str. | 14 Std. |
| 2 | `220012` | Merheim | 14 Std. |
| 3 | `225039` | Lindenthal | 14 Std. |
| 4 | `29852` | Bickendorf | 14 Std. |
| 5 | `220000` | außerhalb Kölns | 14 Std. |
| 6 | `220081` | Fühlinger See/Stallagsbergweg | 14 Std. |
| 7 | `220077` | Chorweilerbad (R) | 14 Std. |
| 8 | `220006` | Zündorf Ranzeler Str. | 14 Std. |
| 9 | `225058` | Mülheim | 14 Std. |
| 10 | `220072` | S-Bahn Dellbrück (R) | 14 Std. |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/ced17e9b90d751b5c0113c3021e9bbb723d23e40/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Sa 12.12. | 9.369 | 15.742,5 | 35 | 2.388 | 165 |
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
