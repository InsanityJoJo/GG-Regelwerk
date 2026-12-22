# Bilbot-`/export` — Schnittstellen-Definition (schema_version 1)

Dieses Dokument beschreibt das **Wire-Format** der Datei, die `/export` erzeugt
(`akt-<N>-daten.md`). Die gesamte Nutzlast liegt im **YAML-Frontmatter**; der Body ist
ein leerer Hinweis. Eine Datei = ein Akt = ein Schnappschuss (wird bei erneutem Export
überschrieben). Der Verlauf ergibt sich aus der Reihenfolge der Akt-Dateien.

> Quelle der Wahrheit für die *Implementierung* ist `CLAUDE.md` + `commands/export.py`.
> Dieses Dokument hält den **Vertrag** für Dataview-Konsumenten fest. Bei Schema-Änderungen
> wird `schema_version` erhöht und dieses Dokument mitgepflegt.

> **Changelog 2026-12-22** — an `commands/export.py` abgeglichen (`schema_version` weiter `1`):
> Spielwoche Mo–So · `versprechen` um `minuten_pro_einheit`, `intensitaet_pro_einheit`,
> `minuten_pro_woche` ergänzt · Quest-Status `failed` nur noch Altbestand ·
> `wochen_auftrag_gerissen` = Quest „in Schwierigkeiten“ · Wochenstatus `Teilweise` nur noch
> Altbestand/GM-Override.

> **Changelog 2026-07-24** — an `akt-1-daten.md` abgeglichen. Achtung: `schema_version` blieb
> `1`, obwohl Felder ergänzt/umbenannt wurden. Änderungen: Stat `beweglichkeit` → **`kontrolle`**
> umbenannt · Quest-Feld **`anti_carry_share`** neu · Training-Feld **`hoehenmeter`** neu ·
> `faktoren.`**`pace`** neu · `distanz_typ`-Werte erweitert (u. a. `rennen` statt `lauf`, dazu
> `gehen`, `wandern`, `reiten`, `sonstige`) · Tat-Feld **`automatisch`** neu, `plan_*` nullbar,
> `kategorie` **`L`** für Legendentat.

---

## Typen & Konventionen

- **date** — unquotiertes ISO `YYYY-MM-DD`. Dataview liest es als echtes Datum (Luxon).
- **num** — Zahl (Punkte auf 2 Nachkommastellen gerundet; Faktoren exakt).
- **int** — Ganzzahl.
- **str** — Text (in der YAML-Quelle doppelt gequotet, Sonderzeichen escaped).
- **bool** — `true`/`false`.
- **null** — Feld vorhanden, aber kein Wert.
- `<stat>` — die drei Stats `kraft`, `ausdauer`, `kontrolle` (immer alle drei als Schlüssel präsent). **`kontrolle` ersetzt seit 2026-07 den früheren Schlüssel `beweglichkeit`** — Konsumenten müssen den neuen Key lesen.

**Spielwoche:** seit 2026-09-28 **Montag–Sonntag**; `week`/`start`/`woche` ist immer der
**Montag** der Woche. Exporte von Akt 01 (vor der Umstellung erzeugt) tragen noch den Sonntag.

**Zwei Punkt-Kennzahlen (bewusst getrennt — entspricht dem Live-Bot):**

| Feld | Bedeutung | Zeitachse |
|---|---|---|
| `roh` | Charakter-Credit (wer den Marathon lief, bleibt der Held) | volle Akt-Zeitachse, Schatten/Streak „vor der Woche" bis heute/Akt-Ende |
| `angerechnet` | tatsächliche Quest-Anrechnung nach Anti-Carry (`counted_eff`) | Quest-Fenster (aktive Quest: ab Quest-Start) |

Die Pro-Eintrags-`angerechnet`-Werte summieren je Quest/Stat **exakt** zu `quests[].beitraege`.
`roh` und `angerechnet` desselben Eintrags können differieren — das ist gewollt (zwei Konzepte).

---

## Struktur (Überblick)

```ts
{
  schema_version: 1,
  akt:    { id, name, start, ende, status },
  generiert: date,
  spieler_anzahl: int,
  gruppe: { durchschnitt: {<stat>: AvgStat}, je_woche: [WeekAvgRow] },
  quests: [Quest],
  players: [Player],          // ← Charakterbögen lesen hier
}
```

---

## Top-Level

| Feld | Typ | Bedeutung |
|---|---|---|
| `schema_version` | int | Format-Version (aktuell `1`). |
| `akt.id` | int | Akt-ID (Reihenfolge = Kampagnen-Chronologie). |
| `akt.name` | str | Akt-Name. |
| `akt.start` | date | Akt-Start. |
| `akt.ende` | date \| null | Akt-Ende; `null` solange laufend. |
| `akt.status` | str | `active` \| `closed`. |
| `generiert` | date | Export-Datum (Schnappschuss-Zeitpunkt). |
| `spieler_anzahl` | int | Anzahl Charaktere im Akt. |

