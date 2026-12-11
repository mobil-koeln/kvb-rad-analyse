# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-11.%20Dezember%202026%2C%2022%3A19%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 11. Dezember 2026, 22:19 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.453-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.453"> <img src="https://img.shields.io/badge/Fahrten%20heute-1.439-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 1.439"></p>
<!-- /generated:lastrun -->

Ein offenes Datenprodukt zu den **KVB-Rädern in Köln**. Alle zehn Minuten liest eine Pipeline den
Live-Feed von nextbike, schreibt mit, **wo jedes Rad steht** und **wann es sich bewegt hat**, und erzeugt
diese Seite neu.

* **Wer fährt am meisten:** die meistgefahrenen Räder heute, diese Woche, diesen Monat und dieses Jahr.
* **Wo die Räder stehen:** je Stadtteil und Stadtbezirk, als Karte von Weiß (keine) bis Rot (die meisten).
* **Wann gefahren wird:** Fahrten pro Stunde, Ø Strecke und Ø Geschwindigkeit je Stunde.
* **Offene Historie:** alle Positionswechsel als CSV in [`data/`](data), frei weiterverwendbar.

## Auf einen Blick

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.453 |
| … davon an einer Station | 707 |
| … davon frei im Stadtgebiet abgestellt | 1.746 |
| … davon außerhalb der Kölner Stadtgrenze | 81 |
| Fahrten heute | 1.439 |
| Bewegte Räder heute | 937 |
| Gefahrene Strecke heute (Luftlinie) | 2.291,0 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.592 m |
| Typische Fahrzeit heute (Median, geschätzt) | 14 min |
| Ø Geschwindigkeit heute (Luftlinie) | 5,8 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 5,8 km/h |
| Fahrten seit Beginn (11. Dezember 2026) | 1.439 |
| Abrufe des Live-Feeds | 12 |
<!-- /generated:kennzahlen -->

## Welche Räder fahren am meisten?

Gezählt werden die Kilometer Luftlinie aller erkannten Fahrten eines Rades. Die Kalenderwoche beginnt am Montag.

<!-- generated:top -->
<table>
<tr>
<td valign="top">

