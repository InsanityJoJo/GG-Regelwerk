# Großerlacher Gefährten

> Vollständige, erklärende Referenz zu allen Spielmechaniken von **Bilbot** in der
> aktuellen Form. Gedacht als Script-Grundlage: von der großen Idee bis zu jeder
> Zahl. Reihenfolge ist so gewählt, dass man sie 1:1 als Kapitel erzählen kann.
> **Stand: 2026-12-22, gültig ab Akt 20.** Maßgeblich bei Widersprüchen ist das
> Grundregelwerk (`regelwerk/`); seine Zahlentabellen kommen direkt aus dem Bot.

---

## 0. Der Pitch in drei Sätzen

**„Großerlacher Gefährten"** ist ein kollaboratives Fitness-Rollenspiel für Freunde im
Mittelerde-Setting. Reales Training — Laufen, Krafttraining, Schwimmen, Yoga,
Radfahren, sogar Spaziergänge — wird in Punkte verwandelt, die eine gemeinsame
Quest voranbringen. Ein menschlicher Spielleiter (der GM, Jo) erzählt die Story;
**Bilbot** ist die Maschine darunter: er nimmt die Trainingseinheiten entgegen,
rechnet nach fairen Regeln aus, wie viel sie wert sind, und hält den Fortschritt fest.

