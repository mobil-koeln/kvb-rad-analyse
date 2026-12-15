# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-15.%20Dezember%202026%2C%2010%3A13%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 15. Dezember 2026, 10:13 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.386-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.386"> <img src="https://img.shields.io/badge/Fahrten%20heute-3.550-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 3.550"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/071465275f0a37f2e14910f452238318202bb14d/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.386 |
| … davon an einer Station | 747 |
| … davon frei im Stadtgebiet abgestellt | 1.639 |
| … davon außerhalb der Kölner Stadtgrenze | 79 |
| Fahrten heute | 3.550 |
| Bewegte Räder heute | 1.427 |
| Gefahrene Strecke heute (Luftlinie) | 5.887,1 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.658 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 9,4 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,3 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 37.996 |
| Abrufe des Live-Feeds | 900 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/071465275f0a37f2e14910f452238318202bb14d/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Di, 15. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `223124` | 6 | 18,6 | 4,6 |
| 2 | `223499` | 5 | 16,9 | 6,9 |
| 3 | `222406` | 7 | 16,8 | 4,7 |
| 4 | `221818` | 7 | 16,8 | 5,0 |
| 5 | `223945` | 4 | 16,8 | 6,6 |
| 6 | `224175` | 4 | 16,4 | 6,8 |
| 7 | `224634` | 6 | 16,1 | 7,7 |
| 8 | `220556` | 7 | 15,5 | 3,8 |
| 9 | `221281` | 3 | 15,2 | 10,1 |
| 10 | `220479` | 5 | 14,4 | 5,8 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224271` | 26 | 43,3 | 3,2 |
| 2 | `223251` | 22 | 43,0 | 3,7 |
| 3 | `224591` | 20 | 42,5 | 5,4 |
| 4 | `224550` | 19 | 40,0 | 5,5 |
| 5 | `224872` | 15 | 39,8 | 7,2 |
| 6 | `220206` | 21 | 39,7 | 4,4 |
| 7 | `220972` | 20 | 39,6 | 5,7 |
| 8 | `222128` | 18 | 38,9 | 6,4 |
| 9 | `222049` | 24 | 38,8 | 4,3 |
| 10 | `221471` | 21 | 38,7 | 4,3 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 40 | 83,5 | 5,0 |
| 2 | `220124` | 44 | 80,9 | 5,0 |
| 3 | `221515` | 42 | 78,1 | 4,4 |
| 4 | `220155` | 51 | 75,3 | 5,1 |
| 5 | `220198` | 32 | 72,4 | 7,5 |
| 6 | `222720` | 40 | 72,3 | 4,5 |
| 7 | `221471` | 42 | 71,9 | 4,3 |
| 8 | `224605` | 42 | 71,9 | 6,2 |
| 9 | `224583` | 41 | 70,9 | 6,0 |
| 10 | `224591` | 40 | 70,9 | 5,4 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 40 | 83,5 | 5,0 |
| 2 | `220124` | 44 | 80,9 | 5,0 |
| 3 | `221515` | 42 | 78,1 | 4,4 |
| 4 | `220155` | 51 | 75,3 | 5,1 |
| 5 | `220198` | 32 | 72,4 | 7,5 |
| 6 | `222720` | 40 | 72,3 | 4,5 |
| 7 | `221471` | 42 | 71,9 | 4,3 |
| 8 | `224605` | 42 | 71,9 | 6,2 |
| 9 | `224583` | 41 | 70,9 | 6,0 |
| 10 | `224591` | 40 | 70,9 | 5,4 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/071465275f0a37f2e14910f452238318202bb14d/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/071465275f0a37f2e14910f452238318202bb14d/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/071465275f0a37f2e14910f452238318202bb14d/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 9 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Lindenthal | Lindenthal | 240 | 31,4 |
| 2 | Altstadt/Nord | Innenstadt | 151 | 61,2 |
| 3 | Mülheim | Mülheim | 135 | 18,8 |
| 4 | Müngersdorf | Lindenthal | 115 | 22,7 |
| 5 | Deutz | Innenstadt | 114 | 21,5 |
| 6 | Niehl | Nippes | 92 | 7,7 |
| 7 | Neustadt/Nord | Innenstadt | 85 | 24,6 |
| 8 | Poll | Porz | 72 | 13,9 |
| 9 | Sülz | Lindenthal | 67 | 13,0 |
| 10 | Ossendorf | Ehrenfeld | 66 | 9,7 |
| 11 | Altstadt/Süd | Innenstadt | 64 | 27,6 |
| 12 | Kalk | Kalk | 60 | 20,6 |
| 13 | Neustadt/Süd | Innenstadt | 58 | 20,3 |
| 14 | Bickendorf | Ehrenfeld | 54 | 23,4 |
| 15 | Ehrenfeld | Ehrenfeld | 54 | 14,3 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Lindenthal | 546 | 23,7 % | 13,1 |
| Innenstadt | 472 | 20,5 % | 28,8 |
| Mülheim | 279 | 12,1 % | 5,3 |
| Nippes | 261 | 11,3 % | 8,3 |
| Ehrenfeld | 231 | 10,0 % | 9,6 |
| Kalk | 180 | 7,8 % | 4,8 |
| Rodenkirchen | 175 | 7,6 % | 3,2 |
| Porz | 119 | 5,2 % | 1,5 |
| Chorweiler | 44 | 1,9 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/071465275f0a37f2e14910f452238318202bb14d/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **08–09 Uhr** (1.011 Fahrten). Ø Strecke heute: **1.658 m** Luftlinie, Ø Geschwindigkeit: **9,4 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 3 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 139 | 302,0 | 1.512 | 1.935 | 9,0 | 7,0 |
| 01–02 Uhr | 77 | 227,5 | 1.754 | 1.986 | 9,7 | 7,9 |
| 02–03 Uhr | 47 | 132,5 | 2.424 | 1.824 | 9,8 | 6,2 |
| 03–04 Uhr | 34 | 111,0 | 2.472 | 1.845 | 9,7 | 8,4 |
| 04–05 Uhr | 50 | 78,0 | 2.019 | 1.842 | 8,9 | 6,7 |
| 05–06 Uhr | 103 | 94,5 | 1.577 | 1.614 | 8,1 | 4,4 |
| 06–07 Uhr | 314 | 156,5 | 1.496 | 1.438 | 9,4 | 5,9 |
| 07–08 Uhr | 928 | 328,3 | 1.666 | 1.617 | 9,3 | 8,5 |
| 08–09 Uhr | 1.011 | 460,7 | 1.726 | 1.632 | 9,5 | 7,7 |
| 09–10 Uhr | 826 | 527,0 | 1.581 | 1.619 | 9,6 | 8,0 |
| 10–11 Uhr | 21 | 464,3 | 701 | 1.502 | 10,4 | 7,6 |
| 11–12 Uhr | 0 | 569,3 | – | 1.549 | – | 7,4 |
| 12–13 Uhr | 0 | 709,3 | – | 1.574 | – | 7,0 |
| 13–14 Uhr | 0 | 832,3 | – | 1.578 | – | 6,9 |
| 14–15 Uhr | 0 | 723,0 | – | 1.707 | – | 7,2 |
| 15–16 Uhr | 0 | 778,7 | – | 1.601 | – | 6,2 |
| 16–17 Uhr | 0 | 840,7 | – | 1.566 | – | 7,4 |
| 17–18 Uhr | 0 | 952,0 | – | 1.808 | – | 6,8 |
| 18–19 Uhr | 0 | 854,7 | – | 1.601 | – | 7,5 |
| 19–20 Uhr | 0 | 791,7 | – | 1.567 | – | 7,0 |
| 20–21 Uhr | 0 | 630,0 | – | 1.549 | – | 7,7 |
| 21–22 Uhr | 0 | 530,0 | – | 1.544 | – | 6,5 |
| 22–23 Uhr | 0 | 431,0 | – | 1.652 | – | 8,0 |
| 23–24 Uhr | 0 | 324,3 | – | 1.675 | – | 8,1 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/071465275f0a37f2e14910f452238318202bb14d/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 1048 | 1,6 |
| 2 | Lindenthal ↔ Sülz | 986 | 1,2 |
| 3 | Altstadt/Süd ↔ Neustadt/Süd | 899 | 1,1 |
| 4 | Altstadt/Nord ↔ Neustadt/Nord | 866 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 849 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 707 | 1,1 |
| 7 | Ehrenfeld ↔ Lindenthal | 652 | 2,1 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 640 | 1,2 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 603 | 1,7 |
| 10 | Ehrenfeld ↔ Neustadt/Nord | 588 | 1,8 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `220025` | Kalk | 3,1 Tage |
| 2 | `225106` | Urbach | 3,1 Tage |
| 3 | `29852` | Bickendorf | 3,1 Tage |
| 4 | `220000` | außerhalb Kölns | 3,1 Tage |
| 5 | `220024` | Klinik Merheim | 3,1 Tage |
| 6 | `225100` | Longerich (R) | 3,1 Tage |
| 7 | `225092` | Teufelsbergstraße/Kallbergstraße | 3,1 Tage |
| 8 | `225035` | (H) Humboldtstr | 3,1 Tage |
| 9 | `225039` | Lindenthal | 3,1 Tage |
| 10 | `220035` | Rösrather Str./Gröppersgasse | 3,1 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/071465275f0a37f2e14910f452238318202bb14d/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Di 15.12. | 3.550 | 5.887,1 | 22 | 2.403 | 123 |
| Mo 14.12. | 13.866 | 21.369,3 | 73 | 2.394 | 290 |
| So 13.12. | 9.536 | 16.138,2 | 49 | 2.427 | 288 |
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