<b>Heute (Fr, 11. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220570` | 4 | 9,2 | 2,3 |
| 2 | `223839` | 1 | 9,0 | 9,0 |
| 3 | `223934` | 1 | 9,0 | 9,0 |
| 4 | `220849` | 3 | 9,0 | 4,1 |
| 5 | `222705` | 3 | 8,9 | 4,2 |
| 6 | `224589` | 3 | 8,8 | 4,0 |
| 7 | `220374` | 2 | 8,8 | 5,8 |
| 8 | `221425` | 3 | 8,6 | 4,0 |
| 9 | `222029` | 4 | 8,5 | 3,3 |
| 10 | `221958` | 1 | 8,4 | 8,4 |

</td>
<td valign="top">

<b>Diese Woche (KW 50)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220570` | 4 | 9,2 | 2,3 |
| 2 | `223839` | 1 | 9,0 | 9,0 |
| 3 | `223934` | 1 | 9,0 | 9,0 |
| 4 | `220849` | 3 | 9,0 | 4,1 |
| 5 | `222705` | 3 | 8,9 | 4,2 |
| 6 | `224589` | 3 | 8,8 | 4,0 |
| 7 | `220374` | 2 | 8,8 | 5,8 |
| 8 | `221425` | 3 | 8,6 | 4,0 |
| 9 | `222029` | 4 | 8,5 | 3,3 |
| 10 | `221958` | 1 | 8,4 | 8,4 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220570` | 4 | 9,2 | 2,3 |
| 2 | `223839` | 1 | 9,0 | 9,0 |
| 3 | `223934` | 1 | 9,0 | 9,0 |
| 4 | `220849` | 3 | 9,0 | 4,1 |
| 5 | `222705` | 3 | 8,9 | 4,2 |
| 6 | `224589` | 3 | 8,8 | 4,0 |
| 7 | `220374` | 2 | 8,8 | 5,8 |
| 8 | `221425` | 3 | 8,6 | 4,0 |
| 9 | `222029` | 4 | 8,5 | 3,3 |
| 10 | `221958` | 1 | 8,4 | 8,4 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220570` | 4 | 9,2 | 2,3 |
| 2 | `223839` | 1 | 9,0 | 9,0 |
| 3 | `223934` | 1 | 9,0 | 9,0 |
| 4 | `220849` | 3 | 9,0 | 4,1 |
| 5 | `222705` | 3 | 8,9 | 4,2 |
| 6 | `224589` | 3 | 8,8 | 4,0 |
| 7 | `220374` | 2 | 8,8 | 5,8 |
| 8 | `221425` | 3 | 8,6 | 4,0 |
| 9 | `222029` | 4 | 8,5 | 3,3 |
| 10 | `221958` | 1 | 8,4 | 8,4 |

</td>
</tr>
</table>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Weiß (keine) bis Rot (die meisten)"></td>
    <td width="50%"><img src="docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Weiß (keine) bis Rot (die meisten)"></td>
  </tr>
  <tr>
    <td align="center"><sub>Räder je Stadtteil</sub></td>
    <td align="center"><sub>Dichte der Räder in Waben</sub></td>
  </tr>
</table>

<!-- generated:stadtteile -->
**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 193 | 78,2 |
| 2 | Ehrenfeld | Ehrenfeld | 163 | 43,1 |
| 3 | Mülheim | Mülheim | 157 | 21,9 |
| 4 | Neustadt/Süd | Innenstadt | 150 | 52,4 |
| 5 | Altstadt/Süd | Innenstadt | 108 | 46,6 |
| 6 | Neustadt/Nord | Innenstadt | 98 | 28,3 |
| 7 | Sülz | Lindenthal | 95 | 18,4 |
| 8 | Deutz | Innenstadt | 85 | 16,0 |
| 9 | Niehl | Nippes | 82 | 6,9 |
| 10 | Kalk | Kalk | 78 | 26,8 |
| 11 | Bickendorf | Ehrenfeld | 75 | 32,5 |
| 12 | Nippes | Nippes | 75 | 25,0 |
| 13 | Lindenthal | Lindenthal | 56 | 7,3 |
| 14 | Zollstock | Rodenkirchen | 51 | 10,1 |
| 15 | Bilderstöckchen | Nippes | 48 | 12,8 |

In 13 von 86 Stadtteilen steht gerade kein einziges Rad.

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 634 | 26,7 % | 38,6 |
| Ehrenfeld | 354 | 14,9 % | 14,7 |
| Nippes | 297 | 12,5 % | 9,4 |
| Mülheim | 294 | 12,4 % | 5,6 |
| Lindenthal | 281 | 11,8 % | 6,8 |
| Kalk | 199 | 8,4 % | 5,3 |
| Rodenkirchen | 191 | 8,1 % | 3,5 |
| Porz | 74 | 3,1 % | 0,9 |
| Chorweiler | 48 | 2,0 % | 0,7 |
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<table>
  <tr>
    <td width="33%"><img src="docs/images/fahrten-pro-stunde.svg" width="100%"
       alt="Balkendiagramm: begonnene Fahrten je Stunde heute, mit dem Durchschnitt der Vortage als Linie"></td>
    <td width="33%"><img src="docs/images/distanz-pro-stunde.svg" width="100%"
       alt="Balkendiagramm: durchschnittliche Strecke einer Fahrt in Metern je Stunde heute, mit dem Durchschnitt der Vortage als Linie"></td>
    <td width="33%"><img src="docs/images/geschwindigkeit-pro-stunde.svg" width="100%"
       alt="Balkendiagramm: durchschnittliche Geschwindigkeit in km/h je Stunde heute, mit dem Durchschnitt der Vortage als Linie"></td>
  </tr>
  <tr>
    <td align="center"><sub>Fahrten pro Stunde</sub></td>
    <td align="center"><sub>Ø Strecke je Fahrt</sub></td>
    <td align="center"><sub>Ø Geschwindigkeit</sub></td>
  </tr>
</table>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **20–21 Uhr** (799 Fahrten). Ø Strecke heute: **1.592 m** Luftlinie, Ø Geschwindigkeit: **5,8 km/h**.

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
| 07–08 Uhr | 0 | – | – | – | – | – |
| 08–09 Uhr | 0 | – | – | – | – | – |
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
| 19–20 Uhr | 190 | – | 1.626 | – | 6,6 | – |
| 20–21 Uhr | 799 | – | 1.597 | – | 6,8 | – |
| 21–22 Uhr | 450 | – | 1.569 | – | 4,5 | – |
| 22–23 Uhr | 0 | – | – | – | – | – |
| 23–24 Uhr | 0 | – | – | – | – | – |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

**Häufigste Verbindungen zwischen zwei Stadtteilen** (letzte 30 Tage, beide Richtungen zusammen)

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Altstadt/Süd ↔ Neustadt/Süd | 51 | 1,1 |
| 2 | Ehrenfeld ↔ Neustadt/Nord | 50 | 1,8 |
| 3 | Neustadt/Süd ↔ Sülz | 46 | 1,6 |
| 4 | Lindenthal ↔ Neustadt/Süd | 33 | 1,6 |
| 5 | Ehrenfeld ↔ Neuehrenfeld | 32 | 1,1 |
| 6 | Altstadt/Nord ↔ Altstadt/Süd | 30 | 1,2 |
| 7 | Altstadt/Nord ↔ Neustadt/Süd | 28 | 1,8 |
| 8 | Neustadt/Nord ↔ Nippes | 28 | 1,3 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 28 | 1,6 |
| 10 | Ehrenfeld ↔ Neustadt/Süd | 25 | 2,4 |
<!-- /generated:verbindungen -->

**Am längsten unbewegt** (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225108` | Deutz | 3 Std. |
| 2 | `29852` | Bickendorf | 3 Std. |
| 3 | `220000` | außerhalb Kölns | 3 Std. |
| 4 | `220001` | St Andreas (R) | 3 Std. |
| 5 | `220003` | Ehrenfeld | 3 Std. |
| 6 | `220004` | Klettenberg | 3 Std. |
| 7 | `220005` | Obenmarspforten | 3 Std. |
| 8 | `220006` | Zündorf Ranzeler Str. | 3 Std. |
| 9 | `225106` | Urbach | 3 Std. |
| 10 | `220008` | Kalk | 3 Std. |
<!-- /generated:standzeit -->

## Verlauf

<p align="center">
  <img src="docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Fr 11.12. | 1.439 | 2.291,0 | 19 | 2.400 | 12 |
<!-- /generated:verlauf -->

## So entstehen die Zahlen

Der Feed zeigt nur **abgestellte** Räder. Ein Rad in Fahrt verschwindet aus dem Feed und taucht am Ziel
wieder auf. Die Pipeline vergleicht deshalb jeden Abruf mit der letzten bekannten Position jedes Rades:

* Steht ein Rad **mindestens 100 m** vom letzten Ort entfernt, zählt das als Bewegung. Kleinere Sprünge sind GPS-Rauschen.
* **Start** ist der letzte Abruf, in dem das Rad noch am alten Ort stand, **Ende** der erste Abruf am neuen Ort.
  Bei zehn Minuten Abstand sind Zeiten also auf etwa zehn Minuten genau.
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
make watch     # alle 10 Minuten abrufen, bis Strg+C
make test      # Tests
make geo       # Stadtteil-Grenzen neu vom Geoportal Köln laden
```

## Automatisierung

[`.github/workflows/collect.yml`](.github/workflows/collect.yml) läuft alle zehn Minuten: Feed abrufen,
Historie fortschreiben, Grafiken und README neu erzeugen, committen. GitHub startet geplante Läufe
manchmal verspätet, dann sind die Abstände größer. Über *Actions → Update KVB-Rad data → Run workflow*
lässt sich ein Lauf auch von Hand starten.

## Quellen und Lizenz

* **Positionen:** Live-Feed von nextbike für KVB-Rad Köln (`maps2.nextbike.net`, city=14), veröffentlicht über das
  [Open-Data-Angebot der KVB](https://kvb.koeln/service/open_data.html). Es gelten die dort genannten Nutzungsbedingungen.
* **Stadtteile:** [Geoportal der Stadt Köln](https://geoportal.stadt-koeln.de/), Dienst *Basiskarten/kgg*, Ebene *Stadtteil*.
* **Code:** MIT-Lizenz, siehe [LICENSE](LICENSE).

Dieses Projekt ist privat und steht in keiner Verbindung zur KVB, zu nextbike oder zur Stadt Köln.
