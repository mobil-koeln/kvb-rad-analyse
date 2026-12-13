# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-13.%20Dezember%202026%2C%2002%3A44%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 13. Dezember 2026, 02:44 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.475-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.475"> <img src="https://img.shields.io/badge/Fahrten%20heute-1.013-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 1.013"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8d7b7ac45c23356458eefb828c2b228b868c9bc6/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.475 |
| … davon an einer Station | 614 |
| … davon frei im Stadtgebiet abgestellt | 1.861 |
| … davon außerhalb der Kölner Stadtgrenze | 79 |
| Fahrten heute | 1.013 |
| Bewegte Räder heute | 692 |
| Gefahrene Strecke heute (Luftlinie) | 1.947,6 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.923 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 9,4 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,9 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 12.046 |
| Abrufe des Live-Feeds | 232 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8d7b7ac45c23356458eefb828c2b228b868c9bc6/docs/images/top-raeder.svg" width="800"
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
| 1 | `220368` | 2 | 10,1 | 9,4 |
| 2 | `224751` | 3 | 9,1 | 4,4 |
| 3 | `220652` | 3 | 9,1 | 4,3 |
| 4 | `224425` | 3 | 8,8 | 3,9 |
| 5 | `223833` | 2 | 8,8 | 5,4 |
| 6 | `222267` | 4 | 8,7 | 4,6 |
| 7 | `220061` | 1 | 8,6 | 8,6 |
| 8 | `225078` | 3 | 8,4 | 4,0 |
| 9 | `224887` | 1 | 8,2 | 8,2 |
| 10 | `222138` | 3 | 8,1 | 5,5 |

</td>
<td valign="top">