## `gruppe`

Gruppen-Durchschnitte = Basis für die nächste Quest. Nur **abgeschlossene** Wochen mit
Training; die laufende Woche zählt nicht.

`gruppe.durchschnitt.<stat>` (**AvgStat**):

| Feld | Typ | Bedeutung |
|---|---|---|
| `akt_oe` | num \| null | Akt-Ø = Mittel der Wochen-Schnitte. `null` = keine aktive Woche. |
| `trend` | num \| null | Verschiebung des Ø seit Vorwoche. |
| `week_delta` | num \| null | jüngste aktive Woche − vorherige. |
| `wochen` | int | Anzahl gewerteter Wochen. |

`gruppe.je_woche[]` (**WeekAvgRow**): `{ woche: date, <stat>: num|null, <stat>_n: int }`
— `<stat>_n` = Anzahl in der Woche aktiver Spieler.

## `quests[]` (**Quest**)

| Feld | Typ | Bedeutung |
|---|---|---|
| `quest_id` | int | — |
| `name` | str | — |
| `start` | date | Quest-Start. |
| `ende` | date \| null | Abschlussdatum; `null` solange `status == active`. |
| `status` | str | `active` \| `closed` \| `failed` (nur Altbestand — neue Quests scheitern nicht mehr, sie geraten „in Schwierigkeiten“). |
| `req.<stat>` | int | Stat-Anforderung R (`0` = nicht gefordert). |
| `min.<stat>` | int \| null | hartes Minimum (Bossfight) oder `null`. |
| `weekly.<stat>` | int \| null | Wochen-Auftrag je Spieler oder `null`. |
| `anti_carry_share` | num | max. effektiver Anteil eines Spielers an R (z. B. `0.5`; Default 0.5). |
| `fortschritt.<stat>` | num | angerechneter Gesamtfortschritt (Anti-Carry). |
| `erfuellt.<stat>` | bool \| null | Stat erfüllt? `null` = nicht gefordert (R=0). |
| `beitraege[]` | — | `{ player_id: int, stat: str, roh: num, angerechnet: num }` je Spieler/Stat. |
| `wochen_auftrag_gerissen` | bool | Quest „in Schwierigkeiten“ (eine volle Woche verfehlt, nicht vergeben); nur vorhanden, wenn ein `weekly`-Auftrag gesetzt ist. |

## `players[]` (**Player**)

| Feld | Typ | Bedeutung |
|---|---|---|
| `player_id` | int | Discord-User-ID (stabil). |
| `discord` | str \| null | Discord-Anzeigename (zuletzt gesehen). |
| `char` | str \| null | fester Heldenname (über Akte stabil) — **Match-Schlüssel für Charakterbögen**. |
| `klasse` | str | Krieger \| Waldläufer \| Reiter \| Jäger. |
| `volk` | str | Elben \| Menschen \| Zwerge \| Hobbits. |
| `versprechen` | obj | `{ aktivitaet, ressource, bedeutung: str\|null, pro_woche: int, minuten_pro_einheit: int, intensitaet_pro_einheit: num, minuten_pro_woche: int }` — `0` = Teil abgeschaltet; `minuten_pro_woche` ist Altweg (immer 0). |
| `schatten.stufe` | int | 0–4. |
| `schatten.name` | str | Klar · Erste Flüstern · Schatten naht · Im Bann · Eidbrecher. |
| `schatten.eidbrecher` | bool | terminal, nicht erlösbar. |
| `streak` | int | Führerschafts-Streak (Wochen) zum Stand jetzt/Akt-Ende. |
| `level_boni.<stat>` | num | **additiver** Bonus (0.1 je Levelup); Multiplikator = `1 + level_boni`. |
| `sam` | obj | `{ verfuegbar: bool, genutzt: bool }`. |
| `heldentat_erreicht` | bool | Heldentat im Akt erreicht (Levelaufstiegs-Bedingung). |
| `kennzahlen` | obj | siehe unten. |
| `wochen[]` | — | Wochen-Trajektorie (chronologisch), siehe unten. |
| `trainings[]` | — | **alle Sport-Einheiten einzeln**, siehe unten. |
| `extras[]` | — | Schritte/Lifestyle einzeln, siehe unten. |
| `taten[]` | — | Heldentaten/Legendentaten inkl. Plan, siehe unten. |
| `momente[]` | — | narrative Momente (Chronik), siehe unten. |

### `players[].kennzahlen`

| Feld | Typ | Bedeutung |
|---|---|---|
| `trainings` | int | Anzahl Sport-Einheiten im Akt. |
| `trainingstage` | int | Anzahl verschiedener Trainingstage. |
| `oe_dauer` | num \| null | Ø-Dauer je Einheit (min). |
| `haeufigster_stat` | str \| null | meisttrainierter Stat. |
| `distanz_km_gesamt` | num | Summe aller geloggten Distanzen (km). |
| `roh_summe.<stat>` | num | Roh-Summe je Stat (Charakter-Credit, volle Zeitachse). |

