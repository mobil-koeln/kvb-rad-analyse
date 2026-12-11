# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-11.%20Dezember%202026%2C%2019%3A51%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 11. Dezember 2026, 19:51 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.339-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.339"> <img src="https://img.shields.io/badge/Fahrten%20heute-1-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 1"></p>
<!-- /generated:lastrun -->

Ein offenes Datenprodukt zu den **KVB-Rädern in Köln**. Alle zehn Minuten liest eine Pipeline den
Live-Feed von nextbike und schreibt mit, **wo jedes Rad steht** und **wann es sich bewegt hat**.
Einmal am Tag landen die neuen Daten im Repository, und diese Seite wird neu erzeugt.

* **Wer fährt am meisten:** die meistgefahrenen Räder heute, diese Woche, diesen Monat und dieses Jahr.
* **Wo die Räder stehen:** je Stadtteil und Stadtbezirk, als Karte von Weiß (keine) bis Kölner Rot (die meisten).
* **Wann gefahren wird:** Fahrten pro Stunde und die Ø Strecke einer Fahrt je Stunde.
* **Offene Historie:** alle Positionswechsel als CSV in [`data/`](data), frei weiterverwendbar.

## Auf einen Blick

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.339 |
| … davon an einer Station | 724 |
| … davon frei im Stadtgebiet abgestellt | 1.615 |
| … davon außerhalb der Kölner Stadtgrenze | 83 |
| Fahrten heute | 1 |
| Bewegte Räder heute | 1 |
| Gefahrene Strecke heute (Luftlinie) | 0,1 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 101 m |
| Fahrten seit Beginn (11. Dezember 2026) | 1 |
| Abrufe des Live-Feeds | 2 |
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
| 1 | `220820` | 1 | 0,1 | 0,1 |

</td>
<td valign="top">

