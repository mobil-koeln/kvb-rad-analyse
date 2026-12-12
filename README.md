# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-12.%20Dezember%202026%2C%2015%3A07%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 12. Dezember 2026, 15:07 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.342-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.342"> <img src="https://img.shields.io/badge/Fahrten%20heute-4.146-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 4.146"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f76455447a9fa061fa2909719d8870f64485398a/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.342 |
| … davon an einer Station | 861 |
| … davon frei im Stadtgebiet abgestellt | 1.481 |
| … davon außerhalb der Kölner Stadtgrenze | 81 |
| Fahrten heute | 4.146 |
| Bewegte Räder heute | 1.441 |
| Gefahrene Strecke heute (Luftlinie) | 6.702,6 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.617 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,2 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 8,2 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 4.146 |
| Abrufe des Live-Feeds | 92 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f76455447a9fa061fa2909719d8870f64485398a/docs/images/top-raeder.svg" width="800"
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
| 1 | `222288` | 10 | 19,5 | 6,4 |
| 2 | `224602` | 8 | 17,2 | 3,8 |
| 3 | `224503` | 7 | 16,0 | 4,9 |
| 4 | `221086` | 10 | 15,3 | 2,5 |
| 5 | `220083` | 8 | 15,2 | 4,5 |
| 6 | `224497` | 7 | 15,1 | 4,8 |
| 7 | `223008` | 6 | 15,0 | 4,4 |
| 8 | `224929` | 6 | 14,6 | 4,8 |
| 9 | `221026` | 5 | 14,2 | 6,1 |
| 10 | `220315` | 8 | 14,2 | 3,8 |

</td>
<td valign="top">

