# KVB-Rad Analyse · Köln

<!-- generated:lastrun -->
<p align="center"><img src="https://img.shields.io/badge/Stand-12.%20Dezember%202026%2C%2013%3A17%20Uhr-E2001A?style=for-the-badge&labelColor=111111" alt="Stand: 12. Dezember 2026, 13:17 Uhr"> <img src="https://img.shields.io/badge/R%C3%A4der%20im%20Feed-2.384-333333?style=for-the-badge&labelColor=111111" alt="Räder im Feed: 2.384"> <img src="https://img.shields.io/badge/Fahrten%20heute-2.488-333333?style=for-the-badge&labelColor=111111" alt="Fahrten heute: 2.488"></p>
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
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/766786c005da02e50445921acc9245022cc00bf9/docs/images/auf-einen-blick.svg" width="800"
       alt="Übersichtskarte: Räder im Feed, Fahrten heute, gefahrene Strecke und Ø Tempo heute, dazu die Aufteilung der Räder auf Stationen und frei abgestellte Räder">
</p>

<details>
<summary>Alle Kennzahlen als Tabelle</summary>

<!-- generated:kennzahlen -->
| Kennzahl | Wert |
| :--- | ---: |
| Räder im Feed (abgestellt, nicht in Fahrt) | 2.384 |
| … davon an einer Station | 748 |
| … davon frei im Stadtgebiet abgestellt | 1.636 |
| … davon außerhalb der Kölner Stadtgrenze | 82 |
| Fahrten heute | 2.488 |
| Bewegte Räder heute | 1.150 |
| Gefahrene Strecke heute (Luftlinie) | 3.699,6 km |
| Ø Strecke je Fahrt heute (Luftlinie) | 1.487 m |
| Typische Fahrzeit heute (Median, geschätzt) | 10 min |
| Ø Geschwindigkeit heute (Luftlinie) | 8,2 km/h |
| Ø Geschwindigkeit letzte 7 Tage (Luftlinie) | 8,2 km/h |
| Fahrten seit Beginn (12. Dezember 2026) | 2.488 |
| Abrufe des Live-Feeds | 70 |
<!-- /generated:kennzahlen -->

</details>

## Welche Räder fahren am meisten?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/766786c005da02e50445921acc9245022cc00bf9/docs/images/top-raeder.svg" width="800"
       alt="Meistgefahrene Räder heute, diese Woche, diesen Monat und dieses Jahr: je Zeitraum die Zahl der Fahrten und die fünf Räder mit den meisten Kilometern Luftlinie">
</p>

<!-- generated:top -->
<details>
<summary>Top 10 je Zeitraum als Tabellen</summary>

<table>
<tr>
<td valign="top">

<b>Heute (Sa, 12. Dezember)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221985` | 8 | 13,7 | 4,4 |
| 2 | `221311` | 5 | 12,1 | 3,6 |
| 3 | `224602` | 6 | 11,8 | 3,8 |
| 4 | `221086` | 8 | 11,7 | 2,4 |
| 5 | `224944` | 4 | 10,8 | 4,6 |
| 6 | `224497` | 6 | 10,7 | 4,8 |
| 7 | `223008` | 5 | 10,7 | 3,4 |
| 8 | `223440` | 5 | 10,6 | 3,2 |
| 9 | `221144` | 4 | 10,5 | 4,2 |
| 10 | `221440` | 4 | 10,4 | 4,8 |

</td>
<td valign="top">

<b>Diese Woche (KW 50)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221985` | 8 | 13,7 | 4,4 |
| 2 | `221311` | 5 | 12,1 | 3,6 |
| 3 | `224602` | 6 | 11,8 | 3,8 |
| 4 | `221086` | 8 | 11,7 | 2,4 |
| 5 | `224944` | 4 | 10,8 | 4,6 |
| 6 | `224497` | 6 | 10,7 | 4,8 |
| 7 | `223008` | 5 | 10,7 | 3,4 |
| 8 | `223440` | 5 | 10,6 | 3,2 |
| 9 | `221144` | 4 | 10,5 | 4,2 |
| 10 | `221440` | 4 | 10,4 | 4,8 |

</td>
</tr>
<tr>
<td valign="top">

