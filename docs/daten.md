# Datenablage

Alle Daten liegen als CSV in [`data/`](../data). Zeitstempel sind **UTC** im Format
`2026-12-11T18:47Z` (minutengenau). Koordinaten sind WGS 84 mit fünf Nachkommastellen (etwa 1 m).

## Warum CSV?

Der laufende Monat wird nur um Zeilen ergänzt. Git speichert dann nur die neuen Zeilen, und jede
Änderung bleibt im Diff lesbar. Parquet wäre kleiner, müsste aber bei jedem Commit komplett neu
geschrieben werden. Abgeschlossene Monate werden zu `YYYY-MM.csv.gz` komprimiert, sie ändern sich nicht mehr.
pandas, DuckDB und R lesen beide Formate direkt:

```sql
-- DuckDB
SELECT bike, count(*) AS fahrten, sum(distance_m) / 1000 AS km
FROM read_csv('data/moves/*.csv*')
WHERE kind = 'trip'
GROUP BY bike ORDER BY km DESC LIMIT 10;
```

## Dateien

### `data/moves/YYYY-MM.csv` – Bewegungen

Eine Zeile je erkanntem Positionswechsel. Monat = Monat des Abrufs in Berliner Zeit.

| Spalte | Bedeutung |
|---|---|
| `t_start` | letzter Abruf, in dem das Rad noch am alten Ort stand |
| `t_end` | erster Abruf, in dem das Rad am neuen Ort stand |
| `bike` | Radnummer |
| `bike_type` | nextbike-Radtyp (z. B. `196`) |
| `from_lat`, `from_lng` | alter Ort |
| `to_lat`, `to_lng` | neuer Ort |
| `from_st`, `to_st` | Stadtteil-Nummer des alten und neuen Ortes, leer außerhalb Kölns |
| `distance_m` | Luftlinie in Metern |
| `kind` | `trip` (Fahrt) oder `relocation` (Umsetzung durch den Betreiber), siehe [Methodik](methodik.md) |

### `data/snapshots/YYYY-MM.csv` – Abrufe

| Spalte | Bedeutung |
|---|---|
| `ts` | Zeitpunkt des Abrufs |
| `bikes_visible` | Räder im Feed (abgestellt) |
| `available` | laut nextbike ausleihbare Räder |
| `booked` | laut nextbike reservierte Räder |
| `at_station` | Räder an einer Station |
| `free_floating` | frei abgestellte Räder |
| `outside_city` | Räder außerhalb der Kölner Stadtgrenze |

### `data/stadtteile/YYYY-MM.csv` – Räder je Stadtteil

Einmal pro Stunde (beim ersten Abruf der Stunde): `ts`, `stadtteil` (Nummer), `bikes`.
Alle 86 Stadtteile stehen in jeder Stunde drin, auch mit 0 Rädern.

### `data/current/bikes.csv` – letzte bekannte Position

Der Zustand, gegen den jeder Abruf verglichen wird. Eine Zeile je Rad:
`bike`, `bike_type`, `lat`, `lng`, `place_uid`, `place_name`, `station`, `stadtteil`,
`since` (seit wann das Rad an diesem Ort steht) und `last_seen` (letzter Abruf mit diesem Rad).
Räder, die 60 Tage lang nicht im Feed waren, fallen heraus.

### `data/geo/stadtteile.geojson` – Stadtteile

Die 86 Kölner Stadtteile mit `nummer`, `name`, `nr_stadtbezirk` und `stadtbezirk`, leicht vereinfacht
(etwa 3 m Toleranz). Quelle: Geoportal der Stadt Köln, Dienst *Basiskarten/kgg*, Ebene 3 *Stadtteil*.
Neu laden mit `make geo`.

### `data/state/meta.json`

`last_run` (letzter Abruf), `last_stadtteile_hour` und `last_published` (letzter Tagesbericht).