<b>Diese Woche (KW 50)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220820` | 1 | 0,1 | 0,1 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220820` | 1 | 0,1 | 0,1 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220820` | 1 | 0,1 | 0,1 |

</td>
</tr>
</table>
<!-- /generated:top -->

## Wo stehen die Räder?

<p align="center">
  <img src="docs/images/karte-stadtteile.png" width="800"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Weiß (keine) bis Kölner Rot (die meisten)">
</p>

<p align="center">
  <img src="docs/images/karte-dichte.png" width="800"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Weiß (keine) bis Kölner Rot (die meisten)">
</p>

<!-- generated:stadtteile -->
**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 239 | 96,8 |
| 2 | Mülheim | Mülheim | 150 | 20,9 |
| 3 | Ehrenfeld | Ehrenfeld | 142 | 37,5 |
| 4 | Neustadt/Süd | Innenstadt | 121 | 42,3 |
| 5 | Altstadt/Süd | Innenstadt | 100 | 43,2 |
| 6 | Deutz | Innenstadt | 88 | 16,6 |
| 7 | Bickendorf | Ehrenfeld | 75 | 32,5 |
| 8 | Niehl | Nippes | 74 | 6,2 |
| 9 | Kalk | Kalk | 67 | 23,0 |
| 10 | Neustadt/Nord | Innenstadt | 66 | 19,1 |
| 11 | Sülz | Lindenthal | 64 | 12,4 |
| 12 | Nippes | Nippes | 63 | 21,0 |
| 13 | Riehl | Nippes | 55 | 22,7 |
| 14 | Ossendorf | Ehrenfeld | 49 | 7,2 |
| 15 | Bilderstöckchen | Nippes | 49 | 13,1 |

In 13 von 86 Stadtteilen steht gerade kein einziges Rad.

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 614 | 27,2 % | 37,4 |
| Ehrenfeld | 330 | 14,6 % | 13,7 |
| Nippes | 288 | 12,8 % | 9,1 |
| Mülheim | 277 | 12,3 % | 5,3 |
| Lindenthal | 257 | 11,4 % | 6,2 |
| Kalk | 194 | 8,6 % | 5,1 |
| Rodenkirchen | 173 | 7,7 % | 3,2 |
| Porz | 75 | 3,3 % | 1,0 |
| Chorweiler | 48 | 2,1 % | 0,7 |
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="docs/images/fahrten-pro-stunde.svg" width="800"
       alt="Balkendiagramm: begonnene Fahrten je Stunde heute, mit dem Durchschnitt der Vortage als Linie">
</p>

<p align="center">
  <img src="docs/images/distanz-pro-stunde.svg" width="800"
       alt="Balkendiagramm: durchschnittliche Strecke einer Fahrt in Metern je Stunde heute, mit dem Durchschnitt der Vortage als Linie">
</p>

<!-- generated:stunden -->
Meiste Fahrten heute: **19–20 Uhr** (1 Fahrten). Ø Strecke heute: **101 m** Luftlinie.

<details>
<summary>Tabelle: Fahrten und Ø Strecke je Stunde</summary>

| Stunde | Fahrten heute | Ø (noch keine Vortage) | Ø m heute | Ø m (noch keine Vortage) |
| :--- | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 0 | – | – | – |
| 01–02 Uhr | 0 | – | – | – |
| 02–03 Uhr | 0 | – | – | – |
| 03–04 Uhr | 0 | – | – | – |
| 04–05 Uhr | 0 | – | – | – |
| 05–06 Uhr | 0 | – | – | – |
| 06–07 Uhr | 0 | – | – | – |
| 07–08 Uhr | 0 | – | – | – |
| 08–09 Uhr | 0 | – | – | – |
| 09–10 Uhr | 0 | – | – | – |
| 10–11 Uhr | 0 | – | – | – |
| 11–12 Uhr | 0 | – | – | – |
| 12–13 Uhr | 0 | – | – | – |
| 13–14 Uhr | 0 | – | – | – |
| 14–15 Uhr | 0 | – | – | – |
| 15–16 Uhr | 0 | – | – | – |
| 16–17 Uhr | 0 | – | – | – |
| 17–18 Uhr | 0 | – | – | – |
| 18–19 Uhr | 0 | – | – | – |
| 19–20 Uhr | 1 | – | 101 | – |
| 20–21 Uhr | 0 | – | – | – |
| 21–22 Uhr | 0 | – | – | – |
| 22–23 Uhr | 0 | – | – | – |
| 23–24 Uhr | 0 | – | – | – |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="docs/images/karte-fahrten.png" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

**Häufigste Verbindungen zwischen zwei Stadtteilen** (letzte 30 Tage, beide Richtungen zusammen)

<!-- generated:verbindungen -->
_Noch keine Fahrten zwischen Stadtteilen erfasst._
<!-- /generated:verbindungen -->

**Am längsten unbewegt** (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `29852` | Bickendorf | 0 Std. |
| 2 | `223892` | Buchheim | 0 Std. |
| 3 | `223800` | Raderberg | 0 Std. |
| 4 | `223801` | Raderthal | 0 Std. |
| 5 | `223803` | Bilderstöckchen | 0 Std. |
| 6 | `223804` | Höhenberg | 0 Std. |
| 7 | `223805` | Zollstock | 0 Std. |
| 8 | `223806` | Altstadt/Süd | 0 Std. |
| 9 | `223808` | Mülheim | 0 Std. |
| 10 | `223810` | Mülheim | 0 Std. |
<!-- /generated:standzeit -->

## Verlauf

<p align="center">
  <img src="docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Fr 11.12. | 1 | 0,1 | 1 | 2.342 | 2 |
<!-- /generated:verlauf -->

## So entstehen die Zahlen

Der Feed zeigt nur **abgestellte** Räder. Ein Rad in Fahrt verschwindet aus dem Feed und taucht am Ziel
wieder auf. Die Pipeline vergleicht deshalb jeden Abruf mit der letzten bekannten Position jedes Rades:

* Steht ein Rad **mindestens 100 m** vom letzten Ort entfernt, zählt das als Bewegung. Kleinere Sprünge sind GPS-Rauschen.
* **Start** ist der letzte Abruf, in dem das Rad noch am alten Ort stand, **Ende** der erste Abruf am neuen Ort.
  Bei zehn Minuten Abstand sind Zeiten also auf etwa zehn Minuten genau.
* Die **Strecke** ist die Luftlinie zwischen Start und Ziel. Die echte Fahrstrecke ist länger.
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
make update    # beides
make watch     # alle 10 Minuten abrufen, bis Strg+C
make test      # Tests
make geo       # Stadtteil-Grenzen neu vom Geoportal Köln laden
```

## Automatisierung

[`.github/workflows/collect.yml`](.github/workflows/collect.yml) läuft alle zehn Minuten. Zwischen den Läufen
liegen die Daten im GitHub-Actions-Cache. Ab 23:40 Uhr Berliner Zeit erzeugt der erste Lauf des Tages den
Bericht und committet Daten, Grafiken und README. Über *Actions → Collect KVB-Rad data → Run workflow* lässt
sich das auch von Hand auslösen.

## Quellen und Lizenz

* **Positionen:** Live-Feed von nextbike für KVB-Rad Köln (`maps2.nextbike.net`, city=14), veröffentlicht über das
  [Open-Data-Angebot der KVB](https://kvb.koeln/service/open_data.html). Es gelten die dort genannten Nutzungsbedingungen.
* **Stadtteile:** [Geoportal der Stadt Köln](https://geoportal.stadt-koeln.de/), Dienst *Basiskarten/kgg*, Ebene *Stadtteil*.
* **Code:** MIT-Lizenz, siehe [LICENSE](LICENSE).

Dieses Projekt ist privat und steht in keiner Verbindung zur KVB, zu nextbike oder zur Stadt Köln.
