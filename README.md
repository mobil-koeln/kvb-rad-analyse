# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-15.%20Dezember%202026%2C%2020%3A34%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 15. Dezember 2026, 20:34 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.250-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.250"> <img src="https://img.shields.io/badge/Fahrten%20heute-14.515-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 14.515"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/28adb24f6bb9b30206594ac62c2f963ed445e383/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.250 |
| … davon an einer Station | 622 |
| … davon frei im Stadtgebiet abgestellt | 1.628 |
| … davon außerhalb der Kölner Stadtgrenze | 69 |
| Fahrten heute | 14.515 |
| Bewegte Räder heute | 1.892 |
| Gefahrene Strecke heute (Luftlinie) | 23.055,0 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.588 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 7,8 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 7,3 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 48.965 |
| Abrufe des Live-Feeds | 1.025 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/28adb24f6bb9b30206594ac62c2f963ed445e383/docs/images/top-raeder.svg" width="800"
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
| 1 | `223686` | 20 | 40,8 | 4,5 |
| 2 | `221558` | 20 | 39,7 | 6,1 |
| 3 | `221818` | 17 | 39,3 | 6,4 |
| 4 | `222959` | 20 | 38,6 | 5,9 |
| 5 | `220426` | 19 | 37,2 | 3,3 |
| 6 | `220262` | 12 | 36,5 | 7,2 |
| 7 | `222740` | 25 | 36,0 | 4,1 |
| 8 | `220823` | 18 | 34,4 | 3,9 |
| 9 | `224302` | 15 | 33,0 | 6,0 |
| 10 | `223924` | 19 | 32,9 | 3,8 |

</td>
<td valign="top">

<b>Diese Woche (KW 51)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `220262` | 32 | 67,2 | 7,2 |
| 2 | `223686` | 32 | 61,8 | 4,5 |
| 3 | `220206` | 35 | 61,5 | 4,4 |
| 4 | `220042` | 31 | 61,4 | 4,5 |
| 5 | `222100` | 43 | 59,0 | 4,7 |
| 6 | `224302` | 26 | 57,9 | 6,0 |
| 7 | `224550` | 29 | 56,4 | 5,5 |
| 8 | `222091` | 33 | 55,7 | 8,8 |
| 9 | `220504` | 32 | 55,2 | 5,6 |
| 10 | `222128` | 29 | 55,0 | 6,4 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 51 | 105,7 | 6,0 |
| 2 | `221515` | 49 | 90,5 | 4,4 |
| 3 | `223924` | 53 | 86,8 | 5,3 |
| 4 | `222641` | 47 | 85,9 | 6,5 |
| 5 | `222100` | 63 | 85,6 | 4,7 |
| 6 | `222288` | 39 | 85,4 | 7,4 |
| 7 | `223752` | 45 | 85,3 | 6,5 |
| 8 | `220124` | 49 | 84,3 | 5,0 |
| 9 | `221810` | 52 | 83,5 | 4,3 |
| 10 | `221642` | 46 | 83,5 | 6,0 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `224302` | 51 | 105,7 | 6,0 |
| 2 | `221515` | 49 | 90,5 | 4,4 |
| 3 | `223924` | 53 | 86,8 | 5,3 |
| 4 | `222641` | 47 | 85,9 | 6,5 |
| 5 | `222100` | 63 | 85,6 | 4,7 |
| 6 | `222288` | 39 | 85,4 | 7,4 |
| 7 | `223752` | 45 | 85,3 | 6,5 |
| 8 | `220124` | 49 | 84,3 | 5,0 |
| 9 | `221810` | 52 | 83,5 | 4,3 |
| 10 | `221642` | 46 | 83,5 | 6,0 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/28adb24f6bb9b30206594ac62c2f963ed445e383/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/28adb24f6bb9b30206594ac62c2f963ed445e383/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/28adb24f6bb9b30206594ac62c2f963ed445e383/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 11 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Mülheim | Mülheim | 138 | 19,3 |
| 2 | Sülz | Lindenthal | 111 | 21,5 |
| 3 | Ehrenfeld | Ehrenfeld | 105 | 27,7 |
| 4 | Neustadt/Nord | Innenstadt | 102 | 29,5 |
| 5 | Altstadt/Nord | Innenstadt | 95 | 38,5 |
| 6 | Nippes | Nippes | 93 | 31,0 |
| 7 | Niehl | Nippes | 92 | 7,7 |
| 8 | Deutz | Innenstadt | 89 | 16,8 |
| 9 | Neustadt/Süd | Innenstadt | 83 | 29,0 |
| 10 | Altstadt/Süd | Innenstadt | 76 | 32,8 |
| 11 | Kalk | Kalk | 66 | 22,7 |
| 12 | Zollstock | Rodenkirchen | 64 | 12,7 |
| 13 | Poll | Porz | 64 | 12,4 |
| 14 | Ossendorf | Ehrenfeld | 60 | 8,8 |
| 15 | Humboldt/Gremberg | Kalk | 58 | 20,4 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 445 | 20,4 % | 27,1 |
| Lindenthal | 314 | 14,4 % | 7,5 |
| Mülheim | 292 | 13,4 % | 5,5 |
| Nippes | 290 | 13,3 % | 9,2 |
| Ehrenfeld | 289 | 13,3 % | 12,0 |
| Kalk | 222 | 10,2 % | 5,9 |
| Rodenkirchen | 178 | 8,2 % | 3,3 |
| Porz | 106 | 4,9 % | 1,3 |
| Chorweiler | 45 | 2,1 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/28adb24f6bb9b30206594ac62c2f963ed445e383/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **17–18 Uhr** (1.461 Fahrten). Ø Strecke heute: **1.588 m** Luftlinie, Ø Geschwindigkeit: **7,8 km/h**.

