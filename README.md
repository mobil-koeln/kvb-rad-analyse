# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-12.%20Dezember%202026%2C%2008%3A27%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 12. Dezember 2026, 08:27 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.515-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.515"> <img src="https://img.shields.io/badge/Fahrten%20heute-129-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 129"></p>
<!-- /generated:lastrun -->

Ein offenes Datenprodukt zu den **KVB-Rädern in Köln**. Alle fünf Minuten liest eine Pipeline den
Live-Feed von nextbike, schreibt mit, **wo jedes Rad steht** und **wann es sich bewegt hat**, und erzeugt
diese Seite neu.

* **Wer fährt am meisten:** die meistgefahrenen Räder heute, diese Woche, diesen Monat und dieses Jahr.
* **Wo die Räder stehen:** je Stadtteil und Stadtbezirk, als Karte von Dunkelgrau (keine) bis Rot (die meisten).
* **Wann gefahren wird:** Fahrten pro Stunde, Ø Strecke und Ø Geschwindigkeit je Stunde.
* **Offene Historie:** alle Positionswechsel als CSV in [`data/`](data), frei weiterverwendbar.

## Auf einen Blick

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f0432ba7a40a0658c73dc1d7c236055f9572c9d2/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.515 |
| … davon an einer Station | 677 |
| … davon frei im Stadtgebiet abgestellt | 1.838 |
| … davon außerhalb der Kölner Stadtgrenze | 84 |
| Fahrten heute | 129 |
| Bewegte Räder heute | 121 |
| Gefahrene Strecke heute (Luftlinie) | 197,3 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.530 m |
| Typische Fahrzeit heute (Median, geschätzt) | 5 min |
| Ø Geschwindigkeit heute (Luftlinie) | 10,4 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 10,4 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 129 |
| Abrufe des Live-Feeds | 12 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f0432ba7a40a0658c73dc1d7c236055f9572c9d2/docs/images/top-raeder.svg" width="800"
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
| 1 | `220255` | 1 | 5,9 | 5,9 |
| 2 | `220556` | 1 | 5,8 | 5,8 |
| 3 | `223854` | 1 | 5,1 | 5,1 |
| 4 | `224872` | 2 | 4,9 | 3,6 |
| 5 | `224944` | 1 | 4,6 | 4,6 |
| 6 | `221807` | 2 | 4,6 | 2,9 |
| 7 | `223631` | 1 | 4,3 | 4,3 |
| 8 | `223874` | 1 | 4,0 | 4,0 |
| 9 | `221194` | 1 | 3,7 | 3,7 |
| 10 | `223681` | 1 | 3,6 | 3,6 |

</td>
<td valign="top">

