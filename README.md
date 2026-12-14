# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-14.%20Dezember%202026%2C%2007%3A31%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 14. Dezember 2026, 07:31 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.416-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.416"> <img src="https://img.shields.io/badge/Fahrten%20heute-823-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 823"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/2f1a6092d8c25e295579ff775cbd57bfd259975d/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.416 |
| … davon an einer Station | 674 |
| … davon frei im Stadtgebiet abgestellt | 1.742 |
| … davon außerhalb der Kölner Stadtgrenze | 83 |
| Fahrten heute | 823 |
| Bewegte Räder heute | 594 |
| Gefahrene Strecke heute (Luftlinie) | 1.253,3 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.523 m |
| Typische Fahrzeit heute (Median, geschätzt) | 5 min |
| Ø Geschwindigkeit heute (Luftlinie) | 9,8 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,5 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 21.395 |
| Abrufe des Live-Feeds | 579 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/2f1a6092d8c25e295579ff775cbd57bfd259975d/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Mo, 14. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224758` | 3 | 9,9 | 5,3 |
| 2 | `221875` | 1 | 9,4 | 9,4 |
| 3 | `223251` | 4 | 9,4 | 3,7 |
| 4 | `225023` | 4 | 8,9 | 6,0 |
| 5 | `221023` | 1 | 8,6 | 8,6 |
| 6 | `224244` | 3 | 8,4 | 5,4 |
| 7 | `220235` | 4 | 8,2 | 2,7 |
| 8 | `223667` | 4 | 8,0 | 3,3 |
| 9 | `224039` | 3 | 7,9 | 3,5 |
| 10 | `222884` | 1 | 7,9 | 7,9 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224758` | 3 | 9,9 | 5,3 |
| 2 | `221875` | 1 | 9,4 | 9,4 |
| 3 | `223251` | 4 | 9,4 | 3,7 |
| 4 | `225023` | 4 | 8,9 | 6,0 |
| 5 | `221023` | 1 | 8,6 | 8,6 |
| 6 | `224244` | 3 | 8,4 | 5,4 |
| 7 | `220235` | 4 | 8,2 | 2,7 |
| 8 | `223667` | 4 | 8,0 | 3,3 |
| 9 | `224039` | 3 | 7,9 | 3,5 |
| 10 | `222884` | 1 | 7,9 | 7,9 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222641` | 22 | 56,8 | 6,5 |
| 2 | `223092` | 27 | 54,9 | 5,0 |
| 3 | `224325` | 25 | 54,5 | 5,8 |
| 4 | `220198` | 20 | 52,5 | 7,5 |
| 5 | `222017` | 26 | 50,6 | 6,5 |
| 6 | `220124` | 26 | 50,6 | 5,0 |
| 7 | `223419` | 30 | 49,0 | 4,1 |
| 8 | `224583` | 25 | 48,9 | 6,0 |
| 9 | `223001` | 30 | 48,5 | 5,1 |
| 10 | `224302` | 25 | 47,8 | 4,8 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222641` | 22 | 56,8 | 6,5 |
| 2 | `223092` | 27 | 54,9 | 5,0 |
| 3 | `224325` | 25 | 54,5 | 5,8 |
| 4 | `220198` | 20 | 52,5 | 7,5 |
| 5 | `222017` | 26 | 50,6 | 6,5 |
| 6 | `220124` | 26 | 50,6 | 5,0 |
| 7 | `223419` | 30 | 49,0 | 4,1 |
| 8 | `224583` | 25 | 48,9 | 6,0 |
| 9 | `223001` | 30 | 48,5 | 5,1 |
| 10 | `224302` | 25 | 47,8 | 4,8 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/2f1a6092d8c25e295579ff775cbd57bfd259975d/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/2f1a6092d8c25e295579ff775cbd57bfd259975d/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/2f1a6092d8c25e295579ff775cbd57bfd259975d/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Mülheim | Mülheim | 154 | 21,5 |
| 2 | Lindenthal | Lindenthal | 130 | 17,0 |
| 3 | Sülz | Lindenthal | 101 | 19,6 |
| 4 | Deutz | Innenstadt | 91 | 17,2 |
| 5 | Altstadt/Nord | Innenstadt | 90 | 36,5 |
| 6 | Zollstock | Rodenkirchen | 89 | 17,7 |
| 7 | Niehl | Nippes | 88 | 7,4 |
| 8 | Nippes | Nippes | 88 | 29,3 |
| 9 | Bickendorf | Ehrenfeld | 86 | 37,3 |
| 10 | Ossendorf | Ehrenfeld | 75 | 11,0 |
| 11 | Altstadt/Süd | Innenstadt | 75 | 32,4 |
| 12 | Kalk | Kalk | 65 | 22,3 |
| 13 | Neustadt/Süd | Innenstadt | 61 | 21,3 |
| 14 | Ehrenfeld | Ehrenfeld | 61 | 16,1 |
| 15 | Bilderstöckchen | Nippes | 60 | 16,0 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Lindenthal | 412 | 17,7 % | 9,9 |
| Innenstadt | 367 | 15,7 % | 22,4 |
| Nippes | 321 | 13,8 % | 10,2 |
| Mülheim | 299 | 12,8 % | 5,7 |
| Ehrenfeld | 290 | 12,4 % | 12,0 |
| Rodenkirchen | 266 | 11,4 % | 4,9 |
| Kalk | 223 | 9,6 % | 5,9 |
| Porz | 103 | 4,4 % | 1,3 |
| Chorweiler | 52 | 2,2 % | 0,8 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/2f1a6092d8c25e295579ff775cbd57bfd259975d/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **06–07 Uhr** (254 Fahrten). Ø Strecke heute: **1.523 m** Luftlinie, Ø Geschwindigkeit: **9,8 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 2 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 100 | 503,0 | 1.714 | 1.983 | 9,2 | 7,6 |
| 01–02 Uhr | 62 | 392,0 | 2.322 | 1.934 | 10,8 | 8,7 |
| 02–03 Uhr | 41 | 223,0 | 1.787 | 1.831 | 7,7 | 7,3 |
| 03–04 Uhr | 37 | 185,0 | 1.572 | 1.899 | 9,5 | 8,2 |
| 04–05 Uhr | 39 | 116,0 | 2.006 | 1.802 | 10,2 | 7,3 |
| 05–06 Uhr | 97 | 91,0 | 1.603 | 1.630 | 10,2 | 3,2 |
| 06–07 Uhr | 254 | 55,0 | 1.378 | 1.467 | 9,9 | 3,2 |
| 07–08 Uhr | 193 | 70,5 | 1.154 | 1.620 | 9,9 | 8,9 |
| 08–09 Uhr | 0 | 214,0 | – | 1.529 | – | 7,4 |
| 09–10 Uhr | 0 | 372,0 | – | 1.578 | – | 8,5 |
| 10–11 Uhr | 0 | 441,0 | – | 1.517 | – | 7,3 |
| 11–12 Uhr | 0 | 478,5 | – | 1.608 | – | 7,6 |
| 12–13 Uhr | 0 | 657,5 | – | 1.657 | – | 7,5 |
| 13–14 Uhr | 0 | 788,0 | – | 1.704 | – | 7,2 |
| 14–15 Uhr | 0 | 769,0 | – | 1.884 | – | 7,5 |
| 15–16 Uhr | 0 | 720,5 | – | 1.647 | – | 7,6 |
| 16–17 Uhr | 0 | 744,5 | – | 1.591 | – | 7,7 |
| 17–18 Uhr | 0 | 868,0 | – | 1.963 | – | 7,1 |
| 18–19 Uhr | 0 | 806,5 | – | 1.664 | – | 8,0 |
| 19–20 Uhr | 0 | 727,0 | – | 1.579 | – | 7,1 |
| 20–21 Uhr | 0 | 588,5 | – | 1.558 | – | 8,3 |
| 21–22 Uhr | 0 | 494,5 | – | 1.455 | – | 6,7 |
| 22–23 Uhr | 0 | 418,5 | – | 1.640 | – | 7,7 |
| 23–24 Uhr | 0 | 345,0 | – | 1.696 | – | 7,8 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/2f1a6092d8c25e295579ff775cbd57bfd259975d/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Neustadt/Süd ↔ Sülz | 508 | 1,6 |
| 2 | Altstadt/Süd ↔ Neustadt/Süd | 503 | 1,1 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 498 | 1,1 |
| 4 | Lindenthal ↔ Neustadt/Süd | 481 | 1,6 |
| 5 | Ehrenfeld ↔ Neuehrenfeld | 456 | 1,1 |
| 6 | Lindenthal ↔ Sülz | 441 | 1,2 |
| 7 | Neustadt/Nord ↔ Neustadt/Süd | 389 | 1,7 |
| 8 | Ehrenfeld ↔ Neustadt/Nord | 381 | 1,8 |
| 9 | Ehrenfeld ↔ Lindenthal | 331 | 2,2 |
| 10 | Altstadt/Nord ↔ Altstadt/Süd | 326 | 1,2 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `220035` | Rösrather Str./Gröppersgasse | 48 Std. |
| 2 | `29852` | Bickendorf | 48 Std. |
| 3 | `220000` | außerhalb Kölns | 48 Std. |
| 4 | `225085` | Bergisch Gladbach S/Busbahnhof KVB | 48 Std. |
| 5 | `220006` | Zündorf Ranzeler Str. | 48 Std. |
| 6 | `220033` | außerhalb Kölns | 48 Std. |
| 7 | `223692` | Fühlinger See/Stallagsbergweg | 48 Std. |
| 8 | `221817` | Rath/Heumar | 48 Std. |
| 9 | `221816` | (H) Buschfeldstr. | 48 Std. |
| 10 | `221815` | Weidenpesch | 48 Std. |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/2f1a6092d8c25e295579ff775cbd57bfd259975d/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Mo 14.12. | 823 | 1.253,3 | 11 | 2.508 | 92 |
| So 13.12. | 9.528 | 16.125,2 | 49 | 2.427 | 288 |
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
