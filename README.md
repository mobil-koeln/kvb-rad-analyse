# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-14.%20Dezember%202026%2C%2007%3A26%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 14. Dezember 2026, 07:26 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.416-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.416"> <img src="https://img.shields.io/badge/Fahrten%20heute-766-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 766"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/cd417e414038877c491550b657f6a37fd313cb2f/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.416 |
| … davon an einer Station | 670 |
| … davon frei im Stadtgebiet abgestellt | 1.746 |
| … davon außerhalb der Kölner Stadtgrenze | 83 |
| Fahrten heute | 766 |
| Bewegte Räder heute | 554 |
| Gefahrene Strecke heute (Luftlinie) | 1.163,9 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.519 m |
| Typische Fahrzeit heute (Median, geschätzt) | 5 min |
| Ø Geschwindigkeit heute (Luftlinie) | 9,8 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,5 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 21.338 |
| Abrufe des Live-Feeds | 578 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/cd417e414038877c491550b657f6a37fd313cb2f/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Mo, 14. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224758` | 3 | 9,9 | 5,3 |
| 2 | `221875` | 1 | 9,4 | 9,4 |
| 3 | `225023` | 4 | 8,9 | 6,0 |
| 4 | `221023` | 1 | 8,6 | 8,6 |
| 5 | `224244` | 3 | 8,4 | 5,4 |
| 6 | `220235` | 4 | 8,2 | 2,7 |
| 7 | `223251` | 3 | 8,2 | 3,7 |
| 8 | `223667` | 4 | 8,0 | 3,3 |
| 9 | `224039` | 3 | 7,9 | 3,5 |
| 10 | `222884` | 1 | 7,9 | 7,9 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224758` | 3 | 9,9 | 5,3 |
| 2 | `221875` | 1 | 9,4 | 9,4 |
| 3 | `225023` | 4 | 8,9 | 6,0 |
| 4 | `221023` | 1 | 8,6 | 8,6 |
| 5 | `224244` | 3 | 8,4 | 5,4 |
| 6 | `220235` | 4 | 8,2 | 2,7 |
| 7 | `223251` | 3 | 8,2 | 3,7 |
| 8 | `223667` | 4 | 8,0 | 3,3 |
| 9 | `224039` | 3 | 7,9 | 3,5 |
| 10 | `222884` | 1 | 7,9 | 7,9 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222641` | 22 | 56,8 | 6,5 |
| 2 | `223092` | 27 | 54,9 | 5,0 |
| 3 | `224325` | 25 | 54,5 | 5,8 |
| 4 | `220198` | 20 | 52,5 | 7,5 |
| 5 | `222017` | 26 | 50,6 | 6,5 |
| 6 | `220124` | 26 | 50,6 | 5,0 |
| 7 | `224583` | 25 | 48,9 | 6,0 |
| 8 | `223001` | 30 | 48,5 | 5,1 |
| 9 | `224302` | 25 | 47,8 | 4,8 |
| 10 | `222712` | 19 | 47,2 | 5,5 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `222641` | 22 | 56,8 | 6,5 |
| 2 | `223092` | 27 | 54,9 | 5,0 |
| 3 | `224325` | 25 | 54,5 | 5,8 |
| 4 | `220198` | 20 | 52,5 | 7,5 |
| 5 | `222017` | 26 | 50,6 | 6,5 |
| 6 | `220124` | 26 | 50,6 | 5,0 |
| 7 | `224583` | 25 | 48,9 | 6,0 |
| 8 | `223001` | 30 | 48,5 | 5,1 |
| 9 | `224302` | 25 | 47,8 | 4,8 |
| 10 | `222712` | 19 | 47,2 | 5,5 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/cd417e414038877c491550b657f6a37fd313cb2f/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/cd417e414038877c491550b657f6a37fd313cb2f/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/cd417e414038877c491550b657f6a37fd313cb2f/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 10 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Mülheim | Mülheim | 155 | 21,6 |
| 2 | Lindenthal | Lindenthal | 122 | 16,0 |
| 3 | Sülz | Lindenthal | 102 | 19,8 |
| 4 | Deutz | Innenstadt | 90 | 17,0 |
| 5 | Nippes | Nippes | 90 | 30,0 |
| 6 | Zollstock | Rodenkirchen | 90 | 17,9 |
| 7 | Altstadt/Nord | Innenstadt | 89 | 36,1 |
| 8 | Niehl | Nippes | 89 | 7,4 |
| 9 | Bickendorf | Ehrenfeld | 88 | 38,1 |
| 10 | Altstadt/Süd | Innenstadt | 75 | 32,4 |
| 11 | Ossendorf | Ehrenfeld | 73 | 10,7 |
| 12 | Ehrenfeld | Ehrenfeld | 64 | 16,9 |
| 13 | Kalk | Kalk | 63 | 21,7 |
| 14 | Neustadt/Süd | Innenstadt | 60 | 21,0 |
| 15 | Bilderstöckchen | Nippes | 60 | 16,0 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Lindenthal | 410 | 17,6 % | 9,9 |
| Innenstadt | 361 | 15,5 % | 22,0 |
| Nippes | 324 | 13,9 % | 10,3 |
| Mülheim | 301 | 12,9 % | 5,7 |
| Ehrenfeld | 294 | 12,6 % | 12,2 |
| Rodenkirchen | 270 | 11,6 % | 5,0 |
| Kalk | 221 | 9,5 % | 5,9 |
| Porz | 101 | 4,3 % | 1,3 |
| Chorweiler | 51 | 2,2 % | 0,8 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/cd417e414038877c491550b657f6a37fd313cb2f/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **06–07 Uhr** (253 Fahrten). Ø Strecke heute: **1.519 m** Luftlinie, Ø Geschwindigkeit: **9,8 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 2 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 100 | 503,0 | 1.714 | 1.983 | 9,2 | 7,6 |
| 01–02 Uhr | 62 | 392,0 | 2.322 | 1.934 | 10,8 | 8,7 |
| 02–03 Uhr | 41 | 223,0 | 1.787 | 1.831 | 7,7 | 7,3 |
| 03–04 Uhr | 37 | 185,0 | 1.572 | 1.899 | 9,5 | 8,2 |
| 04–05 Uhr | 39 | 116,0 | 2.006 | 1.802 | 10,2 | 7,3 |
| 05–06 Uhr | 97 | 91,0 | 1.603 | 1.630 | 10,2 | 3,2 |
| 06–07 Uhr | 253 | 55,0 | 1.364 | 1.467 | 9,9 | 3,2 |
| 07–08 Uhr | 137 | 70,5 | 1.010 | 1.620 | 9,9 | 8,9 |
| 08–09 Uhr | 0 | 214,0 | – | 1.529 | – | 7,4 |
| 09–10 Uhr | 0 | 372,0 | – | 1.578 | – | 8,5 |
| 10–11 Uhr | 0 | 441,0 | – | 1.517 | – | 7,3 |
| 11–12 Uhr | 0 | 478,5 | – | 1.608 | – | 7,6 |
| 12–13 Uhr | 0 | 657,5 | – | 1.657 | – | 7,5 |
| 13–14 Uhr | 0 | 788,0 | – | 1.704 | – | 7,2 |
| 14–15 Uhr | 0 | 769,0 | – | 1.884 | – | 7,5 |
| 15–16 Uhr | 0 | 720,5 | – | 1.647 | – | 7,6 |
| 16–17 Uhr | 0 | 744,5 | – | 1.591 | – | 7,7 |
| 17–18 Uhr | 0 | 868,0 | – | 1.963 | – | 7,1 |
| 18–19 Uhr | 0 | 806,5 | – | 1.664 | – | 8,0 |
| 19–20 Uhr | 0 | 727,0 | – | 1.579 | – | 7,1 |
| 20–21 Uhr | 0 | 588,5 | – | 1.558 | – | 8,3 |
| 21–22 Uhr | 0 | 494,5 | – | 1.455 | – | 6,7 |
| 22–23 Uhr | 0 | 418,5 | – | 1.640 | – | 7,7 |
| 23–24 Uhr | 0 | 345,0 | – | 1.696 | – | 7,8 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/cd417e414038877c491550b657f6a37fd313cb2f/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Neustadt/Süd ↔ Sülz | 506 | 1,6 |
| 2 | Altstadt/Süd ↔ Neustadt/Süd | 502 | 1,1 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 495 | 1,2 |
| 4 | Lindenthal ↔ Neustadt/Süd | 477 | 1,6 |
| 5 | Ehrenfeld ↔ Neuehrenfeld | 456 | 1,1 |
| 6 | Lindenthal ↔ Sülz | 438 | 1,3 |
| 7 | Neustadt/Nord ↔ Neustadt/Süd | 389 | 1,7 |
| 8 | Ehrenfeld ↔ Neustadt/Nord | 381 | 1,8 |
| 9 | Ehrenfeld ↔ Lindenthal | 331 | 2,2 |
| 10 | Altstadt/Nord ↔ Altstadt/Süd | 326 | 1,2 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `29852` | Bickendorf | 48 Std. |
| 2 | `220000` | außerhalb Kölns | 48 Std. |
| 3 | `220006` | Zündorf Ranzeler Str. | 48 Std. |
| 4 | `220012` | Merheim | 48 Std. |
| 5 | `225085` | Bergisch Gladbach S/Busbahnhof KVB | 48 Std. |
| 6 | `224090` | Teufelsbergstraße/Kallbergstraße | 48 Std. |
| 7 | `224095` | Adolf-Menzel-Str./Lukas-Cranach-Str. | 48 Std. |
| 8 | `224042` | Bayenthal | 48 Std. |
| 9 | `224046` | Klinik Merheim | 48 Std. |
| 10 | `224061` | RTL Picassoplatz | 48 Std. |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/cd417e414038877c491550b657f6a37fd313cb2f/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Mo 14.12. | 766 | 1.163,9 | 11 | 2.509 | 91 |
| So 13.12. | 9.528 | 16.125,2 | 49 | 2.427 | 288 |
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