**Die Kernidee, die alles zusammenhält:** Es ist *kooperativ, nicht kompetitiv*.
Niemand gewinnt gegen die anderen. Man gewinnt oder scheitert **gemeinsam** — und
das Regelwerk ist mit Absicht so gebaut, dass eine Gruppe nur zusammen erfolgreich
sein kann. Ein einzelner Fitness-Held kann die Quest nicht allein tragen (dazu
später beim „Anti-Carry").

---

## 1. Die Grundstruktur: Kampagne → Akt → Abenteuer

Das Spiel ist zeitlich in drei Ebenen geschachtelt:

- **Kampagne** — das gesamte, langfristige Abenteuer. Der Heldenname gilt die ganze Kampagne.
- **Akt** — ein Kapitel der Kampagne, rund **5 Abenteuer (Quests)**. Zu Beginn wählt
  jeder Klasse, Volk und Versprechen neu; am Ende kommt der **Levelaufstieg**, und
  bestimmte Ressourcen (die „Sam"-Hilfe) stehen wieder zur Verfügung.
  Bisher: Akt 01 „Von Bree nach Bruchtal", Zwischenakt 1.5 „Rast in Bruchtal", dann
  **Akt 20**. Weitere Zwischenakte werden fortlaufend nummeriert (21, 22 …).
- **Abenteuer / Quest** — die kleinste narrative Einheit. **Es ist immer nur genau
  EINE Quest gleichzeitig aktiv.** Sie hat Anforderungen (wie viele Punkte in welchem
  Stat gebraucht werden), startet sofort und **beendet sich automatisch**, sobald die
  Gruppe die Anforderungen erfüllt hat. Erst dann startet der GM die nächste. Was
  zwischen zwei Quests trainiert wird, geht nicht verloren — die nächste Quest sammelt
  es beim Start ein.

**Akt-Grenzen:**
- Ein neuer Akt beginnt **neutral**: Bis der GM die **Zählung freigibt** (`/akt` →
  🔓, ab dieser oder ab nächster Woche), wirkt jede Woche wie eine Pause — Punkte
  zählen für den Charakter, aber nicht fürs erste Abenteuer (das sammelt erst ab der
  freigegebenen Woche ein), dazu kein Schatten, kein Urteil, kein Wochen-Auftrag.
- Ein Akt **endet am letzten Sonntag einer vollen Spielwoche**, nie mittendrin.

Der GM steuert das mit `/akt` und `/abenteuer`. Alles andere läuft über die Spieler selbst.

---

## 2. Der Charakter: Klasse, Volk, Versprechen

Zu Beginn jedes Akts setzt jeder Spieler mit `/rat` („Der Rat von Elrond") seinen
Charakter auf — **einmal pro Akt**, gesperrt, **sobald eine Quest läuft**.

### 2.1 Der Heldenname
Ein fester Name, der **über alle Akte stabil** bleibt. In allen öffentlichen Ausgaben
zeigt der Bot „Heldenname (Discord-Name)".

### 2.2 Die Klasse — der Modus (×1.5)
Die Klasse beantwortet: *Woraus kommt deine Leistung?* Passt die Einheit, gibt es
**×1.5** auf die **ganze** Einheit — egal, auf welche Stats sie verteilt ist.

| Klasse | Modus | Kernfrage | Passt zu (Beispiele) |
|---|---|---|---|
| **Krieger** | aus der Kraft | Gegen Widerstand oder Gegner? | Hantel, Maschinen, Kraft-Calisthenics, Kettlebell, Kampfsport |
| **Waldläufer** | Ausdauer zu Fuß | Trägt mich mein eigener Schritt? | Laufen, Trail, Wandern, laufintensiver Ballsport |
| **Reiter** | Ausdauer durch ein Mittel | Trägt mich Rad, Wasser, Ski, Pferd? | Rad, E-Bike, Skaten, Schwimmen, Rudern, Ski, Reiten |
| **Jäger** | aus der Kontrolle | Ist mein Körper das Instrument? | Yoga, Pilates, Turnen, Parkour, Tanz, Bogenschießen, Klettern, Sport mit Hunden |

> **Der Match ist eng:** Ein *Reiter*, der *läuft*, bekommt **kein** ×1.5. Bei
> gemischten Einheiten zählt der **dominante** Modus. Erfasst per ehrlicher
> Selbstauskunft beim Loggen; der Bot zeigt dabei die Kernfrage der eigenen Klasse.
> Details: [[010_Klassen_Völker_Levelaufstieg]].

### 2.3 Das Volk — der Umstand (×1.2, stapelt)
Das Volk beantwortet: *Unter welchen Bedingungen trainierst du?* Es zählt, wenn der
Umstand ein **echter Teil** der Einheit war (grob ein Drittel oder mehr).

| Volk | Umstand | Passt zu |
|---|---|---|
| **Menschen** | gemeinsam | Partner, Gruppe, Mannschaft, Kurs, zusammen verabredet und beide aktiv, Kinder dabei (**Kontext**, nicht Sportart!) |
| **Elben** | Last von innen | eigener Körper als Last: Calisthenics, Turnen, Yoga |
| **Zwerge** | Last von außen / nach oben | Hantel, Rucking, Tragen/Ziehen, Klettern, Treppen, Höhenmeter, schwere Arbeit |
| **Hobbits** | Beständigkeit | **kein** ×1.2 — dafür die stärkste Streak-Tabelle |

### 2.4 Das Versprechen
Der maschinenprüfbare Kern ist ein Satz über **jede einzelne Einheit**:
**„Ich verspreche P Einheiten pro Woche, jeweils mindestens M Minuten, mit einer
Intensität von mindestens I."** (M oder I = 0 schaltet den Teil ab.) Daran wird der
**Schatten** gemessen (Kapitel 6). Dazu drei erzählende Sätze — was ich gebe, was ich
aufbringe, was es mir bedeutet. Siehe [[08_Rat_von_Elrond]].

---

## 3. Das Herzstück: eine Trainingseinheit loggen (`/training`)

Das ist der meistgenutzte Befehl, ein geführter Klick-Ablauf (Buttons und Dropdowns).

1. **Verteilung einstellen.** Mit ➖/➕-Steppern Gewichte setzen, z. B. *Kraft 2 ·
   Ausdauer 1 · Kontrolle 0*, mit Live-Prozenten. Kraft ist mit 1 vorbelegt.
2. **Intensität je Stat** (nur Stats mit Anteil > 0): Ausdauer → **Talk-Test**, Kraft →
   **Reps in Reserve (RIR)**, Kontrolle → **Konzentration & Körperspannung** (nur die
   Zahlen 1,0–3,0).
3. **Zwei Ja/Nein-Fragen:** „Passt zu deiner Klasse?" und „Passt zu deinem Volk?" — für
   die **ganze** Einheit, mit der Leitfrage der eigenen Klasse/des eigenen Volks.
4. **Bei Ausdauer-Anteil:** die **Disziplin per Dropdown** mit Erklär-Embed.
5. **Zum Schluss das Detail-Modal:** Gesamtdauer, Distanz (km bzw. m), bei Wandern, Rad,
   E-Bike und Inliner zusätzlich Höhenmeter, und eine **Notiz**.

**Verteilung:** Die Dauer wird **proportional** gesplittet (*2/1/0* über 60 min → 40 min
Kraft + 20 min Ausdauer). Jeder Anteil hat seine eigene Intensität; Klasse, Volk, Streak
und Schatten gelten für die ganze Einheit. Die Summe der Punkte bleibt gleich.

> **Sport-Einheit:** mindestens **10 Minuten**, Intensität ≥ 1.0. Alles darunter zählt nur
> über Schritte (`/extra`).

**Eintragen am selben Tag:** Bilbot speichert das Datum des Eintragens. Nachträge in die
Notiz schreiben und dem GM Bescheid geben.

Danach meldet der Bot öffentlich: Rohpunkte, davon quest-angerechnet, Tempo im Vergleich
zur **eigenen** Historie, Stand beim Versprechen.

---

## 4. Die Grundformel: wie aus Minuten Punkte werden

**Rein multiplikativ** — die Reihenfolge der Faktoren ist egal:

```
Rohpunkte = Dauer (min)
          × Intensität          (1.0 – 3.0)
          × Klassen-Faktor      (abhängig von Match UND Schatten)
          × Volk-Faktor         (1.2 bei Match, sonst 1.0; Hobbits immer 1.0)
          × Führerschaftsbonus  (Streak-Faktor; pausiert im Schatten)
          × Level-Faktor        (1 + 0.1 × Levelups in diesem Stat)
          × Distanz-Bonus       (nur Ausdauer mit Distanz; HIIT ×2, Sonstige ×1.5)
          × Tempo-Faktor        (nur Disziplinen mit Referenztempo; nie unter 1.0)
```

**Zwei Arten von Punkten:**
- **Rohpunkte** zählen für **Charakter & Story** — immer, ungekürzt.
- **Effektive Punkte** (nach dem Anti-Carry, Kapitel 8) zählen für die **Quest**.

### 4.1 Intensität — der ehrliche Marker

| Faktor | Talk-Test (Ausdauer) | Kraft: RIR | Kontrolle |
|---|---|---|---|
| 1.0 | ganze Sätze, mühelos | RIR ≥ 4 | 1,0 |
| 1.5 | ganze Sätze, aber spürbar | RIR 3 | 1,5 |
| 2.0 | kurze Sätze, außer Atem | RIR 2 | 2,0 |
| 2.5 | nur einzelne Worte | RIR 1 | 2,5 |
| 3.0 | kein Sprechen mehr | RIR 0 | 3,0 |

> **Der Talk-Test ist fitness-*relativ*** — er misst *deine* Anstrengung. Ein Anfänger,
> der außer Atem kommt, bekommt dieselbe Intensität wie ein Profi. Bei Konflikt mit
> einer RPE-Angabe gewinnt der Talk-Test. Kontrolle fragt: *Wie viel Konzentration und
> Körperspannung war nötig, um die Übung sauber auszuführen?*

### 4.2 Level-Faktor
Jeder Levelaufstieg (Kapitel 11) gibt **+0.1 permanent** auf einen Stat.

---

## 5. Die Sportarten im Detail: der Disziplin-Katalog

Jede Ausdauer-Disziplin ist im System **reine Daten** — eine neue Sportart ist ein
Tabelleneintrag, kein neuer Code. Der Distanz-Bonus ist **nur ein Punkte-Multiplikator**;
er löst **keine** Heldentat aus.

### 5.1 Effektive Distanz

`eff. km = Strecke ÷ Divisor + Höhenmeter ÷ 100`

- **Rad ÷ 2, Inliner ÷ 2, E-Bike ÷ 3** — 30 km Rad ≈ 15 „Lauf-Kilometer".
- **Höhenmeter** zählen bei **Wandern, Rad, E-Bike, Inliner**: 100 Hm = +1 eff. km.
- **Schwimmen** wird in Metern eingegeben und hat eine eigene Tabelle.
- **Reiten** zählt rohe km, ohne Höhenmeter (den Anstieg leistet das Pferd).

### 5.2 Die Distanz-Tabellen

**Gehen** (km, Ebene) — gedeckelt; nicht mit Schritten doppeln: ab 6 km ×1.1 · ab 12 km ×1.2

**Wandern** (eff. km): ab 12 ×1.2 · ab 25 ×1.5 · ab 32 ×1.8 · ab 45 ×2.0

**Rennen** (km) — die feinste Leiter:

| ab km | 3 | 5 | 10 | 15 | 21 | 25 | 30 | 35 | 40 | 42 |
|---|---|---|---|---|---|---|---|---|---|---|
| Faktor | 1.1 | 1.2 | 1.3 | 1.4 | 1.5 | 1.6 | 1.7 | 1.8 | 1.9 | 2.0 |

**Rad / E-Bike / Inliner** (eff. km): ab 10 ×1.2 · ab 15 ×1.5 · ab 21 ×1.8 · ab 40 ×2.0

**Schwimmen** (m, nach Deutschem Schwimmabzeichen ü30): ab 401 ×1.2 · ab 801 ×1.3 ·
ab 1500 ×1.5 · ab 2000 ×1.8 · ab 2500 ×2.0

**Reiten** (km, Startwert): ab 6 ×1.1 · ab 12 ×1.2 · ab 18 ×1.4 · ab 30 ×1.7 · ab 45 ×2.0

**HIIT** — keine Strecke, die **Dauer zählt doppelt** (×2.0).

**Sonstige** („Ausdauer ohne Distanz": Ergometer, Hula-Hoop, Trampolin …) — fest ×1.5.

> Diese Werte sind die Kopie zum Lesen; die verbindlichen Tabellen erzeugt der Bot im
> Grundregelwerk (Kapitel „Ausdauer").

### 5.3 Der Tempo-Faktor — warum Trödeln nicht lohnt
Die Formel ist linear in der Dauer — für **dieselbe Distanz** brächte ein langsamerer Lauf
sonst mehr Punkte. Deshalb:

```
Tempo-Faktor = clamp( (Referenztempo / eigenes Tempo) ^ 1.3 , 1.0 , 2.0 )
```

- Beim Referenztempo genau **1.0**, schneller → Bonus bis ×2.0.
- **Nie ein Malus:** Langsamer als das Referenztempo bleibt bei 1.0 — niemand wird für
  sein Tempo bestraft.
- Gerechnet auf die **Gesamtdauer** der Einheit, auch wenn sie verteilt ist.

Referenztempi: Rennen 6:00/km · Rad 25 km/h · E-Bike 30 km/h · Inliner 20 km/h ·
Schwimmen 2:30/100 m. **Kein** Tempo-Faktor bei Gehen, Wandern, Reiten, HIIT, Sonstige.

> Der Tempo-Faktor ist *absolut*, der Talk-Test *relativ*. Zusätzlich vergleicht der Bot
> dein Tempo mit **deiner eigenen** Historie derselben Disziplin und ähnlicher Distanz —
> nie mit den anderen.

---

## 6. Der Schatten des Rings — das dramatische Herz

Der **Schatten** misst gebrochene Versprechen. Er steigt, wenn man sein wöchentliches
Versprechen reißt, und hat echte, spürbare Konsequenzen.

### 6.1 Die Spielwoche
Verbindlich: **Montag 00:00 bis Sonntag 23:59** (seit 28.09.2026; davor So–Sa). Gilt
überall: Schatten, Streak, Wochen-Auftrag, Extras-Caps.

### 6.2 Der Wochenstatus
Eine Einheit **zählt**, wenn sie die Minuten- und die Intensitäts-Latte des Versprechens
nimmt. Mit `q` = zählende Einheiten:

- **Gehalten** — `q ≥ P`
- **Gebrochen** — `q < P` (auch zwei von drei sind gebrochen)
- **Pause** — `/pause`, Rast oder vor der Zählungs-Freigabe — neutral

*Teilweise* (zwei Teilweise = ein Gebrochen) galt nur in Akt 01. Der GM kann eine Woche
von Hand festlegen. Das **Urteil** postet der Bot **Montag 18:00** für die Vorwoche,
gesammelt, nur wenn jemand gebrochen hat.

### 6.3 Die fünf Schatten-Stufen

| Stufe | Name |
|---|---|
| 0 | **Klar** |
| 1 | **Erste Flüstern** |
| 2 | **Schatten naht** |
| 3 | **Im Bann** |
| 4 | **Eidbrecher** |

### 6.4 Wie sich der Schatten bewegt
Chronologisch Woche für Woche:
- **Gebrochen** → Schatten **+1**.
- **Gehalten** → **2× in Folge = −1 Stufe**, **4× in Folge = zurück auf Klar**.
- **Pause** → **neutral**.
- **Sam** (Kapitel 7) → **−1 Stufe**, wirkt *nach* dem Wochenstatus.

### 6.5 Die Konsequenzen — der Schatten frisst deine Boni

| Schatten | Klasse passt | Klasse passt nicht | Führerschaftsbonus |
|---|---|---|---|
| 0 Klar | 1.5 | 1.0 | aktiv |
| 1 Erste Flüstern | 1.5 | 1.0 | pausiert |
| 2 Schatten naht | 1.0 | 1.0 | pausiert |
| 3 Im Bann | **0.5** | **0.5** | pausiert |

> Auf Stufe 3 zählt **jede** Einheit nur die Hälfte, ob passend oder nicht. Absicht: Der Spieler ist im Bann
> des Rings und trägt kaum noch zur Quest bei.

### 6.6 Eidbrecher — der Point of no Return
**Stufe 4** ist **terminal für den Akt und NICHT erlösbar** — kein 4×-Gehalten, kein Sam.
`/training` und `/extra` sind gesperrt. Erst der nächste Akt ist ein Neuanfang.

### 6.7 „Stand VOR der Woche"
Die Boni einer Einheit nutzen Schatten und Streak aus den **abgeschlossenen Vorwochen**.
Eine starke Woche hebt sich nicht selbst aus dem Schatten.

### 6.8 Pause und Rast
- **`/pause`** — laufende Woche als Auszeit (Urlaub, Krankheit, Erschöpfung). Neutral beim
  Schatten, die Streak reißt nicht (wächst aber nicht). **Höchstens 2 Wochen am Stück**;
  öffentlich.
- **`/rast`** — den **ganzen Akt** aussetzen. Ab der laufenden Woche kein Schatten, kein
  Wochen-Auftrag — aber auch kein `/training`/`/extra` mehr. Bisherige Punkte und Taten
  bleiben; nicht rückwirkend. Zwei Bestätigungen, nur der GM nimmt sie zurück.
  Wiedereinstieg im nächsten Akt per `/rat`.

---

## 7. Sam — Hilfe unter Freunden

`/sam`, benannt nach Samweis, der Frodo trägt.

- Wer einen **Führerschaftsbonus von ≥ 3 Wochen** hat und **keinen Schatten**, kann einem
  Mitspieler **−1 Schatten-Stufe** schenken.
- **Maximal 1× pro Akt pro Geber.**
- **Nicht auf Eidbrecher.**

> Wer selbst stark und beständig ist, kann einen strauchelnden Freund auffangen.

---

## 8. Anti-Carry — warum man nur zusammen gewinnt

Jede Quest fordert `R` Punkte in einem Stat. Je Quest legt der GM fest, welchen **Anteil
von R ein einzelner Spieler höchstens** beitragen kann (`share`, Standard **50 %**; bei
11 Spielern z. B. 25 %). Mit der Obergrenze `C = share · R` wird der Rohbeitrag `r`
abgestuft angerechnet:

```
bis 0,6·C          → volle Wertung (1:1)
0,6·C – 1,0·C      → halbe Wertung
1,0·C – 1,8·C      → Viertel-Wertung
über 1,8·C         → harte Obergrenze C
```

Bei 50 % ist das: bis 30 % von R voll, bis 50 % halb, bis 90 % ein Viertel, dann Schluss
bei 50 % von R. **Jeder Stat braucht also mindestens `1/share` Beitragende** (bei 50 %:
zwei, bei 25 %: vier).

Die Kurve ist **monoton und stetig** — mehr Training bringt nie weniger.

**Chronologische Füllung:** Zusätzlich gilt „Gesamt ≤ R", und Überfüllung wird
chronologisch zugeordnet — wer *zuletzt* loggt, verliert den Überhang (zählt dann nur
noch für den Charakter). GM-Beispiel „Sümpfe des Elends" (R = 1000): A trägt 500 roh
bei, B 300, C 400 — angerechnet wird nur bis R.

Manche Quests haben zusätzlich **Minima** je Stat (Bossfight).

---

## 9. Der Führerschaftsbonus (Streak) — Belohnung fürs Dranbleiben

Aufeinanderfolgende **Spielwochen mit ≥ 1 Sport-Einheit** — unabhängig davon, ob das
Versprechen gehalten wurde. Pause unterbricht nicht (verlängert aber nicht); eine Woche
ohne Einheit setzt zurück.

**Standard (alle außer Hobbits):**

| Streak (Wochen) | 0–2 | 3–5 | 6+ |
|---|---|---|---|
| Faktor | 1.0 | 1.15 | 1.3 |

**Hobbits:**

| Streak (Wochen) | 0 | 1 | 2 | 3 | 4 | 5+ |
|---|---|---|---|---|---|---|
| Faktor | 1.0 | 1.1 | 1.2 | 1.3 | 1.4 | 1.5 |

> Der Bonus **pausiert vollständig im Schatten** (ab Stufe 1). Beständig *und* im Klaren
> bleiben — beides zählt.

---

## 10. Schritte & Lifestyle — die kleinen Dinge (`/extra`, `/breakfast`)

Selbst gemeldete Punkte; sie fließen wie Rohpunkte in Quest und Charakter (mit Anti-Carry).

### 10.1 Schritte → Ausdauer (max 350/Woche)
Tag der laufenden Woche wählen, **rohe Schrittzahl** melden, beliebig oft. Punkte ergeben
sich **nicht-linear** aus dem Tages-Gesamt:

| Schritte/Tag | < 5.000 | 5.000–7.500 | 7.500–10.000 | 10.000–15.000 | 15.000+ |
|---|---|---|---|---|---|
| Punkte | 0 | 10 | 20 | 35 | 50 |

### 10.2 „Zweites Frühstück" (Lifestyle) → +5 pro Tag (max 35/Woche)
Persönliches Ziel (Text + Stat) einmalig mit **`/breakfast`**, jederzeit änderbar. Geloggt
über **`/extra`** per Tage-Stepper (nur vergangene Tage). `/status` zeigt „🍳 Frühstück X/7".

---

## 11. Heldentaten, Legendentaten & der Levelaufstieg

### 11.1 Heldentaten (`/heldentat`)
Selbst gewählte Ziele in drei Kategorien — **A** sportlich messbar, **B** persönlich
bedeutsam, **C** gemeinsam (≥ 2 Spieler). Jede mit **Beschreibung + Plan**; `/plan`
schreibt fort, der GM bestätigt mit `/htcheck`. Mehrere parallel möglich.

### 11.2 Legendentaten (`/legendentat`)
Etwas Außergewöhnliches, **beliebig oft** möglich. Für den Aufstieg wie eine Heldentat.

### 11.3 Keine automatischen Taten mehr
Strecken geben einen Distanz-Bonus, lösen aber **keine** Tat aus. Die bis Juli 2026
automatisch vergebenen Strecken-Taten bleiben als „(automatisch)" erhalten. Siehe [[17_Heldentaten_und_Legendentaten]].

### 11.4 Der Levelaufstieg (am Akt-Ende, `/levelup`)
Alle drei Bedingungen:
1. Der Akt ist abgeschlossen.
2. Im Akt eine **Heldentat oder Legendentat erreicht** (vom GM bestätigt).
3. Schatten beim Akt-Abschluss **Klar (0)**.

**Belohnung:** **+0.1 permanent** auf einen frei gewählten Stat plus eine **Ruf-Stufe**
(narrativ, siehe [[010_Klassen_Völker_Levelaufstieg]]). Der Spieler löst es selbst ein.

---

## 12. Der Wochen-Auftrag — die Sonder-Quest mit Druck

Manche Quests (z. B. „Flucht vor den schwarzen Reitern") verlangen ein **wöchentliches
Mindestmaß pro Spieler**, z. B. ≥ 200 Ausdauer-Rohpunkte in jeder vollen Spielwoche.

- Gezählt werden Rohpunkte aus **Training UND Extras** im geforderten Stat.
- Reißt ein nicht ausgenommener Spieler in einer abgeschlossenen Woche sein Minimum, gerät
  die Quest **in Schwierigkeiten**: Sie scheitert nicht, kann aber **nicht abschließen**,
  bis der GM mit `/questanpassung` reagiert (vergibt die verpassten Wochen; die Anforderung
  bleibt für die Zukunft). Der Bot meldet das einmal im Chat.
- **Ausgenommen:** Pause-/Rast-Wochen und Eidbrecher. Gewertet ab der ersten **vollen**
  Woche nach Quest-Start; die laufende Woche noch nicht.

> Hier trägt die Gruppe nur so schnell wie ihr langsamstes Mitglied.

---

## 13. Nebenquests — Abstecher vom Weg

Der GM schreibt je Abenteuer einen **Katalog** von Nebenquests aus (`/makesidequest`):
leichte und schwere, mit Anforderung für die Gruppe, Spielerzahl, ggf. Mindest-Intensität
und Belohnung. Spieler treten einer an (`/sidequest`, **1× pro Abenteuer**, per Code
beitreten). Jeder Katalog-Eintrag ist ein **Unikat**.

- **Der Preis:** Solange sie läuft, **verschluckt** sie alles, was ihre Mitglieder leisten —
  für den Charakter zählt alles weiter, der Hauptquest fehlt es. Nur der **Überhang** über
  die Anforderung fließt zurück; Stats, die sie nicht fordert, verfallen.
- **Belohnungen:** Multiplikator ab Abschluss (nie rückwirkend; additiv gestapelt), feste
  Punkte am Anti-Carry vorbei, oder eine Heldentat für jedes Mitglied.
- Eine **offene Nebenquest blockiert** den Abschluss der Hauptquest. Abbruch gibt alles zurück.
- Übersicht im Kanal **Montag und Freitag 18:00**.

---

## 14. Transparenz & Ausgaben

- **`/status`** (nur für einen selbst) — Quest-Fortschritt, eigener Beitrag, Faktoren,
  Versprechen, Frühstück, Wochen-Auftrag.
- **`/history_week`, `/history_akt`** — eigene Einheiten im Überblick.
- **`/distanzen`** — alle Distanz-Tabellen. **`/hilfe`** — alle Befehle.
- **Quest-Dashboard** — eine editierte Nachricht pro Quest mit Fortschrittsbalken,
  Beiträgen und der **Reisekarte**: Die Position der Gefährten auf der Karte folgt dem
  Quest-Fortschritt. Abgeschlossene Quests bleiben als eingefrorener Stand stehen.
- **Gruppen-Dashboard** — je Spieler eine Karte: Versprechen, Schatten-Stufe, Taten.
- **Wochen-Rückblick** — **Sonntag 18:00** ein erzählerischer Post: gesammelte Trainingszeit
  und Quest-Stand, ohne einzelne Spieler zu nennen.

**Für den GM als Chronist:** `/moment` (Story-Beats je Charakter), `/summary` (Akt-Bericht
als Markdown), `/export` (Datenschnittstelle für Dataview, siehe [[SCHEMA]]),
`/statistik` (Gruppen-Durchschnitte zur Quest-Planung), `/karte` und `/kartenstudio`
(Reisekarte zeichnen und pflegen).

---

## 15. Die Design-Philosophie in einem Absatz 

Jede Zahl in diesem System erzählt dieselbe Geschichte: **Fitness ist ein
gemeinsamer Weg, kein Wettkampf.** Der Anti-Carry zwingt zur Zusammenarbeit. Der
Talk-Test macht Anfänger und Profis gleich. Der Schatten belohnt Beständigkeit statt
Perfektion und verzeiht die schlechte Woche. Sam lässt die Starken die Schwachen
tragen. Pause und Rast schützen vor Übertraining und vor dem Leben, das manchmal
dazwischenkommt. Und der Levelaufstieg macht aus all dem eine echte Heldenreise über
Monate. Bilbot rechnet nur — die eigentliche Magie ist, dass echte Menschen zusammen
echten Sport machen und dabei eine Geschichte erleben.

---

*Technische Randnotiz: Alle abgeleiteten Werte — Schatten, Streak, Quest-Fortschritt,
Level — werden **berechnet, nie gespeichert**. Gespeichert sind nur die Rohfakten
(append-only Logs). Dadurch lässt sich jede Formel ändern und rückwirkend neu durchrechnen;
Regeländerungen werden deshalb **am Akt** geschaltet, damit alte Akte unverändert bleiben.
Die gesamte Rechenlogik ist rein (ohne Datenbank/Discord) und unit-getestet.*