<b>Diese Woche (KW 50)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220110` | 13 | 38,2 | 6,0 |
| 2 | `221926` | 21 | 35,2 | 3,6 |
| 3 | `222641` | 12 | 34,8 | 6,5 |
| 4 | `220044` | 18 | 34,8 | 5,1 |
| 5 | `222017` | 16 | 31,6 | 6,5 |
| 6 | `222538` | 11 | 30,5 | 6,7 |
| 7 | `222288` | 14 | 30,3 | 6,4 |
| 8 | `224157` | 14 | 30,1 | 6,8 |
| 9 | `224249` | 17 | 30,1 | 3,9 |
| 10 | `223419` | 17 | 29,8 | 4,1 |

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
| 4 | `220044` | 18 | 34,8 | 5,1 |
| 5 | `222017` | 16 | 31,6 | 6,5 |
| 6 | `222538` | 11 | 30,5 | 6,7 |
| 7 | `222288` | 14 | 30,3 | 6,4 |
| 8 | `224157` | 14 | 30,1 | 6,8 |
| 9 | `224249` | 17 | 30,1 | 3,9 |
| 10 | `223419` | 17 | 29,8 | 4,1 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220110` | 13 | 38,2 | 6,0 |
| 2 | `221926` | 21 | 35,2 | 3,6 |
| 3 | `222641` | 12 | 34,8 | 6,5 |
| 4 | `220044` | 18 | 34,8 | 5,1 |
| 5 | `222017` | 16 | 31,6 | 6,5 |
| 6 | `222538` | 11 | 30,5 | 6,7 |
| 7 | `222288` | 14 | 30,3 | 6,4 |
| 8 | `224157` | 14 | 30,1 | 6,8 |
| 9 | `224249` | 17 | 30,1 | 3,9 |
| 10 | `223419` | 17 | 29,8 | 4,1 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8d7b7ac45c23356458eefb828c2b228b868c9bc6/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8d7b7ac45c23356458eefb828c2b228b868c9bc6/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8d7b7ac45c23356458eefb828c2b228b868c9bc6/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 12 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Mülheim | Mülheim | 155 | 21,6 |
| 2 | Nippes | Nippes | 136 | 45,3 |
| 3 | Altstadt/Nord | Innenstadt | 109 | 44,2 |
| 4 | Sülz | Lindenthal | 106 | 20,5 |
| 5 | Zollstock | Rodenkirchen | 103 | 20,4 |
| 6 | Lindenthal | Lindenthal | 101 | 13,2 |
| 7 | Deutz | Innenstadt | 91 | 17,2 |
| 8 | Bickendorf | Ehrenfeld | 84 | 36,4 |
| 9 | Kalk | Kalk | 78 | 26,8 |
| 10 | Neuehrenfeld | Ehrenfeld | 74 | 29,2 |
| 11 | Ehrenfeld | Ehrenfeld | 74 | 19,6 |
| 12 | Neustadt/Süd | Innenstadt | 66 | 23,0 |
| 13 | Niehl | Nippes | 65 | 5,4 |
| 14 | Altstadt/Süd | Innenstadt | 62 | 26,8 |
| 15 | Bilderstöckchen | Nippes | 59 | 15,8 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Lindenthal | 380 | 15,9 % | 9,1 |
| Innenstadt | 379 | 15,8 % | 23,1 |
| Nippes | 362 | 15,1 % | 11,5 |
| Mülheim | 316 | 13,2 % | 6,0 |
| Ehrenfeld | 313 | 13,1 % | 13,0 |
| Rodenkirchen | 283 | 11,8 % | 5,2 |
| Kalk | 216 | 9,0 % | 5,7 |
| Porz | 98 | 4,1 % | 1,2 |
| Chorweiler | 49 | 2,0 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8d7b7ac45c23356458eefb828c2b228b868c9bc6/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **00–01 Uhr** (501 Fahrten). Ø Strecke heute: **1.923 m** Luftlinie, Ø Geschwindigkeit: **9,4 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 1 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 501 | – | 1.987 | – | 9,4 | – |
| 01–02 Uhr | 388 | – | 1.928 | – | 9,3 | – |
| 02–03 Uhr | 124 | – | 1.646 | – | 10,0 | – |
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8d7b7ac45c23356458eefb828c2b228b868c9bc6/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Neustadt/Süd ↔ Sülz | 293 | 1,6 |
| 2 | Ehrenfeld ↔ Neuehrenfeld | 281 | 1,1 |
| 3 | Altstadt/Süd ↔ Neustadt/Süd | 280 | 1,1 |
| 4 | Lindenthal ↔ Neustadt/Süd | 278 | 1,6 |
| 5 | Altstadt/Nord ↔ Neustadt/Nord | 266 | 1,1 |
| 6 | Neustadt/Nord ↔ Neustadt/Süd | 228 | 1,7 |
| 7 | Lindenthal ↔ Sülz | 206 | 1,3 |
| 8 | Ehrenfeld ↔ Neustadt/Nord | 197 | 1,8 |
| 9 | Ehrenfeld ↔ Lindenthal | 176 | 2,1 |
| 10 | Altstadt/Nord ↔ Neustadt/Süd | 175 | 1,7 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225106` | Urbach | 19 Std. |
| 2 | `29852` | Bickendorf | 19 Std. |
| 3 | `220000` | außerhalb Kölns | 19 Std. |
| 4 | `225100` | Longerich (R) | 19 Std. |
| 5 | `225047` | Humboldt/Gremberg | 19 Std. |
| 6 | `225039` | Lindenthal | 19 Std. |
| 7 | `225041` | Feuerbachstraße/Böcklinstr | 19 Std. |
| 8 | `225044` | Altstadt/Süd | 19 Std. |
| 9 | `225035` | (H) Humboldtstr | 19 Std. |
| 10 | `220081` | Fühlinger See/Stallagsbergweg | 19 Std. |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/8d7b7ac45c23356458eefb828c2b228b868c9bc6/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| So 13.12. | 1.013 | 1.947,6 | 7 | 2.441 | 33 |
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
