# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-11.%20Dezember%202026%2C%2020%3A50%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 11. Dezember 2026, 20:50 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.445-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.445"> <img src="https://img.shields.io/badge/Fahrten%20heute-671-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 671"></p>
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
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.445 |
| … davon an einer Station | 719 |
| … davon frei im Stadtgebiet abgestellt | 1.726 |
| … davon außerhalb der Kölner Stadtgrenze | 83 |
| Fahrten heute | 671 |
| Bewegte Räder heute | 557 |
| Gefahrene Strecke heute (Luftlinie) | 970,5 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.446 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,6 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,6 km/h |
| Fahrten seit Beginn (11. Dezember 2026) | 671 |
| Abrufe des Live-Feeds | 9 |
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
| 1 | `220693` | 1 | 6,9 | 6,9 |
| 2 | `220570` | 3 | 6,9 | 2,3 |
| 3 | `224756` | 2 | 6,3 | 3,5 |
| 4 | `223520` | 1 | 6,1 | 6,1 |
| 5 | `224151` | 1 | 6,1 | 6,1 |
| 6 | `220223` | 2 | 6,1 | 4,1 |
| 7 | `220649` | 1 | 5,5 | 5,5 |
| 8 | `224153` | 1 | 5,2 | 5,2 |
| 9 | `223947` | 2 | 5,0 | 4,2 |
| 10 | `222415` | 1 | 4,9 | 4,9 |

</td>
<td valign="top">

<b>Diese Woche (KW 50)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220693` | 1 | 6,9 | 6,9 |
| 2 | `220570` | 3 | 6,9 | 2,3 |
| 3 | `224756` | 2 | 6,3 | 3,5 |
| 4 | `223520` | 1 | 6,1 | 6,1 |
| 5 | `224151` | 1 | 6,1 | 6,1 |
| 6 | `220223` | 2 | 6,1 | 4,1 |
| 7 | `220649` | 1 | 5,5 | 5,5 |
| 8 | `224153` | 1 | 5,2 | 5,2 |
| 9 | `223947` | 2 | 5,0 | 4,2 |
| 10 | `222415` | 1 | 4,9 | 4,9 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220693` | 1 | 6,9 | 6,9 |
| 2 | `220570` | 3 | 6,9 | 2,3 |
| 3 | `224756` | 2 | 6,3 | 3,5 |
| 4 | `223520` | 1 | 6,1 | 6,1 |
| 5 | `224151` | 1 | 6,1 | 6,1 |
| 6 | `220223` | 2 | 6,1 | 4,1 |
| 7 | `220649` | 1 | 5,5 | 5,5 |
| 8 | `224153` | 1 | 5,2 | 5,2 |
| 9 | `223947` | 2 | 5,0 | 4,2 |
| 10 | `222415` | 1 | 4,9 | 4,9 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220693` | 1 | 6,9 | 6,9 |
| 2 | `220570` | 3 | 6,9 | 2,3 |
| 3 | `224756` | 2 | 6,3 | 3,5 |
| 4 | `223520` | 1 | 6,1 | 6,1 |
| 5 | `224151` | 1 | 6,1 | 6,1 |
| 6 | `220223` | 2 | 6,1 | 4,1 |
| 7 | `220649` | 1 | 5,5 | 5,5 |
| 8 | `224153` | 1 | 5,2 | 5,2 |
| 9 | `223947` | 2 | 5,0 | 4,2 |
| 10 | `222415` | 1 | 4,9 | 4,9 |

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
| 1 | Altstadt/Nord | Innenstadt | 226 | 91,6 |
| 2 | Mülheim | Mülheim | 157 | 21,9 |
| 3 | Ehrenfeld | Ehrenfeld | 148 | 39,1 |
| 4 | Neustadt/Süd | Innenstadt | 124 | 43,3 |
| 5 | Altstadt/Süd | Innenstadt | 107 | 46,2 |
| 6 | Neustadt/Nord | Innenstadt | 107 | 30,9 |
| 7 | Deutz | Innenstadt | 86 | 16,2 |
| 8 | Niehl | Nippes | 81 | 6,8 |
| 9 | Bickendorf | Ehrenfeld | 81 | 35,1 |
| 10 | Nippes | Nippes | 81 | 27,0 |
| 11 | Sülz | Lindenthal | 77 | 14,9 |
| 12 | Kalk | Kalk | 67 | 23,0 |
| 13 | Klettenberg | Lindenthal | 51 | 28,6 |
| 14 | Lindenthal | Lindenthal | 50 | 6,5 |
| 15 | Bilderstöckchen | Nippes | 48 | 12,8 |

In 13 von 86 Stadtteilen steht gerade kein einziges Rad.

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 650 | 27,5 % | 39,6 |
| Ehrenfeld | 340 | 14,4 % | 14,1 |
| Nippes | 297 | 12,6 % | 9,4 |
| Mülheim | 292 | 12,4 % | 5,5 |
| Lindenthal | 281 | 11,9 % | 6,8 |
| Kalk | 205 | 8,7 % | 5,4 |
| Rodenkirchen | 176 | 7,5 % | 3,2 |
| Porz | 73 | 3,1 % | 0,9 |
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
Meiste Fahrten heute: **20–21 Uhr** (483 Fahrten). Ø Strecke heute: **1.446 m** Luftlinie, Ø Geschwindigkeit: **7,6 km/h**.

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
| 19–20 Uhr | 188 | – | 1.604 | – | 6,8 | – |
| 20–21 Uhr | 483 | – | 1.385 | – | 8,0 | – |
| 21–22 Uhr | 0 | – | – | – | – | – |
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
| 1 | Altstadt/Süd ↔ Neustadt/Süd | 30 | 1,1 |
| 2 | Ehrenfeld ↔ Neustadt/Nord | 22 | 1,7 |
| 3 | Ehrenfeld ↔ Neuehrenfeld | 20 | 1,1 |
| 4 | Neustadt/Süd ↔ Sülz | 20 | 1,5 |
| 5 | Neustadt/Nord ↔ Nippes | 18 | 1,3 |
| 6 | Bickendorf ↔ Ehrenfeld | 14 | 1,5 |
| 7 | Neustadt/Nord ↔ Neustadt/Süd | 13 | 1,6 |
| 8 | Lindenthal ↔ Sülz | 12 | 1,4 |
| 9 | Neuehrenfeld ↔ Neustadt/Nord | 11 | 1,3 |
| 10 | Altstadt/Nord ↔ Altstadt/Süd | 10 | 1,1 |
<!-- /generated:verbindungen -->

**Am längsten unbewegt** (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225108` | Deutz | 1 Std. |
| 2 | `29852` | Bickendorf | 1 Std. |
| 3 | `220000` | außerhalb Kölns | 1 Std. |
| 4 | `220001` | St Andreas (R) | 1 Std. |
| 5 | `220003` | Ehrenfeld | 1 Std. |
| 6 | `220004` | Klettenberg | 1 Std. |
| 7 | `220005` | Obenmarspforten | 1 Std. |
| 8 | `220006` | Zündorf Ranzeler Str. | 1 Std. |
| 9 | `220008` | Kalk | 1 Std. |
| 10 | `225106` | Urbach | 1 Std. |
<!-- /generated:standzeit -->

## Verlauf

<p align="center">
  <img src="docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Fr 11.12. | 671 | 970,5 | 11 | 2.385 | 9 |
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