### `players[].wochen[]` (**Week**)

`{ start: date, status: str, schatten_vor: int, schatten_nach: int, streak: int,
   eidbrecher: bool, einheiten: int, roh: {<stat>: num}, extra: int }`

- `status` — `Gehalten` \| `Gebrochen` \| `Pause` (Rast und Wochen vor der Zählungs-Freigabe erscheinen als `Pause`). `Teilweise` nur in Akt 01 oder per GM-Override.
- `schatten_vor` / `_nach` — Stand zu Wochenbeginn / -ende (für Eintrags-Faktoren zählt `_vor`).
- `roh.<stat>` — Roh-Punkte der Woche je Stat. `extra` — Extra-Punkte der Woche.

### `players[].trainings[]` (**Training**)

| Feld | Typ | Bedeutung |
|---|---|---|
| `date` | date | Trainingstag. |
| `week` | date | Montag der Spielwoche (Akt 01: Sonntag). |
| `stat` | str | `kraft` \| `ausdauer` \| `kontrolle`. |
| `dauer` | num | Minuten. |
| `intensitaet` | num | 1.0–3.0 (Talk-Test / RIR / Fokus aufgelöst, je Stat-Anteil). |
| `class_match` | bool | passt zur Klasse (×1.5-Trigger, je nach Schatten). |
| `volk_match` | bool | passt zum Volk (×1.2; Hobbits immer 1.0). |
| `distanz_km` | num \| null | Distanz in km (Schwimmen wird in m eingegeben, in km gespeichert). |
| `distanz_typ` | str \| null | `rennen` \| `gehen` \| `wandern` \| `rad` \| `ebike` \| `inliner` \| `reiten` \| `schwimmen` \| `hiit` \| `sonstige` (früher `lauf` → jetzt `rennen`). |
| `hoehenmeter` | num \| null | Überwundene Höhenmeter, falls geloggt; sonst `null`. |
| `roh` | num | Roh-Punkte (Charakter-Credit). |
| `angerechnet` | num \| null | Quest-Anrechnung (Anti-Carry); `null` wenn `quest_id` null. |
| `quest_id` | int \| null | zugeordnete Quest beim Loggen. |
| `faktoren` | obj \| null | `{ klasse, volk, streak, level, distanz, pace: num }`; `null` falls Spieler in der Woche Eidbrecher. `distanz` = Distanz-Faktor, `pace` = Tempo-Faktor (Lauf-Pace). |
| `notiz` | str \| null | kurzes Trainingstagebuch. |

### `players[].extras[]` (**Extra**)

`{ date, week: date, typ: str, stat: str, punkte: int, schritte: int|null,
   angerechnet: num|null, quest_id: int|null }`
- `typ` — `steps` (→ immer `ausdauer`, Cap 350/Wo) \| `lifestyle` (freier Stat, Cap 35/Wo).
- `schritte` — rohe Tages-Schrittzahl (nur bei `steps`).

### `players[].taten[]` (**Tat**)

`{ kind: str, kategorie: str|null, beschreibung: str, status: str, erreicht: date|null,
   automatisch: bool, plan_schritte: str|null, plan_anpassung: str|null }`
- `kind` — `heldentat` \| `legendentat`. `kategorie` — `A` (sportlich) \| `B` (persönlich) \| `C` (gemeinsam) \| `L` (Legendentat; früher `null`).
- `status` — `open` \| `done`. `erreicht` — Abschlussdatum (GM via `/htcheck`).
- `automatisch` — `true` nur bei **alten** Distanz-Taten (bis 2026-07 automatisch vergeben, einmalig übernommen); neue Taten sind immer selbstgewählt. Bei `true` sind `plan_*` i. d. R. `null`.

### `players[].momente[]` (**Moment**)

`{ date, titel: str, text: str }` — akt-übergreifende Charakter-Chronik (GM via `/moment`).

---

## Beispiel-Queries

**DataviewJS — alle Trainings eines Helden aus einem Akt:**
```js
const held = "Bilbo Beutlin";
const p = dv.page("akt-3-daten").players.find(x => x.char === held);
dv.table(["Datum","Stat","Dauer","Int.","Roh","Quest"],
  p.trainings.map(t => [t.date, t.stat, t.dauer, t.intensitaet, t.roh, t.angerechnet]));
```

**DQL — Quest-Beiträge eines Helden (akt-übergreifend):**
```dataview
TABLE WITHOUT ID q.name AS Quest, b.stat, b.roh, b.angerechnet
FROM "Bilbot/Exporte"
FLATTEN quests AS q
FLATTEN q.beitraege AS b
WHERE b.player_id = 111
```

Ein fertiger, akt-übergreifender Charakterbogen liegt in `Charakterbogen-Template.md`.