<b>Diese Woche (KW 50)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220255` | 1 | 5,9 | 5,9 |
| 2 | `220556` | 1 | 5,8 | 5,8 |
| 3 | `223854` | 1 | 5,1 | 5,1 |
| 4 | `224872` | 2 | 4,9 | 3,6 |
| 5 | `224944` | 1 | 4,6 | 4,6 |
| 6 | `221807` | 2 | 4,6 | 2,9 |
| 7 | `223631` | 1 | 4,3 | 4,3 |
| 8 | `223874` | 1 | 4,0 | 4,0 |
| 9 | `221194` | 1 | 3,7 | 3,7 |
| 10 | `223681` | 1 | 3,6 | 3,6 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220255` | 1 | 5,9 | 5,9 |
| 2 | `220556` | 1 | 5,8 | 5,8 |
| 3 | `223854` | 1 | 5,1 | 5,1 |
| 4 | `224872` | 2 | 4,9 | 3,6 |
| 5 | `224944` | 1 | 4,6 | 4,6 |
| 6 | `221807` | 2 | 4,6 | 2,9 |
| 7 | `223631` | 1 | 4,3 | 4,3 |
| 8 | `223874` | 1 | 4,0 | 4,0 |
| 9 | `221194` | 1 | 3,7 | 3,7 |
| 10 | `223681` | 1 | 3,6 | 3,6 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220255` | 1 | 5,9 | 5,9 |
| 2 | `220556` | 1 | 5,8 | 5,8 |
| 3 | `223854` | 1 | 5,1 | 5,1 |
| 4 | `224872` | 2 | 4,9 | 3,6 |
| 5 | `224944` | 1 | 4,6 | 4,6 |
| 6 | `221807` | 2 | 4,6 | 2,9 |
| 7 | `223631` | 1 | 4,3 | 4,3 |
| 8 | `223874` | 1 | 4,0 | 4,0 |
| 9 | `221194` | 1 | 3,7 | 3,7 |
| 10 | `223681` | 1 | 3,6 | 3,6 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f0432ba7a40a0658c73dc1d7c236055f9572c9d2/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f0432ba7a40a0658c73dc1d7c236055f9572c9d2/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f0432ba7a40a0658c73dc1d7c236055f9572c9d2/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 13 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Mülheim | Mülheim | 162 | 22,6 |
| 2 | Altstadt/Nord | Innenstadt | 127 | 51,4 |
| 3 | Nippes | Nippes | 123 | 41,0 |
| 4 | Sülz | Lindenthal | 119 | 23,1 |
| 5 | Zollstock | Rodenkirchen | 115 | 22,8 |
| 6 | Lindenthal | Lindenthal | 92 | 12,0 |
| 7 | Ehrenfeld | Ehrenfeld | 91 | 24,0 |
| 8 | Niehl | Nippes | 91 | 7,6 |
| 9 | Kalk | Kalk | 83 | 28,5 |
| 10 | Deutz | Innenstadt | 77 | 14,5 |
| 11 | Altstadt/Süd | Innenstadt | 75 | 32,4 |
| 12 | Neuehrenfeld | Ehrenfeld | 74 | 29,2 |
| 13 | Bickendorf | Ehrenfeld | 59 | 25,6 |
| 14 | Bilderstöckchen | Nippes | 58 | 15,5 |
| 15 | Bayenthal | Rodenkirchen | 57 | 44,3 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Lindenthal | 397 | 16,3 % | 9,5 |
| Innenstadt | 382 | 15,7 % | 23,3 |
| Nippes | 374 | 15,4 % | 11,9 |
| Rodenkirchen | 312 | 12,8 % | 5,7 |
| Ehrenfeld | 305 | 12,5 % | 12,7 |
| Mülheim | 302 | 12,4 % | 5,7 |
| Kalk | 229 | 9,4 % | 6,1 |
| Porz | 80 | 3,3 % | 1,0 |
| Chorweiler | 50 | 2,1 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f0432ba7a40a0658c73dc1d7c236055f9572c9d2/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **07–08 Uhr** (79 Fahrten). Ø Strecke heute: **1.530 m** Luftlinie, Ø Geschwindigkeit: **10,4 km/h**.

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
| 07–08 Uhr | 79 | – | 1.663 | – | 10,4 | – |
| 08–09 Uhr | 50 | – | 1.318 | – | 10,4 | – |
| 09–10 Uhr | 0 | – | – | – | – | – |
| 10–11 Uhr | 0 | – | – | – | – | – |
| 11–12 Uhr | 0 | – | – | – | – | – |
| 12–13 Uhr | 0 | – | – | – | – | – |
| 13–14 Uhr | 0 | – | – | – | – | – |
| 14–15 Uhr | 0 | – | – | – | – | – |
| 15–16 Uhr | 0 | – | – | – | – | – |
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f0432ba7a40a0658c73dc1d7c236055f9572c9d2/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Ehrenfeld ↔ Neuehrenfeld | 6 | 0,5 |
| 2 | Lindenthal ↔ Neustadt/Nord | 5 | 2,4 |
| 3 | Lindenthal ↔ Neustadt/Süd | 5 | 1,6 |
| 4 | Humboldt/Gremberg ↔ Kalk | 4 | 0,5 |
| 5 | Altstadt/Nord ↔ Neustadt/Nord | 4 | 1,4 |
| 6 | Ehrenfeld ↔ Lindenthal | 4 | 2,2 |
| 7 | Neustadt/Süd ↔ Zollstock | 4 | 1,7 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 3 | 0,9 |
| 9 | Lindenthal ↔ Sülz | 3 | 1,3 |
| 10 | Altstadt/Süd ↔ Lindenthal | 3 | 1,8 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225108` | Ehrenfeld | 54 min |
| 2 | `29852` | Bickendorf | 54 min |
| 3 | `220000` | außerhalb Kölns | 54 min |
| 4 | `225087` | Sülz | 54 min |
| 5 | `225086` | Ehrenfeld | 54 min |
| 6 | `225085` | Bergisch Gladbach S/Busbahnhof KVB | 54 min |
| 7 | `225084` | Zollstock | 54 min |
| 8 | `225083` | Butzweiler Hof | 54 min |
| 9 | `225082` | St Andreas (R) | 54 min |
| 10 | `225080` | Ehrenfeld | 54 min |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/f0432ba7a40a0658c73dc1d7c236055f9572c9d2/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Sa 12.12. | 129 | 197,3 | 0 | 2.528 | 12 |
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
