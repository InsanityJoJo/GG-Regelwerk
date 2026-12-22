# Die Gefährten 

> Vollständige, erklärende Referenz zu allen Spielmechaniken von **Bilbot** in der
> aktuellen Form. Gedacht als Script-Grundlage: von der großen Idee bis zu jeder
> Zahl. Reihenfolge ist so gewählt, dass man sie 1:1 als Kapitel erzählen kann.
> Stand: Akt-System, Single-Active-Quest, Punkte-Verteilung, Dashboard.

---

## 0. Der Pitch in drei Sätzen

**„Die Gefährten"** ist ein kollaboratives Fitness-Rollenspiel für Freunde im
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

- **Kampagne** — das gesamte, langfristige Abenteuer. Manche Dinge gibt es nur
  *einmal pro Kampagne* (z. B. die Legendentat).
- **Akt** — ein Kapitel der Kampagne, besteht aus **5 Abenteuern (Quests)**. Am Ende
  eines Akts passieren die großen Dinge: **Levelaufstieg**, Reset bestimmter
  Ressourcen (z. B. die „Sam"-Hilfe steht pro Akt wieder zur Verfügung). Klasse und
  Volk eines Charakters können sich zwischen Akten ändern.
- **Abenteuer / Quest** — die kleinste narrative Einheit. **Es ist immer nur genau
  EINE Quest gleichzeitig aktiv.** Sie hat Anforderungen (wie viele Punkte in welchem
  Stat gebraucht werden), startet sofort, und **beendet sich automatisch**, sobald die
  Gruppe die Anforderungen erfüllt hat. Erst dann startet der GM die nächste.

Der GM steuert das mit zwei Befehlen: `/akt` (Akt beginnen/beenden) und `/abenteuer`
(neue Quest starten). Alles andere läuft über die Spieler selbst.

---

## 2. Der Charakter: Klasse, Volk, Versprechen

Zu Beginn jedes Akts setzt jeder Spieler mit `/rat` („Der Rat von Elrond") seinen
Charakter auf. Drei Entscheidungen:

### 2.1 Der Heldenname
Ein fester Name, der **über alle Akte stabil** bleibt (z. B. „Aragorn"). In allen
öffentlichen Ausgaben zeigt der Bot „Heldenname (Discord-Name)".

### 2.2 Die Klasse — bestimmt, welche Sportart deine „Spezialität" ist
Die Klasse gibt einen **×1.5-Bonus** auf passende Aktivitäten — **aber nur**, wenn die
geloggte Aktivität wirklich zur Klasse passt (der „Klassen-Match").

| Klasse | Primär-Stat | Passt zu (Beispiele) |
|---|---|---|
| **Krieger** | Kraft | Krafttraining, Kampfsport |
| **Waldläufer** | Ausdauer | Laufen, Joggen, Trailrunning |
| **Reiter** | Ausdauer | Rad, Skating, Schwimmen, Ski, Rudern, Reiten |
| **Jäger** | Beweglichkeit | Yoga, Mobility, Präzision, Tanz, Parkour |

> **Wichtig fürs Video — der Match ist eng:** Ein *Reiter*, der *läuft*, bekommt
> **kein** ×1.5 — Laufen ist Waldläufer-Domäne. Man kann also nicht einfach alles zur
> eigenen Spezialität erklären. Das erfasst der Bot per ehrlicher Selbstauskunft
> beim Loggen („Passt das zu deiner Klasse? Ja/Nein").

### 2.3 Das Volk — ein zweiter, stapelbarer Bonus
Völker geben **×1.2** auf passende Aktivitäten und **stapeln** mit dem Klassen-Bonus.

| Volk | Passt zu |
|---|---|
| **Elben** | Körpergewicht, Akrobatik, Tanz, Beweglichkeit |
| **Menschen** | Sport mit Partner / gemeinsam / im Team / Kurse (**Kontext**, nicht Sportart!) |
| **Zwerge** | schwere körperliche Arbeit, vertikale Übungen (Klettern, Treppen) |
| **Hobbits** | **kein** ×1.2 — dafür eine eigene, stärkere Streak-Tabelle |

> Feinheit: Bei **Menschen** zählt der *Kontext*. Dieselbe Laufrunde ist volk-passend,
> wenn man sie mit einem Freund läuft — allein nicht. **Hobbits** sind die Ausnahme:
> Sie bekommen keinen Volk-Bonus, sind aber die Meister der **Beständigkeit** (siehe
> Streak). Der kleine, zähe Hobbit, der einfach *jede Woche* weitermacht.

### 2.4 Das Versprechen
Jeder Charakter gibt ein Versprechen ab, das den maschinenprüfbaren Kern hat:
**„Ich trainiere N-mal pro Woche."** Dieses `P` (trainings per week) ist der Maßstab,
an dem der **Schatten** gemessen wird (Kapitel 6). Dazu ein narrativer Teil
(Aktivität, Ressource, Bedeutung) für die Story.

> `/rat` ist **einmal pro Akt** möglich und wird **gesperrt, sobald eine Quest läuft**
> — man legt seinen Charakter zu Akt-Beginn fest, nicht mittendrin.

---

## 3. Das Herzstück: eine Trainingseinheit loggen (`/training`)

Das ist der meistgenutzte Befehl. Der Dialog ist bewusst als geführter Klick-Ablauf
gebaut (Discord-Buttons und Dropdowns), damit man nichts tippen muss außer am Ende
Zahlen und eine Notiz.

**Der Ablauf Schritt für Schritt:**

1. **Verteilung einstellen.** Eine Einheit zielt nicht mehr auf *einen* Stat, sondern
   wird verteilt. Mit ➖/➕-Steppern setzt man Gewichte, z. B. *Kraft 2 · Ausdauer 1 ·
   Beweglichkeit 0*. Live werden die Prozente angezeigt. „Weiter" ist gesperrt,
   solange alles auf 0 steht. Kraft ist mit 1 vorbelegt.
2. **Intensität je Stat** (nur für Stats mit Anteil > 0). Für Ausdauer/Beweglichkeit
   der **Talk-Test**, für Kraft **Reps in Reserve (RIR)** — mit kurzer Erklärung.
3. **Zwei Ja/Nein-Fragen:** „Passt zu deiner Klasse?" und „Passt zu deinem Volk?".
   Diese gelten für die **ganze** Einheit.
4. **Bei Ausdauer-Anteil:** die **Ausdauer-Disziplin per Dropdown** (Rennen, Rad,
   Schwimmen …) mit einem Begleit-Embed, das Wann-wählen, Besonderheiten,
   Distanzboni und Tempo-Bonus erklärt.
5. **Zum Schluss das Detail-Modal:** Gesamtdauer, bei Ausdauer die Distanz (km bzw.
   m), bei Wandern zusätzlich Höhenmeter, und eine **Notiz** (kurzes Trainings-Tagebuch).

**Was heißt „Verteilung"?** Die Gesamtdauer wird **proportional** auf die Stats mit
Gewicht > 0 gesplittet. Beispiel: *2/1/0* über 60 min → **40 min Kraft + 20 min
Ausdauer**. Jeder Anteil wird als eigene Zeile gespeichert (gemeinsame `session_id`),
bekommt seine eigene Intensität und ggf. die Distanz — aber Klassen-/Volk-Match,
Streak und Schatten gelten für die ganze Einheit. Weil die Formel linear in der Dauer
ist, bleibt die **Summe der Punkte identisch** zur ungeteilten Einheit.

> **Was zählt als „Sport-Einheit"?** Mindestens **10 Minuten**, mindestens
> Intensität 1.0, Talk-Test bestanden. Alles darunter ist eine *Aktivität* und zählt
> nur über Schritte (`/extra`), nicht als Training.

Nach dem Speichern bekommt der Spieler eine sofortige Rückmeldung: erzielte
Rohpunkte und wie viel davon der Quest angerechnet wurde.

---

## 4. Die Grundformel: wie aus Minuten Punkte werden

Das ist die zentrale Rechnung, und sie ist **rein multiplikativ** — die Reihenfolge
der Faktoren ist egal:

```
Rohpunkte = Dauer (min)
          × Intensität          (1.0 – 3.0)
          × Klassen-Faktor      (abhängig von Match UND Schatten)
          × Volk-Faktor         (1.2 bei Match, sonst 1.0; Hobbits immer 1.0)
          × Führerschaftsbonus  (Streak-Faktor; pausiert im Schatten)
          × Level-Faktor        (1 + 0.1 × Levelups in diesem Stat)
          × Distanz-Bonus        (nur Cardio mit Distanz; sonst 1.0)
          × Tempo-Faktor        (Pace-Bonus; nur Disziplinen mit Referenztempo)
```

**Zwei Arten von Punkten — der Merksatz fürs Video:**
- **Rohpunkte** zählen für **Charakter & Story**. Wer den Marathon gelaufen ist,
  bleibt der Held dieses Laufs — immer, ungekürzt.
- **Effektive Punkte** (Rohpunkte *nach* dem Anti-Carry, Kapitel 8) zählen für die
  **Quest-Erfüllung**.

Diese Trennung ist elegant: Dein Heldentum wird nie beschnitten, aber für den *Erfolg
der Gruppe* zählt Zusammenarbeit statt Einzelleistung.

### 4.1 Intensität — der ehrliche Marker
Eine 5-stufige Skala. Statt Fachbegriffen fragt der Bot je Stat nur den ehrlichen,
körperlichen Marker ab.

| Faktor | Talk-Test (Ausdauer) | Kraft: Reps in Reserve (RIR) |
|---|---|---|
| 1.0 | ganze Sätze, mühelos | RIR ≥ 4 |
| 1.5 | ganze Sätze, aber spürbar | RIR 3 |
| 2.0 | kurze Sätze, außer Atem | RIR 2 |
| 2.5 | nur einzelne Worte | RIR 1 |
| 3.0 | kein Sprechen mehr | RIR 0 |

> **Der Talk-Test ist fitness-*relativ*** — er misst *deine* Anstrengung, nicht dein
> absolutes Tempo. Ein Anfänger, der außer Atem kommt, bekommt dieselbe Intensität wie
> ein Profi, der es tut. Das ist bewusst so: Anstrengung soll belohnt werden, egal auf
> welchem Level man startet. (Bei RPE-Konflikt gewinnt immer der Talk-Test.)

### 4.2 Level-Faktor
Jeder Levelaufstieg (Kapitel 11) gibt **+0.1 permanent** auf einen Stat. Ein
Charakter mit 3 Levelups in Kraft rechnet Kraft-Einheiten dauerhaft mit ×1.3. Das ist
die langfristige Belohnung fürs Dranbleiben über Akte hinweg.

---

## 5. Die Sportarten im Detail: der Disziplin-Katalog

Jede Ausdauer-Disziplin ist im System **reine Daten** — eine Tabelle mit Schwellen.
Das ist ein Design-Highlight: Eine neue Sportart hinzuzufügen bedeutet *einen
Tabelleneintrag*, keinen neuen Code. Der Distanz-Bonus belohnt **längere** Strecken.

### 5.1 Effektive Distanz — der Trick, alles vergleichbar zu machen
Nicht jede Distanz ist gleich viel wert. Der Bot rechnet alles auf ein
**Lauf-Äquivalent** um:
- **Schwimmen** wird in Metern eingegeben (aber wie alles in km gespeichert).
- **Rad ÷ 2, E-Bike ÷ 3, Inliner ÷ 2** — 30 km Rad ≈ 15 „Lauf-Kilometer".
- **Wandern**: Höhenmeter zählen mit — **100 Höhenmeter = 1 km** effektive Distanz,
  oben drauf auf die Strecke.

### 5.2 Die Distanz-Tabellen

**Gehen** (km, Ebene) — gedeckelt, **keine** Heldentat. Nicht mit Schritten doppeln.

| ab | Faktor |
|---|---|
| 6 km | 1.1 |
| 12 km | 1.2 |

**Wandern** (auf effektive km = Strecke + Höhenmeter/100):

| ab (eff.) | Faktor | Auszeichnung |
|---|---|---|
| 12 | 1.2 | |
| 25 | 1.5 | **Heldentat** |
| 32 | 1.8 | |
| 45 | 2.0 | **Legendentat** |

**Rennen** (km) — die feinste Leiter, Meilenstein um Meilenstein:

| ab | Faktor | Auszeichnung |
|---|---|---|
| 3 | 1.1 | |
| 5 | 1.2 | |
| 10 | 1.3 | |
| 15 | 1.4 | |
| 21 | 1.5 | **Heldentat** (Halbmarathon) |
| 25 | 1.6 | |
| 30 | 1.7 | |
| 35 | 1.8 | |
| 40 | 1.9 | |
| 42 | 2.0 | **Legendentat** (Marathon) |

**Rad / E-Bike / Inliner** (auf effektive km):

| ab (eff.) | Faktor | Auszeichnung |
|---|---|---|
| 10 | 1.2 | |
| 15 | 1.5 | **Heldentat** |
| 21 | 1.8 | |
| 40 | 2.0 | **Legendentat** |

> Wegen der Divisoren heißt das real: Rad-Heldentat ab **30 km**, E-Bike ab **45 km**,
> Inliner ab **30 km**.

**Schwimmen** (Meter, nach Deutschem Schwimmabzeichen ü30):

| ab | Faktor | Auszeichnung |
|---|---|---|
| 401 m | 1.2 | |
| 801 m | 1.3 | |
| 1500 m | 1.5 | **Heldentat** |
| 2000 m | 1.8 | |
| 2500 m | 2.0 | **Legendentat** |

**HIIT** — keine Strecke, dafür zählt die **Dauer doppelt** (×2). Kurz, intensiv,
belohnt.

### 5.3 Der Tempo-Faktor — warum Schnecken nicht gewinnen
Ein subtiles Problem: Die Formel ist linear in der Dauer. Für **dieselbe Distanz**
würde ein *langsamerer* (= längerer) Lauf allein über die Zeit *mehr* Punkte
bringen. Das wäre absurd — man würde fürs Trödeln belohnt.

**Lösung:** ein Tempo-Faktor für Disziplinen mit hinterlegtem Referenztempo:

```
Tempo-Faktor = clamp( (Referenztempo / eigenes Tempo) ^ 1.3 , 0.6 , 2.0 )
```

- Beim Referenztempo ist der Faktor exakt **1.0**. Schneller → Bonus, langsamer → Malus.
- Der Exponent 1.3 (> 1) garantiert: bei fester Distanz ist „schneller" immer ≥
  „langsamer" — das Trödel-Problem ist mathematisch beseitigt.
- **Gedeckelt** auf 0.6–2.0, damit Tippfehler und Weltklasse-Extreme nicht durchschlagen
  und langsame Spieler nicht zu hart bestraft werden.

Referenztempi: Rennen 6:00/km · Rad 25 km/h · E-Bike 30 km/h · Inliner 20 km/h ·
Schwimmen 2:30/100 m. **Kein** Tempo-Faktor bei Gehen, Wandern (höhenmeter-dominiert)
und HIIT.

> Wichtig: Der Tempo-Faktor ist *absolut* (echtes Tempo), der Talk-Test bleibt
> *relativ* (persönliche Anstrengung). Beide zusammen sind fair für Anfänger **und**
> Profis.

---

## 6. Der Schatten des Rings — das dramatische Herz

Das ist die Mechanik, die dem Ganzen Spannung gibt. Der **Schatten** ist ein Maß für
das Nachlassen — für gebrochene Versprechen. Er steigt, wenn man sein wöchentliches
Trainingsversprechen reißt, und er hat echte, spürbare Konsequenzen.

### 6.1 Die Spielwoche
Verbindlich: **Sonntag 00:00 bis Samstag 23:59.** Gilt überall (Schatten, Streak,
Extras-Caps). Nicht die ISO-Montagswoche.

### 6.2 Der Wochenstatus
Jede Woche bekommt automatisch einen Status aus dem Verhältnis *geleistete Einheiten
`n`* zu *versprochenen `P`*:

- **Gehalten** — `n ≥ P` (Versprechen erfüllt)
- **Teilweise** — `1 ≤ n < P` (etwas getan, aber nicht genug)
- **Gebrochen** — `n = 0` (nichts)
- **Pause** — bewusst pausiert (siehe unten)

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
- **Teilweise** → zählt halb: **zweimal Teilweise = einmal Gebrochen** (+1).
- **Gehalten** → Erholung: **2× Gehalten in Folge = −1 Stufe**, **4× Gehalten in
  Folge = zurück auf Klar (0)**.
- **Pause** → **neutral** (weder besser noch schlechter).
- **Sam** (Kapitel 7) → **−1 Stufe**, wirkt *nach* dem Wochenstatus.

### 6.5 Die Konsequenzen — der Schatten frisst deine Boni
Das ist der Clou: Der Schatten schwächt genau die Boni, die man sich erarbeitet hat.

**Klassen-Bonus unter dem Schatten:**

| Schatten | Klasse passt | Klasse passt nicht |
|---|---|---|
| 0 Klar / 1 Erste Flüstern | 1.5 | 1.0 |
| 2 Schatten naht | 1.0 | 1.0 |
| 3 Im Bann | **0.5** | 1.0 |

> Auf Stufe 3 ist deine Spezialität sogar eine **Strafe** (×0.5) — eine passende
> Aktivität ist dort *schlechter* als eine unpassende. Das ist Absicht: Der Spieler
> ist im Bann des Rings, er trägt kaum noch zur Quest bei.

**Streak pausiert komplett:** Sobald der Schatten **≥ 1** ist, gilt der
Führerschaftsbonus (Kapitel 9) = **1.0**. Kein Streak-Bonus im Schatten — auch wenn
man „teilweise" trainiert hat.

### 6.6 Eidbrecher — der Point of no Return
Erreicht der Schatten **Stufe 4**, wird der Spieler zum **Eidbrecher**. Das ist
**terminal für den Akt und NICHT erlösbar** — kein 4×-Gehalten, kein Sam holt einen
zurück. Der Charakter scheidet aus der aktiven Quest-Wertung aus. Erst der nächste Akt
ist ein Neuanfang.

> Der Schatten ist damit die zentrale Motivations-Mechanik: nicht Perfektion wird
> verlangt, aber **Beständigkeit**. Eine schlechte Woche ist verzeihlich. Aufgeben
> hat Konsequenzen.

### 6.7 Wichtige Modellierungs-Entscheidung: „Stand VOR der Woche"
Die Boni einer Einheit nutzen den Schatten- und Streak-**Stand aus den
abgeschlossenen Vorwochen**. Eine starke Woche kann sich also **nicht selbst** aus dem
Schatten heben und dann rückwirkend ihre eigenen Punkte aufwerten. Sauber und fair.

### 6.8 Die Pause (`/pause`)
Mit `/pause` markiert man die laufende Woche als bewusste Auszeit — Urlaub,
Krankheit, Erschöpfung. **Pause unterbricht die Streak nicht** (aber verlängert sie
auch nicht) und ist beim Schatten **neutral**. Das gesunde Ventil gegen Übertraining.

---

## 7. Sam — Hilfe unter Freunden

`/sam` ist die kooperative Rettungsleine, benannt nach Samweis, der Frodo trägt.

- Wer einen **aktiven 3-Wochen-Führerschaftsbonus** hat (Streak ≥ 3, **kein**
  Schatten), kann einem Mitspieler **−1 Schatten-Stufe** schenken.
- **Maximal 1× pro Akt pro Geber.** Setzt sich jeden Akt zurück.
- **Nicht auf Eidbrecher anwendbar** — wer ganz gefallen ist, ist nicht zu retten.

> Das ist Mechanik gewordene Botschaft: Wer selbst stark und beständig ist, kann seine
> Kraft nutzen, um einen strauchelnden Freund aufzufangen. Genau der Geist des Spiels.

---

## 8. Anti-Carry — warum man nur zusammen gewinnt

**Die wichtigste Mechanik fürs Verständnis des ganzen Spiels.** Sie verhindert, dass
ein einzelner Fitness-Freak die Quest im Alleingang löst.

Jede Quest fordert `R` Punkte in einem Stat. Der **Rohbeitrag `r` eines einzelnen
Spielers** wird abgestuft angerechnet — je mehr einer allein beiträgt, desto weniger
zählt jeder weitere Punkt:

```
bis 30% von R      → volle Wertung (1:1)
30% – 50% von R    → halbe Wertung
50% – 90% von R    → Viertel-Wertung
über 90% von R     → harte Obergrenze
```

**Das Ergebnis:** Ein einzelner Spieler kann **maximal 50 % von R** zur Quest
beitragen — egal wie viel er trainiert. **Also braucht jede Quest mindestens zwei
Beitragende.** In der Praxis will man drei, vier, fünf.

Die Kurve ist **monoton und stetig** — mehr Training bringt nie *weniger*, es gibt
keinen Exploit, keine Klippe. Es lohnt sich nur mit abnehmendem Ertrag.

> **Der Merksatz:** Deine Rohpunkte (Charakter, Story) bleiben unangetastet — du warst
> der Held des Marathons. Aber für den *Erfolg der Gruppe* zählt, dass **alle**
> mitziehen. Genau deshalb ist es ein kooperatives Spiel und kein Wettrennen.

**Chronologische Füllung:** Zusätzlich gilt „Gesamt ≤ R", und Überfüllung wird
chronologisch zugeordnet — wer *zuletzt* loggt, verliert den Überhang (zählt dann nur
noch für den Charakter). GM-Beispiel „Sümpfe des Eldends" (R = 1000): A trägt 500 roh
bei, B 300, C 400 — davon werden nur bis R = 1000 angerechnet; ein späterer A-Eintrag
zählt nur noch für die Story.

---

## 9. Der Führerschaftsbonus (Streak) — Belohnung fürs Dranbleiben

Aufeinanderfolgende **Spielwochen mit ≥ 1 Sport-Einheit** bilden eine Streak. Pause
unterbricht nicht (verlängert aber auch nicht); echter Bruch (Gebrochen) setzt zurück.

**Standard (alle außer Hobbits):**

| Streak (Wochen) | Faktor |
|---|---|
| 1–2 | 1.0 |
| 3–5 | 1.15 |
| 6+ | 1.3 |

**Hobbits** (ihre Spezialität — zäh und beständig):

| Streak | Faktor |
|---|---|
| 1 | 1.1 |
| 2 | 1.2 |
| 3 | 1.3 |
| 4 | 1.4 |
| 5+ | 1.5 |

> Erinnerung: Der Streak-Bonus **pausiert vollständig im Schatten** (ab Stufe 1). Man
> muss also *sowohl* beständig sein *als auch* im Klaren bleiben, um ihn zu genießen.
> Das verzahnt Schatten und Streak zu einem einzigen Verhaltensanreiz: Woche für Woche,
> ehrlich, dranbleiben.

---

## 10. Schritte & Lifestyle — die kleinen Dinge (`/extra`, `/breakfast`)

Nicht nur geplantes Training zählt. `/extra` erfasst zwei Alltags-Quellen als
selbst gemeldete Punkte — sie fließen wie Rohpunkte in Quest und Charakter (und
unterliegen dem Anti-Carry).

### 10.1 Schritte → Ausdauer (max 350/Woche)
Man wählt einen **Tag** der laufenden Woche und meldet die **rohe Schrittzahl**.
Schritte werden **pro Tag aufaddiert**, und die Punkte ergeben sich **nicht-linear**
aus dem Tages-Gesamt:

| Schritte/Tag | Punkte |
|---|---|
| < 5.000 | 0 |
| 5.000–7.500 | 10 |
| 7.500–10.000 | 20 |
| 10.000–15.000 | 35 |
| 15.000+ | 50 |

> Nicht-linear heißt: 10.000 + 5.000 Schritte ergeben *nicht* 10+10 Punkte, sondern
> die Punkte für 15.000 Gesamt-Schritte. Man kann über den Tag mehrfach melden.

### 10.2 „Zweites Frühstück" (Lifestyle) → +5 pro Tag (max 35/Woche)
Ein opt-in Ernährungs-/Lebensstil-Ziel. Man legt es einmalig mit **`/breakfast`** fest
(Textbeschreibung + welchem Stat die Punkte gutgeschrieben werden — global pro
Spieler, jederzeit änderbar). Geloggt wird über **`/extra`**: die erfüllten **Tage**
per ➖/➕-Stepper (gedeckelt auf die bereits vergangenen Tage der Woche). Gespeichert
wird der **Delta** zur bisherigen Tageszahl — auch Korrekturen nach unten sind möglich.
`/status` zeigt den Stand als „🍳 Frühstück X/7".

> Charmante Detail-Referenz auf Hobbits, die bekanntlich ein zweites Frühstück
> schätzen — hier als spielerischer Anreiz für gesunde Gewohnheiten.

---

## 11. Heldentaten, Legendentaten & der Levelaufstieg

### 11.1 Heldentaten (`/heldentat`)
Selbst definierte, große Ziele. Drei Kategorien:
- **A** — sportlich messbar (z. B. „ich laufe einen Halbmarathon")
- **B** — persönlich bedeutsam
- **C** — gemeinsam (≥ 2 Spieler)

Jede braucht eine **Beschreibung + einen Plan** (Schritte, Meilensteine,
Trainings-Anpassungen) — das ist Commitment und Selbstkontrolle. Mit `/plan`
schreibt man den Plan einer offenen Tat fort. Der GM markiert sie mit `/htcheck` als
erreicht.

### 11.2 Legendentaten (`/legendentat`)
Etwas Außergewöhnliches — **nur einmal pro Kampagne**. Mechanisch wie eine Heldentat,
aber ohne Kategorie und mit besonderem narrativem Gewicht.

### 11.3 Distanz-Heldentaten — automatisch
Man muss Heldentaten nicht vorher anmelden: Wer eine Distanz erreicht, die die
**Heldentat-Schwelle ihrer Disziplin** knackt (Halbmarathon 21 km, Wandern 25 km eff.,
Schwimmen 1500 m, Rad 30 km …), erreicht die Heldentat automatisch — **sofern der
Schatten < 3** ist. Marathon (42 km), Schwimmen 2500 m usw. sind Distanz-Legendentaten.

> „Im Bann" (Schatten ≥ 3) kann **keine** Distanz-Heldentat erreicht werden — der
> Ring hält einen fest.

### 11.4 Der Levelaufstieg (am Akt-Ende, `/levelup`)
Am Ende eines Akts kann man aufsteigen. **Alle drei Bedingungen** müssen erfüllt sein:
1. Der Akt ist abgeschlossen.
2. Man hat im Akt eine **Heldentat erreicht**.
3. Der Schatten ist beim Akt-Abschluss **Klar (0)** — kein Eidbrecher.

**Belohnung:** **+0.1 permanenter Multiplikator** auf einen frei gewählten Stat (fließt
über den Level-Faktor dauerhaft in alle künftigen Einheiten dieses Stats) plus eine
narrative Ruf-Stufe. Der Spieler löst es selbst mit `/levelup` ein und wählt den Stat.

> Das ist die Klammer über die Akte: Wer beständig bleibt, Großes leistet und dem
> Schatten widersteht, wird **dauerhaft stärker**. Charakterentwicklung, verdient.

---

## 12. Der Wochen-Auftrag — die Sonder-Quest mit Druck

Manche Quests (z. B. „Flucht vor den schwarzen Reitern") verlangen ein **wöchentliches
Mindestmaß pro Spieler**: Jeder Charakter muss *jede* volle Spielwoche z. B. ≥ 200
Ausdauer-Rohpunkte schaffen — zusätzlich zu den normalen Anforderungen.

- Gezählt werden Rohpunkte aus **Training UND Extras** im geforderten Stat.
- **Reißt auch nur ein** nicht-ausgenommener Spieler in einer abgeschlossenen Woche
  sein Minimum, ist die **ganze Quest gescheitert** (`doomed`) — sie schließt nicht als
  Erfolg. Der GM startet sie neu; die alte wird „failed", die Logs behalten ihren
  Charakter-Credit.
- **Ausgenommen:** Pause-Wochen und Eidbrecher. Die laufende Woche zählt noch nicht;
  gewertet wird ab der ersten *vollen* Woche nach Quest-Start.

> Die maximale Kooperations-Prüfung: Hier trägt die Gruppe nur so schnell wie ihr
> langsamstes Mitglied. Niemand darf zurückbleiben — man muss aufeinander achtgeben.

---

## 13. Transparenz & Ausgaben

- **`/status`** (nur für einen selbst sichtbar) — Quest-Fortschritt, eigener Beitrag,
  Aufschlüsselung der Faktoren, Frühstücks- und Wochen-Auftrags-Stand.
- **Das Quest-Dashboard** — in einem eigenen Kanal pflegt der Bot **eine** editierte
  Nachricht pro Quest: Fortschrittsbalken je Stat (nach Anti-Carry), Beiträge je
  Spieler, Wochen-Auftrags-Stand. Sie wird bei jedem Log aktualisiert — kein Chat-Spam.
  Abgeschlossene Quests bleiben als finaler Stand stehen; die nächste beginnt darunter.
  So stehen alle Kapitel chronologisch untereinander und überleben Bot-Neustarts.
- **`/hilfe`** — alle Befehle mit Erklärung.

**Für den GM als Chronist:**
- **`/moment`** — narrative Story-Beats zu einem Charakter festhalten (akt-übergreifende
  Chronik).
- **`/summary`** — kompletter, menschenlesbarer Akt-Bericht als Markdown-Datei
  (Charaktere, Schatten/Streak/Level, Heldentaten mit Plan, Chronik, Wochenverlauf,
  Quest-Beiträge).
- **`/export`** — maschinenlesbare Datenschnittstelle für Obsidian/Dataview: alle
  Trainings einzeln mit voller Faktor-Aufschlüsselung, füllt die Charakterbögen im Vault.

---

## 14. Die Design-Philosophie in einem Absatz 

Jede Zahl in diesem System erzählt dieselbe Geschichte: **Fitness ist ein
gemeinsamer Weg, kein Wettkampf.** Der Anti-Carry zwingt zur Zusammenarbeit. Der
Talk-Test macht Anfänger und Profis gleich. Der Schatten belohnt Beständigkeit statt
Perfektion und verzeiht die schlechte Woche. Sam lässt die Starken die Schwachen
tragen. Die Pause schützt vor Übertraining. Und der Levelaufstieg macht aus all dem
eine echte Heldenreise über Monate. Bilbot rechnet nur — die eigentliche Magie ist,
dass echte Menschen zusammen echten Sport machen und dabei eine Geschichte erleben.

---

*Technische Randnotiz fürs Selbstbewusstsein: Alle abgeleiteten Werte —
Schatten, Streak, Quest-Fortschritt, Level — werden **berechnet, nie gespeichert**.
Gespeichert sind nur die Rohfakten (append-only Logs). Dadurch lässt sich jede Formel
ändern und rückwirkend neu durchrechnen. Die gesamte Rechenlogik ist rein (ohne
Datenbank/Discord) und unit-getestet.*
