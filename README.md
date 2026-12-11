# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-11.%20Dezember%202026%2C%2020%3A15%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 11. Dezember 2026, 20:15 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.401-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.401"> <img src="https://img.shields.io/badge/Fahrten%20heute-229-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 229"></p>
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
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.401 |
| … davon an einer Station | 722 |
| … davon frei im Stadtgebiet abgestellt | 1.679 |
| … davon außerhalb der Kölner Stadtgrenze | 83 |
| Fahrten heute | 229 |
| Bewegte Räder heute | 217 |
| Gefahrene Strecke heute (Luftlinie) | 287,3 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.254 m |
| Typische Fahrzeit heute (Median, geschätzt) | 5 min |
| Ø Geschwindigkeit heute (Luftlinie) | 9,1 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 9,1 km/h |
| Fahrten seit Beginn (11. Dezember 2026) | 229 |
| Abrufe des Live-Feeds | 6 |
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
| 1 | `224153` | 1 | 5,2 | 5,2 |
| 2 | `221440` | 1 | 4,6 | 4,6 |
| 3 | `220223` | 1 | 4,1 | 4,1 |
| 4 | `220021` | 1 | 3,5 | 3,5 |
| 5 | `223002` | 1 | 3,4 | 3,4 |
| 6 | `224982` | 1 | 3,3 | 3,3 |
| 7 | `222764` | 1 | 3,2 | 3,2 |
| 8 | `220556` | 1 | 3,1 | 3,1 |
| 9 | `220881` | 1 | 3,0 | 3,0 |
| 10 | `224495` | 1 | 2,9 | 2,9 |

</td>
<td valign="top">

<b>Diese Woche (KW 50)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224153` | 1 | 5,2 | 5,2 |
| 2 | `221440` | 1 | 4,6 | 4,6 |
| 3 | `220223` | 1 | 4,1 | 4,1 |
| 4 | `220021` | 1 | 3,5 | 3,5 |
| 5 | `223002` | 1 | 3,4 | 3,4 |
| 6 | `224982` | 1 | 3,3 | 3,3 |
| 7 | `222764` | 1 | 3,2 | 3,2 |
| 8 | `220556` | 1 | 3,1 | 3,1 |
| 9 | `220881` | 1 | 3,0 | 3,0 |
| 10 | `224495` | 1 | 2,9 | 2,9 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224153` | 1 | 5,2 | 5,2 |
| 2 | `221440` | 1 | 4,6 | 4,6 |
| 3 | `220223` | 1 | 4,1 | 4,1 |
| 4 | `220021` | 1 | 3,5 | 3,5 |
| 5 | `223002` | 1 | 3,4 | 3,4 |
| 6 | `224982` | 1 | 3,3 | 3,3 |
| 7 | `222764` | 1 | 3,2 | 3,2 |
| 8 | `220556` | 1 | 3,1 | 3,1 |
| 9 | `220881` | 1 | 3,0 | 3,0 |
| 10 | `224495` | 1 | 2,9 | 2,9 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224153` | 1 | 5,2 | 5,2 |
| 2 | `221440` | 1 | 4,6 | 4,6 |
| 3 | `220223` | 1 | 4,1 | 4,1 |
| 4 | `220021` | 1 | 3,5 | 3,5 |
| 5 | `223002` | 1 | 3,4 | 3,4 |
| 6 | `224982` | 1 | 3,3 | 3,3 |
| 7 | `222764` | 1 | 3,2 | 3,2 |
| 8 | `220556` | 1 | 3,1 | 3,1 |
| 9 | `220881` | 1 | 3,0 | 3,0 |
| 10 | `224495` | 1 | 2,9 | 2,9 |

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
| 1 | Altstadt/Nord | Innenstadt | 228 | 92,4 |
| 2 | Mülheim | Mülheim | 160 | 22,3 |
| 3 | Ehrenfeld | Ehrenfeld | 138 | 36,5 |
| 4 | Neustadt/Süd | Innenstadt | 123 | 43,0 |
| 5 | Altstadt/Süd | Innenstadt | 96 | 41,5 |
| 6 | Deutz | Innenstadt | 92 | 17,4 |
| 7 | Bickendorf | Ehrenfeld | 84 | 36,4 |
| 8 | Neustadt/Nord | Innenstadt | 83 | 24,0 |
| 9 | Niehl | Nippes | 76 | 6,4 |
| 10 | Nippes | Nippes | 74 | 24,7 |
| 11 | Kalk | Kalk | 69 | 23,7 |
| 12 | Sülz | Lindenthal | 68 | 13,2 |
| 13 | Neuehrenfeld | Ehrenfeld | 54 | 21,3 |
| 14 | Ossendorf | Ehrenfeld | 50 | 7,3 |
| 15 | Klettenberg | Lindenthal | 49 | 27,5 |

In 13 von 86 Stadtteilen steht gerade kein einziges Rad.

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 622 | 26,8 % | 37,9 |
| Ehrenfeld | 350 | 15,1 % | 14,5 |
| Nippes | 291 | 12,6 % | 9,2 |
| Mülheim | 291 | 12,6 % | 5,5 |
| Lindenthal | 266 | 11,5 % | 6,4 |
| Kalk | 202 | 8,7 % | 5,4 |
| Rodenkirchen | 171 | 7,4 % | 3,1 |
| Porz | 76 | 3,3 % | 1,0 |
| Chorweiler | 49 | 2,1 % | 0,7 |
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
Meiste Fahrten heute: **19–20 Uhr** (150 Fahrten). Ø Strecke heute: **1.254 m** Luftlinie, Ø Geschwindigkeit: **9,1 km/h**.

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
| 19–20 Uhr | 150 | – | 1.409 | – | 8,4 | – |
| 20–21 Uhr | 79 | – | 961 | – | 12,0 | – |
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
| 1 | Altstadt/Süd ↔ Neustadt/Süd | 11 | 1,2 |
| 2 | Neustadt/Süd ↔ Sülz | 7 | 1,4 |
| 3 | Neustadt/Nord ↔ Nippes | 7 | 1,3 |
| 4 | Ehrenfeld ↔ Neustadt/Nord | 7 | 1,5 |
| 5 | Ehrenfeld ↔ Neuehrenfeld | 6 | 1,0 |
| 6 | Altstadt/Nord ↔ Neustadt/Nord | 4 | 1,1 |
| 7 | Ehrenfeld ↔ Neustadt/Süd | 4 | 2,0 |
| 8 | Neuehrenfeld ↔ Neustadt/Nord | 4 | 1,2 |
| 9 | Altstadt/Nord ↔ Altstadt/Süd | 4 | 0,8 |
| 10 | Lindenthal ↔ Neustadt/Süd | 3 | 1,4 |
<!-- /generated:verbindungen -->

**Am längsten unbewegt** (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225108` | Deutz | 29 min |
| 2 | `225053` | Altstadt/Süd | 29 min |
| 3 | `225057` | Nippes | 29 min |
| 4 | `225058` | Mülheim | 29 min |
| 5 | `225061` | Poll | 29 min |
| 6 | `225064` | Höhenberg | 29 min |
| 7 | `225041` | Feuerbachstraße/Böcklinstr | 29 min |
| 8 | `225042` | Klettenberg | 29 min |
| 9 | `225044` | Charles-de-Gaulle Platz | 29 min |
| 10 | `225045` | Bickendorf | 29 min |
<!-- /generated:standzeit -->

## Verlauf

<p align="center">
  <img src="docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Fr 11.12. | 229 | 287,3 | 5 | 2.365 | 6 |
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
