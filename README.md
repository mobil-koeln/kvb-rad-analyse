# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-13.%20Dezember%202026%2C%2001%3A08%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 13. Dezember 2026, 01:08 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.429-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.429"> <img src="https://img.shields.io/badge/Fahrten%20heute-444-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 444"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d800da51f627696cc8d7893a7d2ba543726a6e3c/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.429 |
| … davon an einer Station | 614 |
| … davon frei im Stadtgebiet abgestellt | 1.815 |
| … davon außerhalb der Kölner Stadtgrenze | 77 |
| Fahrten heute | 444 |
| Bewegte Räder heute | 385 |
| Gefahrene Strecke heute (Luftlinie) | 802,9 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.808 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 9,6 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,9 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 11.477 |
| Abrufe des Live-Feeds | 213 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d800da51f627696cc8d7893a7d2ba543726a6e3c/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (So, 13. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222348` | 1 | 7,8 | 7,8 |
| 2 | `221875` | 2 | 5,9 | 5,1 |
| 3 | `223646` | 2 | 5,8 | 2,9 |
| 4 | `220891` | 2 | 5,5 | 3,6 |
| 5 | `224283` | 2 | 5,4 | 3,2 |
| 6 | `225078` | 2 | 5,3 | 4,0 |
| 7 | `225024` | 2 | 5,3 | 4,0 |
| 8 | `221379` | 1 | 5,3 | 5,3 |
| 9 | `222046` | 2 | 5,3 | 2,9 |
| 10 | `222189` | 3 | 5,2 | 2,4 |

</td>
<td valign="top">

<b>Diese Woche (KW 50)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220110` | 13 | 38,2 | 6,0 |
| 2 | `221926` | 21 | 35,2 | 3,6 |
| 3 | `222641` | 12 | 34,8 | 6,5 |
| 4 | `220044` | 17 | 34,1 | 5,1 |
| 5 | `222538` | 11 | 30,5 | 6,7 |
| 6 | `222288` | 14 | 30,3 | 6,4 |
| 7 | `223604` | 12 | 29,7 | 5,5 |
| 8 | `220315` | 14 | 29,4 | 4,7 |
| 9 | `224157` | 13 | 29,2 | 6,8 |
| 10 | `221425` | 14 | 29,2 | 3,5 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220110` | 13 | 38,2 | 6,0 |
| 2 | `221926` | 21 | 35,2 | 3,6 |
| 3 | `222641` | 12 | 34,8 | 6,5 |
| 4 | `220044` | 17 | 34,1 | 5,1 |
| 5 | `222538` | 11 | 30,5 | 6,7 |
| 6 | `222288` | 14 | 30,3 | 6,4 |
| 7 | `223604` | 12 | 29,7 | 5,5 |
| 8 | `220315` | 14 | 29,4 | 4,7 |
| 9 | `224157` | 13 | 29,2 | 6,8 |
| 10 | `221425` | 14 | 29,2 | 3,5 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220110` | 13 | 38,2 | 6,0 |
| 2 | `221926` | 21 | 35,2 | 3,6 |
| 3 | `222641` | 12 | 34,8 | 6,5 |
| 4 | `220044` | 17 | 34,1 | 5,1 |
| 5 | `222538` | 11 | 30,5 | 6,7 |
| 6 | `222288` | 14 | 30,3 | 6,4 |
| 7 | `223604` | 12 | 29,7 | 5,5 |
| 8 | `220315` | 14 | 29,4 | 4,7 |
| 9 | `224157` | 13 | 29,2 | 6,8 |
| 10 | `221425` | 14 | 29,2 | 3,5 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d800da51f627696cc8d7893a7d2ba543726a6e3c/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d800da51f627696cc8d7893a7d2ba543726a6e3c/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d800da51f627696cc8d7893a7d2ba543726a6e3c/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 12 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Mülheim | Mülheim | 157 | 21,9 |
| 2 | Altstadt/Nord | Innenstadt | 120 | 48,6 |
| 3 | Nippes | Nippes | 116 | 38,7 |
| 4 | Neustadt/Süd | Innenstadt | 96 | 33,5 |
| 5 | Deutz | Innenstadt | 93 | 17,5 |
| 6 | Sülz | Lindenthal | 93 | 18,0 |
| 7 | Zollstock | Rodenkirchen | 90 | 17,9 |
| 8 | Bickendorf | Ehrenfeld | 88 | 38,1 |
| 9 | Ehrenfeld | Ehrenfeld | 86 | 22,7 |
| 10 | Neuehrenfeld | Ehrenfeld | 83 | 32,7 |
| 11 | Lindenthal | Lindenthal | 77 | 10,1 |
| 12 | Kalk | Kalk | 74 | 25,4 |
| 13 | Altstadt/Süd | Innenstadt | 68 | 29,4 |
| 14 | Niehl | Nippes | 66 | 5,5 |
| 15 | Neustadt/Nord | Innenstadt | 60 | 17,3 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 437 | 18,6 % | 26,6 |
| Nippes | 340 | 14,5 % | 10,8 |
| Lindenthal | 329 | 14,0 % | 7,9 |
| Ehrenfeld | 329 | 14,0 % | 13,7 |
| Mülheim | 306 | 13,0 % | 5,8 |
| Rodenkirchen | 261 | 11,1 % | 4,8 |
| Kalk | 205 | 8,7 % | 5,4 |
| Porz | 96 | 4,1 % | 1,2 |
| Chorweiler | 49 | 2,1 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d800da51f627696cc8d7893a7d2ba543726a6e3c/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **00–01 Uhr** (444 Fahrten). Ø Strecke heute: **1.808 m** Luftlinie, Ø Geschwindigkeit: **9,6 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 1 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 444 | – | 1.808 | – | 9,6 | – |
| 01–02 Uhr | 0 | – | – | – | – | – |
| 02–03 Uhr | 0 | – | – | – | – | – |
| 03–04 Uhr | 0 | – | – | – | – | – |
| 04–05 Uhr | 0 | – | – | – | – | – |
| 05–06 Uhr | 0 | – | – | – | – | – |
| 06–07 Uhr | 0 | – | – | – | – | – |
| 07–08 Uhr | 0 | 80,0 | – | 1.696 | – | 10,4 |
| 08–09 Uhr | 0 | 297,0 | – | 1.488 | – | 7,3 |
| 09–10 Uhr | 0 | 456,0 | – | 1.535 | – | 8,6 |
| 10–11 Uhr | 0 | 470,0 | – | 1.431 | – | 7,4 |
| 11–12 Uhr | 0 | 461,0 | – | 1.518 | – | 7,9 |
| 12–13 Uhr | 0 | 691,0 | – | 1.587 | – | 7,1 |
| 13–14 Uhr | 0 | 897,0 | – | 1.685 | – | 7,6 |
| 14–15 Uhr | 0 | 937,0 | – | 2.004 | – | 7,9 |
| 15–16 Uhr | 0 | 781,0 | – | 1.573 | – | 7,4 |
| 16–17 Uhr | 0 | 750,0 | – | 1.585 | – | 7,5 |
| 17–18 Uhr | 0 | 1.034,0 | – | 2.128 | – | 7,9 |
| 18–19 Uhr | 0 | 975,0 | – | 1.735 | – | 8,1 |
| 19–20 Uhr | 0 | 859,0 | – | 1.540 | – | 7,4 |
| 20–21 Uhr | 0 | 700,0 | – | 1.513 | – | 8,1 |
| 21–22 Uhr | 0 | 574,0 | – | 1.431 | – | 7,3 |
| 22–23 Uhr | 0 | 554,0 | – | 1.636 | – | 8,6 |
| 23–24 Uhr | 0 | 517,0 | – | 1.724 | – | 9,0 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d800da51f627696cc8d7893a7d2ba543726a6e3c/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Ehrenfeld ↔ Neuehrenfeld | 269 | 1,1 |
| 2 | Neustadt/Süd ↔ Sülz | 268 | 1,6 |
| 3 | Altstadt/Süd ↔ Neustadt/Süd | 267 | 1,1 |
| 4 | Lindenthal ↔ Neustadt/Süd | 265 | 1,6 |
| 5 | Altstadt/Nord ↔ Neustadt/Nord | 262 | 1,1 |
| 6 | Neustadt/Nord ↔ Neustadt/Süd | 221 | 1,7 |
| 7 | Lindenthal ↔ Sülz | 192 | 1,2 |
| 8 | Ehrenfeld ↔ Neustadt/Nord | 183 | 1,8 |
| 9 | Altstadt/Nord ↔ Neustadt/Süd | 173 | 1,7 |
| 10 | Altstadt/Nord ↔ Altstadt/Süd | 170 | 1,2 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `220025` | Kalk | 18 Std. |
| 2 | `220024` | Klinik Merheim | 18 Std. |
| 3 | `29852` | Bickendorf | 18 Std. |
| 4 | `220000` | außerhalb Kölns | 18 Std. |
| 5 | `225106` | Urbach | 18 Std. |
| 6 | `220035` | Rösrather Str./Gröppersgasse | 18 Std. |
| 7 | `225085` | Bergisch Gladbach S/Busbahnhof KVB | 18 Std. |
| 8 | `225088` | Mülheim | 18 Std. |
| 9 | `223898` | (H) Widdersdorf | 18 Std. |
| 10 | `223887` | Bickendorf | 18 Std. |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/d800da51f627696cc8d7893a7d2ba543726a6e3c/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| So 13.12. | 444 | 802,9 | 2 | 2.426 | 14 |
| Sa 12.12. | 11.033 | 18.445,5 | 54 | 2.391 | 199 |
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