<b>Diese Woche (KW 50)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222288` | 10 | 19,5 | 6,4 |
| 2 | `224602` | 8 | 17,2 | 3,8 |
| 3 | `224503` | 7 | 16,0 | 4,9 |
| 4 | `221086` | 10 | 15,3 | 2,5 |
| 5 | `220083` | 8 | 15,2 | 4,5 |
| 6 | `224497` | 7 | 15,1 | 4,8 |
| 7 | `223008` | 6 | 15,0 | 4,4 |
| 8 | `224929` | 6 | 14,6 | 4,8 |
| 9 | `221026` | 5 | 14,2 | 6,1 |
| 10 | `220315` | 8 | 14,2 | 3,8 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222288` | 10 | 19,5 | 6,4 |
| 2 | `224602` | 8 | 17,2 | 3,8 |
| 3 | `224503` | 7 | 16,0 | 4,9 |
| 4 | `221086` | 10 | 15,3 | 2,5 |
| 5 | `220083` | 8 | 15,2 | 4,5 |
| 6 | `224497` | 7 | 15,1 | 4,8 |
| 7 | `223008` | 6 | 15,0 | 4,4 |
| 8 | `224929` | 6 | 14,6 | 4,8 |
| 9 | `221026` | 5 | 14,2 | 6,1 |
| 10 | `220315` | 8 | 14,2 | 3,8 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222288` | 10 | 19,5 | 6,4 |
| 2 | `224602` | 8 | 17,2 | 3,8 |
| 3 | `224503` | 7 | 16,0 | 4,9 |
| 4 | `221086` | 10 | 15,3 | 2,5 |
| 5 | `220083` | 8 | 15,2 | 4,5 |
| 6 | `224497` | 7 | 15,1 | 4,8 |
| 7 | `223008` | 6 | 15,0 | 4,4 |
| 8 | `224929` | 6 | 14,6 | 4,8 |
| 9 | `221026` | 5 | 14,2 | 6,1 |
| 10 | `220315` | 8 | 14,2 | 3,8 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f76455447a9fa061fa2909719d8870f64485398a/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f76455447a9fa061fa2909719d8870f64485398a/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f76455447a9fa061fa2909719d8870f64485398a/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 13 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 228 | 92,4 |
| 2 | Müngersdorf | Lindenthal | 225 | 44,4 |
| 3 | Mülheim | Mülheim | 142 | 19,8 |
| 4 | Niehl | Nippes | 86 | 7,2 |
| 5 | Deutz | Innenstadt | 81 | 15,3 |
| 6 | Braunsfeld | Lindenthal | 79 | 46,2 |
| 7 | Kalk | Kalk | 77 | 26,5 |
| 8 | Altstadt/Süd | Innenstadt | 66 | 28,5 |
| 9 | Neustadt/Süd | Innenstadt | 64 | 22,4 |
| 10 | Ehrenfeld | Ehrenfeld | 62 | 16,4 |
| 11 | Bickendorf | Ehrenfeld | 61 | 26,4 |
| 12 | Nippes | Nippes | 60 | 20,0 |
| 13 | Ossendorf | Ehrenfeld | 57 | 8,4 |
| 14 | Zollstock | Rodenkirchen | 53 | 10,5 |
| 15 | Sülz | Lindenthal | 48 | 9,3 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 480 | 21,2 % | 29,3 |
| Lindenthal | 470 | 20,8 % | 11,3 |
| Mülheim | 277 | 12,2 % | 5,3 |
| Nippes | 275 | 12,2 % | 8,7 |
| Ehrenfeld | 236 | 10,4 % | 9,8 |
| Kalk | 202 | 8,9 % | 5,4 |
| Rodenkirchen | 194 | 8,6 % | 3,6 |
| Porz | 80 | 3,5 % | 1,0 |
| Chorweiler | 48 | 2,1 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f76455447a9fa061fa2909719d8870f64485398a/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **13–14 Uhr** (895 Fahrten). Ø Strecke heute: **1.617 m** Luftlinie, Ø Geschwindigkeit: **8,2 km/h**.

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
| 10–11 Uhr | 469 | – | 1.429 | – | 7,7 | – |
| 11–12 Uhr | 461 | – | 1.518 | – | 7,9 | – |
| 12–13 Uhr | 688 | – | 1.588 | – | 8,0 | – |
| 13–14 Uhr | 895 | – | 1.683 | – | 8,0 | – |
| 14–15 Uhr | 799 | – | 1.822 | – | 9,0 | – |
| 15–16 Uhr | 1 | – | 439 | – | 15,8 | – |
| 16–17 Uhr | 0 | – | – | – | – | – |
| 17–18 Uhr | 0 | – | – | – | – | – |
| 18–19 Uhr | 0 | – | – | – | – | – |
| 19–20 Uhr | 0 | – | – | – | – | – |
| 20–21 Uhr | 0 | – | – | – | – | – |
| 21–22 Uhr | 0 | – | – | – | – | – |
| 22–23 Uhr | 0 | – | – | – | – | – |
| 23–24 Uhr | 0 | – | – | – | – | – |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f76455447a9fa061fa2909719d8870f64485398a/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 109 | 1,5 |
| 2 | Ehrenfeld ↔ Neuehrenfeld | 95 | 1,1 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 90 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 86 | 1,0 |
| 5 | Lindenthal ↔ Sülz | 80 | 1,2 |
| 6 | Neustadt/Süd ↔ Sülz | 77 | 1,6 |
| 7 | Sülz ↔ Zollstock | 69 | 1,3 |
| 8 | Ehrenfeld ↔ Lindenthal | 64 | 2,2 |
| 9 | Altstadt/Nord ↔ Neustadt/Süd | 64 | 1,7 |
| 10 | Neustadt/Nord ↔ Nippes | 59 | 1,5 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225106` | Urbach | 8 Std. |
| 2 | `29852` | Bickendorf | 8 Std. |
| 3 | `220000` | außerhalb Kölns | 8 Std. |
| 4 | `225085` | Bergisch Gladbach S/Busbahnhof KVB | 8 Std. |
| 5 | `225083` | Butzweiler Hof | 8 Std. |
| 6 | `225075` | Bilderstöckchen | 8 Std. |
| 7 | `225073` | Mülheim | 8 Std. |
| 8 | `225068` | Mülheim | 8 Std. |
| 9 | `225064` | Niehl | 8 Std. |
| 10 | `225058` | Mülheim | 8 Std. |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f76455447a9fa061fa2909719d8870f64485398a/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Sa 12.12. | 4.146 | 6.702,6 | 4 | 2.432 | 92 |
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
