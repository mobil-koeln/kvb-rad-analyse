# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-15.%20Dezember%202026%2C%2001%3A27%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 15. Dezember 2026, 01:27 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.445-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.445"> <img src="https://img.shields.io/badge/Fahrten%20heute-159-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 159"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/98ad969b0e1d7f28f98a83dc5aff302779347a48/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.445 |
| … davon an einer Station | 619 |
| … davon frei im Stadtgebiet abgestellt | 1.826 |
| … davon außerhalb der Kölner Stadtgrenze | 77 |
| Fahrten heute | 159 |
| Bewegte Räder heute | 133 |
| Gefahrene Strecke heute (Luftlinie) | 224,4 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.411 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 9,4 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,4 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 34.589 |
| Abrufe des Live-Feeds | 795 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/98ad969b0e1d7f28f98a83dc5aff302779347a48/docs/images/top-raeder.svg" width="800"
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
| 1 | `223787` | 8 | 6,0 | 1,2 |
| 2 | `224384` | 1 | 5,0 | 5,0 |
| 3 | `223957` | 1 | 5,0 | 5,0 |
| 4 | `224974` | 2 | 4,8 | 2,6 |
| 5 | `222042` | 3 | 4,7 | 1,9 |
| 6 | `223205` | 1 | 4,2 | 4,2 |
| 7 | `224942` | 1 | 4,0 | 4,0 |
| 8 | `222578` | 1 | 3,8 | 3,8 |
| 9 | `224399` | 1 | 3,8 | 3,8 |
| 10 | `224633` | 1 | 3,7 | 3,7 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224872` | 15 | 39,8 | 7,2 |
| 2 | `222128` | 17 | 38,7 | 6,4 |
| 3 | `224591` | 16 | 37,0 | 5,4 |
| 4 | `222852` | 24 | 36,6 | 3,8 |
| 5 | `224550` | 17 | 35,9 | 5,5 |
| 6 | `222359` | 21 | 35,8 | 4,4 |
| 7 | `220972` | 18 | 35,3 | 5,7 |
| 8 | `223251` | 19 | 35,2 | 3,7 |
| 9 | `223080` | 21 | 34,8 | 5,2 |
| 10 | `222049` | 19 | 32,2 | 4,3 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221515` | 40 | 74,6 | 4,4 |
| 2 | `224302` | 36 | 72,6 | 5,0 |
| 3 | `222720` | 40 | 72,3 | 4,5 |
| 4 | `220198` | 30 | 69,9 | 7,5 |
| 5 | `220124` | 39 | 69,6 | 5,0 |
| 6 | `220155` | 48 | 69,5 | 5,1 |
| 7 | `223092` | 32 | 69,5 | 5,7 |
| 8 | `224249` | 41 | 69,1 | 5,0 |
| 9 | `222641` | 35 | 68,9 | 6,5 |
| 10 | `224583` | 38 | 68,9 | 6,0 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221515` | 40 | 74,6 | 4,4 |
| 2 | `224302` | 36 | 72,6 | 5,0 |
| 3 | `222720` | 40 | 72,3 | 4,5 |
| 4 | `220198` | 30 | 69,9 | 7,5 |
| 5 | `220124` | 39 | 69,6 | 5,0 |
| 6 | `220155` | 48 | 69,5 | 5,1 |
| 7 | `223092` | 32 | 69,5 | 5,7 |
| 8 | `224249` | 41 | 69,1 | 5,0 |
| 9 | `222641` | 35 | 68,9 | 6,5 |
| 10 | `224583` | 38 | 68,9 | 6,0 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/98ad969b0e1d7f28f98a83dc5aff302779347a48/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/98ad969b0e1d7f28f98a83dc5aff302779347a48/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/98ad969b0e1d7f28f98a83dc5aff302779347a48/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Mülheim | Mülheim | 151 | 21,1 |
| 2 | Sülz | Lindenthal | 131 | 25,4 |
| 3 | Nippes | Nippes | 119 | 39,7 |
| 4 | Zollstock | Rodenkirchen | 104 | 20,6 |
| 5 | Ehrenfeld | Ehrenfeld | 93 | 24,6 |
| 6 | Niehl | Nippes | 90 | 7,5 |
| 7 | Lindenthal | Lindenthal | 89 | 11,7 |
| 8 | Neuehrenfeld | Ehrenfeld | 80 | 31,6 |
| 9 | Humboldt/Gremberg | Kalk | 75 | 26,3 |
| 10 | Deutz | Innenstadt | 71 | 13,4 |
| 11 | Kalk | Kalk | 69 | 23,7 |
| 12 | Ossendorf | Ehrenfeld | 69 | 10,1 |
| 13 | Neustadt/Süd | Innenstadt | 64 | 22,4 |
| 14 | Altstadt/Süd | Innenstadt | 64 | 27,6 |
| 15 | Müngersdorf | Lindenthal | 60 | 11,8 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Lindenthal | 456 | 19,3 % | 11,0 |
| Nippes | 350 | 14,8 % | 11,1 |
| Ehrenfeld | 320 | 13,5 % | 13,3 |
| Mülheim | 291 | 12,3 % | 5,5 |
| Innenstadt | 281 | 11,9 % | 17,1 |
| Rodenkirchen | 269 | 11,4 % | 4,9 |
| Kalk | 250 | 10,6 % | 6,6 |
| Porz | 106 | 4,5 % | 1,3 |
| Chorweiler | 45 | 1,9 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/98ad969b0e1d7f28f98a83dc5aff302779347a48/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **00–01 Uhr** (136 Fahrten). Ø Strecke heute: **1.411 m** Luftlinie, Ø Geschwindigkeit: **9,4 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 3 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 136 | 302,0 | 1.467 | 1.935 | 9,3 | 7,0 |
| 01–02 Uhr | 23 | 227,5 | 1.083 | 1.986 | 10,0 | 7,9 |
| 02–03 Uhr | 0 | 132,5 | – | 1.824 | – | 6,2 |
| 03–04 Uhr | 0 | 111,0 | – | 1.845 | – | 8,4 |
| 04–05 Uhr | 0 | 78,0 | – | 1.842 | – | 6,7 |
| 05–06 Uhr | 0 | 94,5 | – | 1.614 | – | 4,4 |
| 06–07 Uhr | 0 | 156,5 | – | 1.438 | – | 5,9 |
| 07–08 Uhr | 0 | 328,3 | – | 1.617 | – | 8,5 |
| 08–09 Uhr | 0 | 460,7 | – | 1.632 | – | 7,7 |
| 09–10 Uhr | 0 | 527,0 | – | 1.619 | – | 8,0 |
| 10–11 Uhr | 0 | 464,3 | – | 1.502 | – | 7,6 |
| 11–12 Uhr | 0 | 569,3 | – | 1.549 | – | 7,4 |
| 12–13 Uhr | 0 | 709,0 | – | 1.574 | – | 7,3 |
| 13–14 Uhr | 0 | 832,3 | – | 1.578 | – | 6,9 |
| 14–15 Uhr | 0 | 722,7 | – | 1.707 | – | 7,4 |
| 15–16 Uhr | 0 | 777,0 | – | 1.600 | – | 7,1 |
| 16–17 Uhr | 0 | 840,3 | – | 1.566 | – | 7,6 |
| 17–18 Uhr | 0 | 951,3 | – | 1.808 | – | 7,1 |
| 18–19 Uhr | 0 | 854,3 | – | 1.601 | – | 7,7 |
| 19–20 Uhr | 0 | 791,7 | – | 1.567 | – | 7,0 |
| 20–21 Uhr | 0 | 629,3 | – | 1.547 | – | 8,1 |
| 21–22 Uhr | 0 | 529,0 | – | 1.541 | – | 7,2 |
| 22–23 Uhr | 0 | 431,0 | – | 1.652 | – | 8,0 |
| 23–24 Uhr | 0 | 324,3 | – | 1.675 | – | 8,1 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/98ad969b0e1d7f28f98a83dc5aff302779347a48/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 943 | 1,6 |
| 2 | Lindenthal ↔ Sülz | 892 | 1,2 |
| 3 | Altstadt/Süd ↔ Neustadt/Süd | 827 | 1,1 |
| 4 | Neustadt/Süd ↔ Sülz | 805 | 1,6 |
| 5 | Altstadt/Nord ↔ Neustadt/Nord | 799 | 1,1 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 641 | 1,1 |
| 7 | Altstadt/Nord ↔ Altstadt/Süd | 586 | 1,2 |
| 8 | Ehrenfeld ↔ Lindenthal | 584 | 2,1 |
| 9 | Neustadt/Nord ↔ Neustadt/Süd | 573 | 1,7 |
| 10 | Ehrenfeld ↔ Neustadt/Nord | 545 | 1,8 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `220090` | Anna-Lindh-Str. | 2,7 Tage |
| 2 | `225035` | (H) Humboldtstr | 2,7 Tage |
| 3 | `225106` | Urbach | 2,7 Tage |
| 4 | `29852` | Bickendorf | 2,7 Tage |
| 5 | `220000` | außerhalb Kölns | 2,7 Tage |
| 6 | `224237` | Rondorf | 2,7 Tage |
| 7 | `220855` | Aldi Flittard | 2,7 Tage |
| 8 | `220838` | Franz Kremer Stadion (R) | 2,7 Tage |
| 9 | `224090` | Teufelsbergstraße/Kallbergstraße | 2,7 Tage |
| 10 | `224095` | Adolf-Menzel-Str./Lukas-Cranach-Str. | 2,7 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/98ad969b0e1d7f28f98a83dc5aff302779347a48/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Di 15.12. | 159 | 224,4 | 2 | 2.439 | 18 |
| Mo 14.12. | 13.850 | 21.332,8 | 73 | 2.394 | 290 |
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