<b>Dieser Monat (Dezember 2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221985` | 8 | 13,7 | 4,4 |
| 2 | `221311` | 5 | 12,1 | 3,6 |
| 3 | `224602` | 6 | 11,8 | 3,8 |
| 4 | `221086` | 8 | 11,7 | 2,4 |
| 5 | `224944` | 4 | 10,8 | 4,6 |
| 6 | `224497` | 6 | 10,7 | 4,8 |
| 7 | `223008` | 5 | 10,7 | 3,4 |
| 8 | `223440` | 5 | 10,6 | 3,2 |
| 9 | `221144` | 4 | 10,5 | 4,2 |
| 10 | `221440` | 4 | 10,4 | 4,8 |

</td>
<td valign="top">

<b>Dieses Jahr (2026)</b>

| # | Rad | Fahrten | km | längste km |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `221985` | 8 | 13,7 | 4,4 |
| 2 | `221311` | 5 | 12,1 | 3,6 |
| 3 | `224602` | 6 | 11,8 | 3,8 |
| 4 | `221086` | 8 | 11,7 | 2,4 |
| 5 | `224944` | 4 | 10,8 | 4,6 |
| 6 | `224497` | 6 | 10,7 | 4,8 |
| 7 | `223008` | 5 | 10,7 | 3,4 |
| 8 | `223440` | 5 | 10,6 | 3,2 |
| 9 | `221144` | 4 | 10,5 | 4,2 |
| 10 | `221440` | 4 | 10,4 | 4,8 |

</td>
</tr>
</table>

</details>
<!-- /generated:top -->

## Wo stehen die Räder?

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/766786c005da02e50445921acc9245022cc00bf9/docs/images/karte-stadtteile.svg" width="100%"
       alt="Karte der 86 Kölner Stadtteile, eingefärbt nach der Zahl der dort abgestellten KVB-Räder, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtteile mit den meisten Rädern"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/766786c005da02e50445921acc9245022cc00bf9/docs/images/karte-dichte.svg" width="100%"
       alt="Dichtekarte der abgestellten KVB-Räder in Köln in Waben, von Dunkelgrau (keine) bis Rot (die meisten), darunter die Stadtbezirke mit den meisten Rädern"></td>
  </tr>
</table>

<!-- generated:stadtteile -->
<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/766786c005da02e50445921acc9245022cc00bf9/docs/images/stadtteile-ohne-rad.svg" width="800"
       alt="Karte: 13 von 86 Kölner Stadtteilen ohne ein einziges abgestelltes Rad, orange hervorgehoben, daneben ihre Namen">
</p>

<details>
<summary>Tabellen: die 15 Stadtteile mit den meisten Rädern und alle Stadtbezirke</summary>

**Die 15 Stadtteile mit den meisten Rädern**

| # | Stadtteil | Stadtbezirk | Räder | je km² |
| ---: | :--- | :--- | ---: | ---: |
| 1 | Altstadt/Nord | Innenstadt | 211 | 85,5 |
| 2 | Mülheim | Mülheim | 144 | 20,1 |
| 3 | Sülz | Lindenthal | 100 | 19,4 |
| 4 | Nippes | Nippes | 95 | 31,7 |
| 5 | Zollstock | Rodenkirchen | 92 | 18,3 |
| 6 | Deutz | Innenstadt | 91 | 17,2 |
| 7 | Lindenthal | Lindenthal | 89 | 11,7 |
| 8 | Kalk | Kalk | 88 | 30,2 |
| 9 | Niehl | Nippes | 79 | 6,6 |
| 10 | Ehrenfeld | Ehrenfeld | 67 | 17,7 |
| 11 | Neustadt/Süd | Innenstadt | 67 | 23,4 |
| 12 | Altstadt/Süd | Innenstadt | 64 | 27,6 |
| 13 | Bickendorf | Ehrenfeld | 60 | 26,0 |
| 14 | Müngersdorf | Lindenthal | 58 | 11,4 |
| 15 | Ossendorf | Ehrenfeld | 57 | 8,4 |

**Nach Stadtbezirk**

| Stadtbezirk | Räder | Anteil | je km² |
| :--- | ---: | ---: | ---: |
| Innenstadt | 486 | 21,1 % | 29,6 |
| Lindenthal | 372 | 16,2 % | 8,9 |
| Nippes | 313 | 13,6 % | 9,9 |
| Mülheim | 288 | 12,5 % | 5,5 |
| Ehrenfeld | 249 | 10,8 % | 10,3 |
| Rodenkirchen | 245 | 10,6 % | 4,5 |
| Kalk | 218 | 9,5 % | 5,8 |
| Porz | 83 | 3,6 % | 1,1 |
| Chorweiler | 49 | 2,1 % | 0,7 |

</details>
<!-- /generated:stadtteile -->

## Wann wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/766786c005da02e50445921acc9245022cc00bf9/docs/images/wann-gefahren.svg" width="800"
       alt="Drei Balkendiagramme untereinander auf einer gemeinsamen Stundenachse: begonnene Fahrten, Ø Strecke je Fahrt und Ø Geschwindigkeit je Stunde heute, jeweils mit dem Durchschnitt der Vortage als helle Marke">
</p>

Die Geschwindigkeit ist Luftlinie geteilt durch die geschätzte Fahrzeit. Weil echte Wege länger sind als die
Luftlinie, liegt die tatsächliche Fahrgeschwindigkeit etwas höher.

<!-- generated:stunden -->
Meiste Fahrten heute: **12–13 Uhr** (660 Fahrten). Ø Strecke heute: **1.487 m** Luftlinie, Ø Geschwindigkeit: **8,2 km/h**.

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
| 07–08 Uhr | 80 | – | 1.696 | – | 10,4 | – |
| 08–09 Uhr | 297 | – | 1.488 | – | 7,3 | – |
| 09–10 Uhr | 456 | – | 1.535 | – | 8,6 | – |
| 10–11 Uhr | 468 | – | 1.431 | – | 8,1 | – |
| 11–12 Uhr | 461 | – | 1.518 | – | 7,9 | – |
| 12–13 Uhr | 660 | – | 1.506 | – | 8,2 | – |
| 13–14 Uhr | 66 | – | 883 | – | 10,5 | – |
| 14–15 Uhr | 0 | – | – | – | – | – |
| 15–16 Uhr | 0 | – | – | – | – | – |
| 16–17 Uhr | 0 | – | – | – | – | – |
| 17–18 Uhr | 0 | – | – | – | – | – |
| 18–19 Uhr | 0 | – | – | – | – | – |
| 19–20 Uhr | 0 | – | – | – | – | – |
| 20–21 Uhr | 0 | – | – | – | – | – |
| 21–22 Uhr | 0 | – | – | – | – | – |
| 22–23 Uhr | 0 | – | – | – | – | – |
| 23–24 Uhr | 0 | – | – | – | – | – |

</details>
<!-- /generated:stunden -->

## Wohin wird gefahren?

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/766786c005da02e50445921acc9245022cc00bf9/docs/images/karte-fahrten.svg" width="800"
       alt="Karte der Kölner Stadtteile, eingefärbt nach der Zahl der dort begonnenen Fahrten in den letzten 30 Tagen">
</p>

<details>
<summary>Häufigste Verbindungen zwischen zwei Stadtteilen (letzte 30 Tage, beide Richtungen zusammen)</summary>

<!-- generated:verbindungen -->
| # | Verbindung | Fahrten | Ø km |
| ---: | :--- | ---: | ---: |
| 1 | Lindenthal ↔ Neustadt/Süd | 70 | 1,5 |
| 2 | Ehrenfeld ↔ Neuehrenfeld | 64 | 1,2 |
| 3 | Altstadt/Nord ↔ Neustadt/Nord | 61 | 1,1 |
| 4 | Altstadt/Süd ↔ Neustadt/Süd | 54 | 1,1 |
| 5 | Neustadt/Süd ↔ Sülz | 54 | 1,6 |
| 6 | Lindenthal ↔ Sülz | 47 | 1,1 |
| 7 | Altstadt/Nord ↔ Neustadt/Süd | 41 | 1,7 |
| 8 | Sülz ↔ Zollstock | 41 | 1,2 |
| 9 | Neustadt/Nord ↔ Nippes | 38 | 1,3 |
| 10 | Neustadt/Nord ↔ Neustadt/Süd | 37 | 1,9 |
<!-- /generated:verbindungen -->

</details>

<details>
<summary>Am längsten unbewegt (Räder, die gerade im Feed stehen; gemessen seit Beginn der Aufzeichnung)</summary>

<!-- generated:standzeit -->
| # | Rad | Ort (Station oder Stadtteil) | steht seit |
| ---: | :--- | :--- | ---: |
| 1 | `225106` | Urbach | 6 Std. |
| 2 | `29852` | Bickendorf | 6 Std. |
| 3 | `220000` | außerhalb Kölns | 6 Std. |
| 4 | `225105` | Niehl | 6 Std. |
| 5 | `225100` | Longerich (R) | 6 Std. |
| 6 | `225096` | (H) Bocklemünd (R) | 6 Std. |
| 7 | `220005` | Obenmarspforten | 6 Std. |
| 8 | `225041` | Feuerbachstraße/Böcklinstr | 6 Std. |
| 9 | `225042` | Klettenberg | 6 Std. |
| 10 | `225044` | Altstadt/Süd | 6 Std. |
<!-- /generated:standzeit -->

</details>

## Verlauf

<p align="center">
  <img src="https://raw.githubusercontent.com/mobil-koeln/kvb-rad-analyse/766786c005da02e50445921acc9245022cc00bf9/docs/images/verlauf.svg" width="800" alt="Balkendiagramm: erkannte Fahrten je Tag">
</p>

<!-- generated:verlauf -->
| Tag | Fahrten | km | Umsetzungen | Ø Räder im Feed | Abrufe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Sa 12.12. | 2.488 | 3.699,6 | 4 | 2.465 | 70 |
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
