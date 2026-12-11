# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-11.%20Dezember%202026%2C%2021%3A20%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 11. Dezember 2026, 21:20 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.446-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.446"> <img src="https://img.shields.io/badge/Fahrten%20heute-978-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 978"></p>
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
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.446 |
| … davon an einer Station | 710 |
| … davon frei im Stadtgebiet abgestellt | 1.736 |
| … davon außerhalb der Kölner Stadtgrenze | 81 |
| Fahrten heute | 978 |
| Bewegte Räder heute | 714 |
| Gefahrene Strecke heute (Luftlinie) | 1.475,5 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.509 m |
| Typische Fahrzeit heute (Median, geschätzt) | 12 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,2 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,2 km/h |
| Fahrten seit Beginn (11. Dezember 2026) | 978 |
| Abrufe des Live-Feeds | 11 |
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
| 1 | `224589` | 3 | 8,8 | 4,0 |
| 2 | `222415` | 2 | 7,7 | 4,9 |
| 3 | `222764` | 2 | 7,2 | 4,1 |
| 4 | `223520` | 2 | 7,1 | 6,1 |
| 5 | `220693` | 1 | 6,9 | 6,9 |
| 6 | `220570` | 3 | 6,9 | 2,3 |
| 7 | `225020` | 1 | 6,7 | 6,7 |
| 8 | `224756` | 2 | 6,3 | 3,5 |
| 9 | `224996` | 1 | 6,2 | 6,2 |
| 10 | `223799` | 3 | 6,1 | 2,6 |

</td>
<td valign="top">

<b>Diese Woche (KW 50)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224589` | 3 | 8,8 | 4,0 |
| 2 | `222415` | 2 | 7,7 | 4,9 |
| 3 | `222764` | 2 | 7,2 | 4,1 |
| 4 | `223520` | 2 | 7,1 | 6,1 |
| 5 | `220693` | 1 | 6,9 | 6,9 |
| 6 | `220570` | 3 | 6,9 | 2,3 |
| 7 | `225020` | 1 | 6,7 | 6,7 |
| 8 | `224756` | 2 | 6,3 | 3,5 |
| 9 | `224996` | 1 | 6,2 | 6,2 |
| 10 | `223799` | 3 | 6,1 | 2,6 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224589` | 3 | 8,8 | 4,0 |
| 2 | `222415` | 2 | 7,7 | 4,9 |
| 3 | `222764` | 2 | 7,2 | 4,1 |
| 4 | `223520` | 2 | 7,1 | 6,1 |
| 5 | `220693` | 1 | 6,9 | 6,9 |
| 6 | `220570` | 3 | 6,9 | 2,3 |
| 7 | `225020` | 1 | 6,7 | 6,7 |
| 8 | `224756` | 2 | 6,3 | 3,5 |
| 9 | `224996` | 1 | 6,2 | 6,2 |
| 10 | `223799` | 3 | 6,1 | 2,6 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224589` | 3 | 8,8 | 4,0 |
| 2 | `222415` | 2 | 7,7 | 4,9 |
| 3 | `222764` | 2 | 7,2 | 4,1 |
| 4 | `223520` | 2 | 7,1 | 6,1 |
| 5 | `220693` | 1 | 6,9 | 6,9 |
| 6 | `220570` | 3 | 6,9 | 2,3 |
| 7 | `225020` | 1 | 6,7 | 6,7 |
| 8 | `224756` | 2 | 6,3 | 3,5 |
| 9 | `224996` | 1 | 6,2 | 6,2 |
| 10 | `223799` | 3 | 6,1 | 2,6 |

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
| 1 | Altstadt/Nord | Innenstadt | 214 | 86,7 |
| 2 | Mülheim | Mülheim | 161 | 22,5 |
| 3 | Neustadt/Süd | Innenstadt | 154 | 53,8 |
| 4 | Ehrenfeld | Ehrenfeld | 153 | 40,4 |
| 5 | Altstadt/Süd | Innenstadt | 109 | 47,1 |
| 6 | Neustadt/Nord | Innenstadt | 104 | 30,1 |
| 7 | Sülz | Lindenthal | 87 | 16,9 |
| 8 | Deutz | Innenstadt | 83 | 15,7 |
| 9 | Niehl | Nippes | 80 | 6,7 |
| 10 | Bickendorf | Ehrenfeld | 79 | 34,2 |
| 11 | Nippes | Nippes | 70 | 23,3 |
| 12 | Kalk | Kalk | 70 | 24,1 |
| 13 | Zollstock | Rodenkirchen | 54 | 10,7 |
| 14 | Bilderstöckchen | Nippes | 48 | 12,8 |
| 15 | Klettenberg | Lindenthal | 47 | 26,3 |

In 13 von 86 Stadtteilen steht gerade kein einziges Rad.

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 664 | 28,1 % | 40,5 |
| Ehrenfeld | 340 | 14,4 % | 14,1 |
| Mülheim | 298 | 12,6 % | 5,7 |
| Nippes | 288 | 12,2 % | 9,1 |
| Lindenthal | 277 | 11,7 % | 6,7 |
| Kalk | 195 | 8,2 % | 5,2 |
| Rodenkirchen | 183 | 7,7 % | 3,4 |
| Porz | 72 | 3,0 % | 0,9 |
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
Meiste Fahrten heute: **20–21 Uhr** (763 Fahrten). Ø Strecke heute: **1.509 m** Luftlinie, Ø Geschwindigkeit: **7,2 km/h**.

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
| 20–21 Uhr | 763 | – | 1.506 | – | 7,4 | – |
| 21–22 Uhr | 25 | – | 714 | – | 12,8 | – |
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
| 1 | Altstadt/Süd ↔ Neustadt/Süd | 41 | 1,1 |
| 2 | Neustadt/Süd ↔ Sülz | 35 | 1,5 |
| 3 | Ehrenfeld ↔ Neustadt/Nord | 32 | 1,8 |
| 4 | Ehrenfeld ↔ Neuehrenfeld | 24 | 1,0 |
| 5 | Neustadt/Nord ↔ Nippes | 22 | 1,3 |
| 6 | Lindenthal ↔ Neustadt/Süd | 20 | 1,6 |
| 7 | Altstadt/Nord ↔ Neustadt/Süd | 19 | 1,7 |
| 8 | Lindenthal ↔ Sülz | 19 | 1,4 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 19 | 1,6 |
| 10 | Bickendorf ↔ Ehrenfeld | 17 | 1,5 |
<!-- /generated:verbindungen -->

**Am längsten unbewegt** (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225108` | Deutz | 2 Std. |
| 2 | `29852` | Bickendorf | 2 Std. |
| 3 | `220000` | außerhalb Kölns | 2 Std. |
| 4 | `220001` | St Andreas (R) | 2 Std. |
| 5 | `220003` | Ehrenfeld | 2 Std. |
| 6 | `220004` | Klettenberg | 2 Std. |
| 7 | `220005` | Obenmarspforten | 2 Std. |
| 8 | `220006` | Zündorf Ranzeler Str. | 2 Std. |
| 9 | `225106` | Urbach | 2 Std. |
| 10 | `220008` | Kalk | 2 Std. |
<!-- /generated:standzeit -->

## Verlauf

<p align="center">
  <img src="docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Fr 11.12. | 978 | 1.475,5 | 11 | 2.395 | 11 |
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
