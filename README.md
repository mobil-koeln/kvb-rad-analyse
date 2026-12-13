# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-13.%20Dezember%202026%2C%2014%3A04%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 13. Dezember 2026, 14:04 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.372-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.372"> <img src="https://img.shields.io/badge/Fahrten%20heute-4.118-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 4.118"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/7dcbd58452b3ec0392c765d82f5bcc3995f2987e/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.372 |
| … davon an einer Station | 713 |
| … davon frei im Stadtgebiet abgestellt | 1.659 |
| … davon außerhalb der Kölner Stadtgrenze | 79 |
| Fahrten heute | 4.118 |
| Bewegte Räder heute | 1.399 |
| Gefahrene Strecke heute (Luftlinie) | 7.132,1 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.732 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,4 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,7 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 15.159 |
| Abrufe des Live-Feeds | 369 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/7dcbd58452b3ec0392c765d82f5bcc3995f2987e/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (So, 13. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220214` | 11 | 21,0 | 3,5 |
| 2 | `220946` | 9 | 19,2 | 6,4 |
| 3 | `222105` | 4 | 18,7 | 7,9 |
| 4 | `224096` | 7 | 17,8 | 4,7 |
| 5 | `223140` | 8 | 17,8 | 4,6 |
| 6 | `223669` | 6 | 17,8 | 6,7 |
| 7 | `220850` | 7 | 17,8 | 7,3 |
| 8 | `220013` | 6 | 17,6 | 4,6 |
| 9 | `220863` | 7 | 17,6 | 6,9 |
| 10 | `224604` | 10 | 17,5 | 3,2 |

</td>
<td valign="top">

<b>Diese Woche (KW 50)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222641` | 16 | 45,7 | 6,5 |
| 2 | `220124` | 21 | 41,5 | 5,0 |
| 3 | `223419` | 25 | 40,9 | 4,1 |
| 4 | `220863` | 19 | 40,3 | 6,9 |
| 5 | `221642` | 18 | 40,2 | 6,0 |
| 6 | `221926` | 22 | 40,1 | 4,9 |
| 7 | `222720` | 22 | 40,0 | 4,5 |
| 8 | `222105` | 11 | 39,9 | 7,9 |
| 9 | `224904` | 18 | 38,9 | 4,5 |
| 10 | `224583` | 18 | 38,5 | 6,0 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222641` | 16 | 45,7 | 6,5 |
| 2 | `220124` | 21 | 41,5 | 5,0 |
| 3 | `223419` | 25 | 40,9 | 4,1 |
| 4 | `220863` | 19 | 40,3 | 6,9 |
| 5 | `221642` | 18 | 40,2 | 6,0 |
| 6 | `221926` | 22 | 40,1 | 4,9 |
| 7 | `222720` | 22 | 40,0 | 4,5 |
| 8 | `222105` | 11 | 39,9 | 7,9 |
| 9 | `224904` | 18 | 38,9 | 4,5 |
| 10 | `224583` | 18 | 38,5 | 6,0 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222641` | 16 | 45,7 | 6,5 |
| 2 | `220124` | 21 | 41,5 | 5,0 |
| 3 | `223419` | 25 | 40,9 | 4,1 |
| 4 | `220863` | 19 | 40,3 | 6,9 |
| 5 | `221642` | 18 | 40,2 | 6,0 |
| 6 | `221926` | 22 | 40,1 | 4,9 |
| 7 | `222720` | 22 | 40,0 | 4,5 |
| 8 | `222105` | 11 | 39,9 | 7,9 |
| 9 | `224904` | 18 | 38,9 | 4,5 |
| 10 | `224583` | 18 | 38,5 | 6,0 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/7dcbd58452b3ec0392c765d82f5bcc3995f2987e/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/7dcbd58452b3ec0392c765d82f5bcc3995f2987e/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/7dcbd58452b3ec0392c765d82f5bcc3995f2987e/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 179 | 72,5 |
| 2 | Mülheim | Mülheim | 153 | 21,4 |
| 3 | Lindenthal | Lindenthal | 104 | 13,6 |
| 4 | Deutz | Innenstadt | 95 | 17,9 |
| 5 | Nippes | Nippes | 94 | 31,3 |
| 6 | Bickendorf | Ehrenfeld | 84 | 36,4 |
| 7 | Zollstock | Rodenkirchen | 80 | 15,9 |
| 8 | Sülz | Lindenthal | 77 | 14,9 |
| 9 | Niehl | Nippes | 71 | 5,9 |
| 10 | Kalk | Kalk | 68 | 23,4 |
| 11 | Neustadt/Süd | Innenstadt | 68 | 23,7 |
| 12 | Poll | Porz | 64 | 12,4 |
| 13 | Neustadt/Nord | Innenstadt | 62 | 17,9 |
| 14 | Altstadt/Süd | Innenstadt | 61 | 26,3 |
| 15 | Ehrenfeld | Ehrenfeld | 61 | 16,1 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 465 | 20,3 % | 28,3 |
| Lindenthal | 347 | 15,1 % | 8,3 |
| Mülheim | 301 | 13,1 % | 5,7 |
| Nippes | 300 | 13,1 % | 9,5 |
| Ehrenfeld | 275 | 12,0 % | 11,4 |
| Rodenkirchen | 247 | 10,8 % | 4,5 |
| Kalk | 200 | 8,7 % | 5,3 |
| Porz | 108 | 4,7 % | 1,4 |
| Chorweiler | 50 | 2,2 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/7dcbd58452b3ec0392c765d82f5bcc3995f2987e/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **12–13 Uhr** (619 Fahrten). Ø Strecke heute: **1.732 m** Luftlinie, Ø Geschwindigkeit: **8,4 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 1 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 503 | – | 1.983 | – | 7,6 | – |
| 01–02 Uhr | 392 | – | 1.934 | – | 8,7 | – |
| 02–03 Uhr | 223 | – | 1.831 | – | 7,3 | – |
| 03–04 Uhr | 185 | – | 1.899 | – | 8,2 | – |
| 04–05 Uhr | 116 | – | 1.802 | – | 7,3 | – |
| 05–06 Uhr | 89 | – | 1.637 | – | 6,8 | – |
| 06–07 Uhr | 54 | – | 1.484 | – | 9,6 | – |
| 07–08 Uhr | 61 | 80,0 | 1.521 | 1.696 | 7,3 | 10,4 |
| 08–09 Uhr | 131 | 297,0 | 1.621 | 1.488 | 7,6 | 7,3 |
| 09–10 Uhr | 288 | 456,0 | 1.645 | 1.535 | 8,4 | 8,6 |
| 10–11 Uhr | 410 | 470,0 | 1.616 | 1.431 | 8,8 | 7,4 |
| 11–12 Uhr | 493 | 461,0 | 1.682 | 1.518 | 9,1 | 7,9 |
| 12–13 Uhr | 619 | 691,0 | 1.710 | 1.587 | 8,9 | 7,1 |
| 13–14 Uhr | 554 | 897,0 | 1.539 | 1.685 | 9,1 | 7,6 |
| 14–15 Uhr | 0 | 938,0 | – | 2.006 | – | 7,4 |
| 15–16 Uhr | 0 | 781,0 | – | 1.573 | – | 7,4 |
| 16–17 Uhr | 0 | 750,0 | – | 1.585 | – | 7,5 |
| 17–18 Uhr | 0 | 1.036,0 | – | 2.128 | – | 7,1 |
| 18–19 Uhr | 0 | 975,0 | – | 1.735 | – | 8,1 |
| 19–20 Uhr | 0 | 860,0 | – | 1.541 | – | 7,1 |
| 20–21 Uhr | 0 | 700,0 | – | 1.513 | – | 8,1 |
| 21–22 Uhr | 0 | 576,0 | – | 1.431 | – | 5,8 |
| 22–23 Uhr | 0 | 554,0 | – | 1.636 | – | 8,6 |
| 23–24 Uhr | 0 | 519,0 | – | 1.725 | – | 7,8 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/7dcbd58452b3ec0392c765d82f5bcc3995f2987e/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Neustadt/Süd ↔ Sülz | 367 | 1,6 |
| 2 | Altstadt/Nord ↔ Neustadt/Nord | 355 | 1,1 |
| 3 | Lindenthal ↔ Neustadt/Süd | 346 | 1,6 |
| 4 | Ehrenfeld ↔ Neuehrenfeld | 341 | 1,1 |
| 5 | Altstadt/Süd ↔ Neustadt/Süd | 336 | 1,1 |
| 6 | Lindenthal ↔ Sülz | 293 | 1,3 |
| 7 | Neustadt/Nord ↔ Neustadt/Süd | 273 | 1,7 |
| 8 | Ehrenfeld ↔ Neustadt/Nord | 253 | 1,8 |
| 9 | Ehrenfeld ↔ Lindenthal | 240 | 2,1 |
| 10 | Neustadt/Süd ↔ Zollstock | 215 | 1,6 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225058` | Mülheim | 31 Std. |
| 2 | `220000` | außerhalb Kölns | 31 Std. |
| 3 | `225085` | Bergisch Gladbach S/Busbahnhof KVB | 31 Std. |
| 4 | `225092` | Teufelsbergstraße/Kallbergstraße | 31 Std. |
| 5 | `225047` | Humboldt/Gremberg | 31 Std. |
| 6 | `224037` | (H) Siedlung Mielenforst | 31 Std. |
| 7 | `225100` | Longerich (R) | 31 Std. |
| 8 | `29852` | Bickendorf | 31 Std. |
| 9 | `224040` | Bhf Stümpen - KVB | 31 Std. |
| 10 | `225106` | Urbach | 31 Std. |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/7dcbd58452b3ec0392c765d82f5bcc3995f2987e/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| So 13.12. | 4.118 | 7.132,1 | 20 | 2.454 | 170 |
| Sa 12.12. | 11.041 | 18.461,9 | 54 | 2.391 | 199 |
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