<details>
<summary>Tabelle: Fahrten, Ø Strecke und Ø Geschwindigkeit je Stunde</summary>

„Vortage“ = Durchschnitt der letzten 3 Tage.

| Stunde | Fahrten heute | Fahrten Vortage | Ø Meter heute | Ø Meter Vortage | Ø km/h heute | Ø km/h Vortage |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 00–01 Uhr | 139 | 302,0 | 1.512 | 1.935 | 9,0 | 7,0 |
| 01–02 Uhr | 77 | 227,5 | 1.754 | 1.986 | 9,7 | 7,9 |
| 02–03 Uhr | 47 | 132,5 | 2.424 | 1.824 | 9,8 | 6,2 |
| 03–04 Uhr | 34 | 111,0 | 2.472 | 1.845 | 9,7 | 8,4 |
| 04–05 Uhr | 51 | 78,0 | 1.999 | 1.842 | 4,8 | 6,7 |
| 05–06 Uhr | 103 | 94,5 | 1.577 | 1.614 | 8,1 | 4,4 |
| 06–07 Uhr | 315 | 156,5 | 1.498 | 1.438 | 7,7 | 5,9 |
| 07–08 Uhr | 929 | 328,3 | 1.667 | 1.617 | 8,9 | 8,5 |
| 08–09 Uhr | 1.018 | 460,7 | 1.722 | 1.632 | 7,7 | 7,7 |
| 09–10 Uhr | 859 | 527,0 | 1.617 | 1.619 | 8,1 | 8,0 |
| 10–11 Uhr | 541 | 464,3 | 1.590 | 1.502 | 7,9 | 7,6 |
| 11–12 Uhr | 796 | 569,3 | 1.605 | 1.549 | 7,8 | 7,4 |
| 12–13 Uhr | 785 | 709,3 | 1.404 | 1.574 | 7,1 | 7,0 |
| 13–14 Uhr | 1.077 | 832,3 | 1.412 | 1.578 | 7,4 | 6,9 |
| 14–15 Uhr | 948 | 723,0 | 1.469 | 1.707 | 7,9 | 7,2 |
| 15–16 Uhr | 1.214 | 778,7 | 1.643 | 1.601 | 7,7 | 6,2 |
| 16–17 Uhr | 1.314 | 841,0 | 1.616 | 1.566 | 7,5 | 7,1 |
| 17–18 Uhr | 1.461 | 952,0 | 1.629 | 1.808 | 7,4 | 6,8 |
| 18–19 Uhr | 1.405 | 855,0 | 1.659 | 1.601 | 7,9 | 7,2 |
| 19–20 Uhr | 1.101 | 792,0 | 1.571 | 1.567 | 8,2 | 6,7 |
| 20–21 Uhr | 301 | 630,0 | 1.243 | 1.549 | 9,0 | 7,7 |
| 21–22 Uhr | 0 | 530,0 | – | 1.544 | – | 6,5 |
| 22–23 Uhr | 0 | 431,3 | – | 1.653 | – | 7,6 |
| 23–24 Uhr | 0 | 324,3 | – | 1.675 | – | 8,1 |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/28adb24f6bb9b30206594ac62c2f963ed445e383/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 1447 | 1,5 |
| 2 | Lindenthal ↔ Sülz | 1318 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 1197 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 1134 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 1090 | 1,6 |
| 6 | Ehrenfeld ↔ Neuehrenfeld | 879 | 1,1 |
| 7 | Ehrenfeld ↔ Lindenthal | 843 | 2,2 |
| 8 | Altstadt/Nord ↔ Altstadt/Süd | 834 | 1,2 |
| 9 | Ehrenfeld ↔ Neustadt/Nord | 779 | 1,8 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 759 | 1,7 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `220024` | Klinik Merheim | 3,5 Tage |
| 2 | `225106` | Urbach | 3,5 Tage |
| 3 | `29852` | Bickendorf | 3,5 Tage |
| 4 | `220000` | außerhalb Kölns | 3,5 Tage |
| 5 | `225100` | Longerich (R) | 3,5 Tage |
| 6 | `220035` | Rösrather Str./Gröppersgasse | 3,5 Tage |
| 7 | `225039` | Lindenthal | 3,5 Tage |
| 8 | `220028` | Aldi Flittard | 3,5 Tage |
| 9 | `225041` | Feuerbachstraße/Böcklinstr | 3,5 Tage |
| 10 | `220048` | (H) Widdersdorf | 3,5 Tage |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/28adb24f6bb9b30206594ac62c2f963ed445e383/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Di 15.12. | 14.515 | 23.055,0 | 83 | 2.328 | 248 |
| Mo 14.12. | 13.870 | 21.376,8 | 73 | 2.394 | 290 |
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
