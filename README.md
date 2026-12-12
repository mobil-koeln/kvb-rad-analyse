# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-12.%20Dezember%202026%2C%2007%3A32%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 12. Dezember 2026, 07:32 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.540-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.540"> <img src="https://img.shields.io/badge/Fahrten%20heute-803-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 803"></p>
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
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.540 |
| … davon an einer Station | 660 |
| … davon frei im Stadtgebiet abgestellt | 1.880 |
| … davon außerhalb der Kölner Stadtgrenze | 83 |
| Fahrten heute | 803 |
| Bewegte Räder heute | 801 |
| Gefahrene Strecke heute (Luftlinie) | 1.846,1 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 2.299 m |
| Typische Fahrzeit heute (Median, geschätzt) | 143 min |
| Ø Geschwindigkeit heute (Luftlinie) | 1,0 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 1,8 km/h |
| Fahrten seit Beginn (11. Dezember 2026) | 3.079 |
| Abrufe des Live-Feeds | 17 |
<!-- /generated:kennzahlen -->

## Welche Räder fahren am meisten?

Gezählt werden die Kilometer Luftlinie aller erkannten Fahrten eines Rades. Die Kalenderwoche beginnt am Montag.

<!-- generated:top -->
<table>
<tr>
<td valign="top">

<b>Heute (Sa, 12. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220693` | 1 | 8,7 | 8,7 |
| 2 | `222024` | 1 | 7,8 | 7,8 |
| 3 | `224542` | 1 | 7,7 | 7,7 |
| 4 | `221597` | 1 | 7,1 | 7,1 |
| 5 | `224084` | 1 | 6,9 | 6,9 |
| 6 | `224963` | 1 | 6,8 | 6,8 |
| 7 | `224193` | 1 | 6,7 | 6,7 |
| 8 | `221985` | 1 | 6,7 | 6,7 |
| 9 | `224582` | 1 | 6,7 | 6,7 |
| 10 | `222908` | 1 | 6,5 | 6,5 |

</td>
<td valign="top">

<b>Diese Woche (KW 50)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220693` | 2 | 15,6 | 8,7 |
| 2 | `220849` | 5 | 13,6 | 4,1 |
| 3 | `223612` | 5 | 13,5 | 5,0 |
| 4 | `224084` | 4 | 13,2 | 6,9 |
| 5 | `221958` | 3 | 12,8 | 8,4 |
| 6 | `223976` | 3 | 12,8 | 6,2 |
| 7 | `221418` | 3 | 12,6 | 7,9 |
| 8 | `224160` | 6 | 12,4 | 5,2 |
| 9 | `224483` | 7 | 12,0 | 3,5 |
| 10 | `222870` | 4 | 11,9 | 5,0 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220693` | 2 | 15,6 | 8,7 |
| 2 | `220849` | 5 | 13,6 | 4,1 |
| 3 | `223612` | 5 | 13,5 | 5,0 |
| 4 | `224084` | 4 | 13,2 | 6,9 |
| 5 | `221958` | 3 | 12,8 | 8,4 |
| 6 | `223976` | 3 | 12,8 | 6,2 |
| 7 | `221418` | 3 | 12,6 | 7,9 |
| 8 | `224160` | 6 | 12,4 | 5,2 |
| 9 | `224483` | 7 | 12,0 | 3,5 |
| 10 | `222870` | 4 | 11,9 | 5,0 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220693` | 2 | 15,6 | 8,7 |
| 2 | `220849` | 5 | 13,6 | 4,1 |
| 3 | `223612` | 5 | 13,5 | 5,0 |
| 4 | `224084` | 4 | 13,2 | 6,9 |
| 5 | `221958` | 3 | 12,8 | 8,4 |
| 6 | `223976` | 3 | 12,8 | 6,2 |
| 7 | `221418` | 3 | 12,6 | 7,9 |
| 8 | `224160` | 6 | 12,4 | 5,2 |
| 9 | `224483` | 7 | 12,0 | 3,5 |
| 10 | `222870` | 4 | 11,9 | 5,0 |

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
| 1 | Mülheim | Mülheim | 161 | 22,5 |
| 2 | Sülz | Lindenthal | 126 | 24,4 |
| 3 | Nippes | Nippes | 123 | 41,0 |
| 4 | Zollstock | Rodenkirchen | 119 | 23,6 |
| 5 | Altstadt/Nord | Innenstadt | 117 | 47,4 |
| 6 | Lindenthal | Lindenthal | 95 | 12,4 |
| 7 | Ehrenfeld | Ehrenfeld | 94 | 24,8 |
| 8 | Niehl | Nippes | 94 | 7,9 |
| 9 | Kalk | Kalk | 80 | 27,5 |
| 10 | Altstadt/Süd | Innenstadt | 79 | 34,1 |
| 11 | Neuehrenfeld | Ehrenfeld | 78 | 30,8 |
| 12 | Deutz | Innenstadt | 77 | 14,5 |
| 13 | Humboldt/Gremberg | Kalk | 60 | 21,1 |
| 14 | Bilderstöckchen | Nippes | 60 | 16,0 |
| 15 | Neustadt/Süd | Innenstadt | 59 | 20,6 |

In 12 von 86 Stadtteilen steht gerade kein einziges Rad.

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Lindenthal | 408 | 16,6 % | 9,8 |
| Innenstadt | 382 | 15,5 % | 23,3 |
| Nippes | 377 | 15,3 % | 11,9 |
| Rodenkirchen | 315 | 12,8 % | 5,8 |
| Ehrenfeld | 312 | 12,7 % | 13,0 |
| Mülheim | 303 | 12,3 % | 5,7 |
| Kalk | 230 | 9,4 % | 6,1 |
| Porz | 80 | 3,3 % | 1,0 |
| Chorweiler | 50 | 2,0 % | 0,7 |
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
Meiste Fahrten heute: **00–01 Uhr** (801 Fahrten). Ø Strecke heute: **2.299 m** Luftlinie, Ø Geschwindigkeit: **1,0 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 1 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 801 | – | 2.302 | – | 1,0 | – |
| 01–02 Uhr | 0 | – | – | – | – | – |
| 02–03 Uhr | 0 | – | – | – | – | – |
| 03–04 Uhr | 0 | – | – | – | – | – |
| 04–05 Uhr | 0 | – | – | – | – | – |
| 05–06 Uhr | 0 | – | – | – | – | – |
| 06–07 Uhr | 0 | – | – | – | – | – |
| 07–08 Uhr | 2 | – | 1.010 | – | 26,0 | – |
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
| 19–20 Uhr | 0 | 190,0 | – | 1.626 | – | 6,6 |
| 20–21 Uhr | 0 | 804,0 | – | 1.606 | – | 6,3 |
| 21–22 Uhr | 0 | 569,0 | – | 1.812 | – | 3,4 |
| 22–23 Uhr | 0 | 713,0 | – | 1.978 | – | 1,7 |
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
| 1 | Neustadt/Süd ↔ Sülz | 87 | 1,7 |
| 2 | Altstadt/Süd ↔ Neustadt/Süd | 81 | 1,1 |
| 3 | Ehrenfeld ↔ Neustadt/Nord | 78 | 2,1 |
| 4 | Ehrenfeld ↔ Neuehrenfeld | 65 | 1,1 |
| 5 | Lindenthal ↔ Sülz | 57 | 1,4 |
| 6 | Neustadt/Nord ↔ Nippes | 55 | 1,5 |
| 7 | Ehrenfeld ↔ Neustadt/Süd | 52 | 2,7 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 52 | 1,4 |
| 9 | Lindenthal ↔ Neustadt/Süd | 48 | 1,8 |
| 10 | Neustadt/Süd ↔ Zollstock | 44 | 1,7 |
<!-- /generated:verbindungen -->

**Am längsten unbewegt** (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225106` | Urbach | 12 Std. |
| 2 | `29852` | Bickendorf | 12 Std. |
| 3 | `220000` | außerhalb Kölns | 12 Std. |
| 4 | `225100` | Longerich (R) | 12 Std. |
| 5 | `220003` | Ehrenfeld | 12 Std. |
| 6 | `225046` | St Andreas (R) | 12 Std. |
| 7 | `225047` | Humboldt/Gremberg | 12 Std. |
| 8 | `225050` | Zollstock | 12 Std. |
| 9 | `225039` | Lindenthal | 12 Std. |
| 10 | `225041` | Feuerbachstraße/Böcklinstr | 12 Std. |
<!-- /generated:standzeit -->

## Verlauf

<p align="center">
  <img src="docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Sa 12.12. | 803 | 1.846,1 | 10 | 2.518 | 4 |
| Fr 11.12. | 2.276 | 4.041,2 | 19 | 2.403 | 13 |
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
