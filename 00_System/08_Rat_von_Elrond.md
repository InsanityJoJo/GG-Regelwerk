---
tags: [system, versprechen, schatten, rat-von-elrond, kampagne]
typ: kernmechanik
zweck: Selbst-Verpflichtung statt externe Kontrolle
stand: 2026-12-22 (Akt 20)
---

# Der Rat von Elrond

> *"Mein Schwert", sagte Aragorn.*
> *"Mein Bogen", sagte Legolas.*
> *"Und meine Axt", sagte Gimli.*

Jeder Gefährte gibt, was er zu geben hat. Nicht mehr und nicht weniger. **Was er verspricht, das hält er.** Und wenn er es nicht hält, zieht der Ring an ihm. Sein eigenes Wort wird zur Last.
![[Pasted image 20260530084208.png]]

> **Maßgeblich** ist das Grundregelwerk (`regelwerk/03_Rat_von_Elrond.md`, `07_Schatten.md`).
> Diese Notiz ist die erzählende Fassung für den Vault und folgt ihm.

---

## Der Rat

Zu Beginn jedes Akts tritt jeder Spieler mit `/rat` vor den Rat: Heldenname (beim ersten Mal),
Klasse, Volk und das **Versprechen**. Das geht **einmal pro Akt** und nur, **solange noch kein
Abenteuer läuft**. Wer zu spät kommt, wendet sich an den GM.

Zu Beginn eines neuen Akts zählt noch keine Woche — der GM gibt die Zählung frei (`/akt` →
🔓), ab dann wird das Versprechen gewertet. So steht niemand als wortbrüchig da, der ein paar
Tage später zum Rat erscheint.

---

## Das Versprechen

### Der Kern: drei Zahlen

Bilbot prüft das Versprechen als Satz über **jede einzelne Einheit**:

> *„Ich verspreche **3 Einheiten** pro Woche, jeweils **mindestens 50 Minuten**, mit einer
> **Intensität von mindestens 1,5**.“*

- **Einheiten pro Woche** — wie oft.
- **Minuten je Einheit** — wie lang jede Einheit mindestens dauert (0 = egal).
- **Intensität je Einheit** — wie fordernd sie mindestens ist, 1,0–3,0 (0 = egal).

Eine Einheit **zählt**, wenn sie beide Latten nimmt. Bei verteilten Einheiten wird die
Intensität nach Dauer gewichtet (40 min ×2,0 + 20 min ×1,5 = 1,83). Viele kurze Einheiten
ersetzen keine lange: „3 × 50 Minuten“ ist etwas anderes als „150 Minuten pro Woche“.

### Das Wort der Gefährten: drei Sätze

Dazu schreibt jeder drei Sätze in eigenen Worten. Sie stehen auf seiner Karte im
Gruppen-Dashboard und werden am Rat von Elrond vorgelesen. Bewertet werden sie nicht.

**Teil 1: Was ich gebe (Aktivität)** — so messbar wie möglich:

- *"Ich verspreche, dreimal die Woche zu laufen, davon mindestens einmal über 10 km."*
- *"Ich verspreche zwei harte Krafttrainings pro Woche."*
- *"Ich verspreche zweimal pro Woche mit dem Rad zur Arbeit zu fahren."*

Nicht *"ich versuche fitter zu werden"* sondern *"ich gehe 3× pro Woche laufen"*. Wer es nicht messen kann, kann es nicht halten.

**Teil 2: Was ich aufbringe (Ressource)** — was es mich kostet:

- *"Ich opfere meine Abende dafür."*
- *"Ich stehe eine Stunde früher auf."*
- *"Ich plane meine Woche um die Trainingseinheiten herum."*

**Teil 3: Was es mir bedeutet (Verbindung)** — warum gerade dieses Versprechen:

- *"Ich möchte beweisen, dass ich es kann."*
- *"Ich will der sein, auf den sich andere verlassen können."*
- *"Ich brauche das für mich selbst."*

---

## Das Urteil über die Woche

Die Woche (Montag–Sonntag) bewertet **Bilbot** aus den eingetragenen Einheiten — niemand
muss sich selbst einstufen. Die Ehrlichkeit liegt beim Eintragen: Dauer, Intensität, Klasse
und Volk gibt jeder selbst an.

| Status        | Bedeutung                                                   |
| ------------- | ----------------------------------------------------------- |
| **Gehalten**  | mindestens so viele zählende Einheiten wie versprochen      |
| **Gebrochen** | weniger — auch zwei von drei sind gebrochen                 |
| **Pause**     | `/pause` (max. 2 Wochen am Stück) oder Rast — neutral       |

*Teilweise* (zwei Teilweise = ein Gebrochen) gab es nur in Akt 01; seit Akt 1.5 entfällt es.
Der GM kann eine Woche in begründeten Fällen von Hand festlegen.

Bilbot meldet:

- nach jeder zählenden Einheit: „💪 … arbeitet am Versprechen — 2/3 Einheiten diese Woche.“
- mit der Einheit, die es einlöst: „🤝 … hat das Versprechen für diese Woche gehalten.“
- **Montag 18:00** für die abgelaufene Woche, gesammelt: wer gebrochen hat. Niemand ⇒ Stille.
  Wer pausiert oder rastet, wird nicht aufgerufen.

---

## Der Schatten des Rings

Jede gebrochene Woche zieht eine Stufe tiefer. Es wirkt immer der Stand **vor** der laufenden
Woche — eine starke Woche hebt sich nicht selbst aus dem Schatten.

| Stufe | Name               | Narrative Beschreibung                                               |
| ----- | ------------------ | -------------------------------------------------------------------- |
| 0     | **Klar**           | "Du gehst leicht. Dein Wort ist gehalten."                           |
| 1     | **Erste Flüstern** | "Der Ring beginnt zu flüstern. Eine Nacht voll unruhiger Träume."    |
| 2     | **Schatten naht**  | "Du schläfst schlecht. Die anderen merken, dass du langsamer wirst." |
| 3     | **Im Bann**        | "Du trägst den Ring spürbar. Andere schauen dich an, sagen nichts."  |
| 4     | **Eidbrecher**     | "Dein Schatten geht dir voraus."                                     |

### Mechanische Auswirkungen

| Stufe          | Klasse passt | Klasse passt nicht | Führerschaftsbonus |
| -------------- | ------------ | ------------------ | ------------------ |
| Klar           | ×1,5         | ×1,0               | aktiv              |
| Erste Flüstern | ×1,5         | ×1,0               | pausiert           |
| Schatten naht  | ×1,0         | ×1,0               | pausiert           |
| Im Bann        | ×0,5         | ×0,5               | pausiert           |
| Eidbrecher     | scheidet für den Rest des Akts aus | | —           |

Auf *Im Bann* zählt jede Einheit nur die Hälfte, ob sie zur Klasse passt oder nicht: Wer im
Bann steht, trägt kaum noch zur Quest bei. **Eidbrecher ist im Akt endgültig** — kein
gehaltenes Wort und kein Sam holt zurück; im nächsten Akt beginnt der Held beim Rat neu.

---

## Erlösung: Den Ring zurückdrängen

| Aktion                    | Wirkung                                              |
| ------------------------- | ---------------------------------------------------- |
| 2× ✅ "Gehalten" in Folge | eine Stufe Erholung                                  |
| 4× ✅ in Folge            | zurück zu **Klar**, unabhängig von der vorigen Tiefe |
| Sam                       | eine Stufe Erholung                                  |

Eine gebrochene Woche setzt die Serie zurück. Das ist Frodos Weg: Der Ring belastet, aber Entscheidung und gehaltenes Wort bringen einen weiter.

---

## Die Sam-Mechanik (Beistand der Gefährten)

Wer einen **Führerschaftsbonus von mindestens 3 Wochen** hat und **selbst keinen Schatten**
trägt, darf mit `/sam` einem Gefährten **eine Stufe Schatten abnehmen**.

**Bedingungen:**
- Maximal 1× pro Akt pro Geber
- Nicht auf Eidbrecher
- Schwächt den Helfenden nicht
- Erzählerisch gern mit Geste in der Session: *"[Name] tritt an [Name] heran und nimmt ihm die Last ab."*

Das ist Sam, der Frodo den Berg hinaufträgt. Es ist eine Gefährten-Mechanik und sie macht Stärke zum Geschenk.

---

## Pause und Rast

- **`/pause`** markiert die laufende Woche als Pause: neutral für den Schatten, der
  Führerschaftsbonus reißt nicht (wächst aber auch nicht). Höchstens **2 Wochen am Stück**.
- **`/rast`** setzt den ganzen Akt aus (Verletzung, Leben): ab der laufenden Woche kein
  Schatten mehr, aber auch kein `/training` und `/extra` mehr in diesem Akt. Bisherige Punkte
  und Taten bleiben. Zwei Bestätigungen, öffentlich, nur der GM kann sie zurücknehmen.
  Wiedereinstieg im nächsten Akt per `/rat`.

---

## Anpassung des Versprechens

**Zwischen Akten** darf das Versprechen frei angepasst werden.

**Mitten im Akt** ist eine Anpassung nicht möglich: sonst wird's Beliebigkeit.

Wer systematisch sein Versprechen senkt, hat dazu jedes Recht. Die Mechanik zeigt es ehrlich, ohne zu werten. Realistische Selbsterkenntnis ist mehr wert als ambitioniertes Selbstbild, das nicht hält.

---

## Wichtige Grundsätze

### Was die Mechanik IST

- Ein **Selbst-Commitment-Werkzeug**
- Eine **narrative Übersetzung** für Selbstreflexion
- Ein **Diagnose-Spiel**, das zeigt, wer wie viel von sich kennt
- Ein **Aufstieg-Mechanismus**: Erholung ist immer möglich (außer als Eidbrecher)

### Was die Mechanik NICHT IST

- **Kein Kontrollwerkzeug für den GM**
- **Keine moralische Bewertung von Personen**
- **Kein Druck, mehr zu versprechen, als realistisch ist**
- **Keine Strafe für echte Lebensumstände** (Pause und Rast existieren genau dafür)

---

## GM: Wie wird der Schatten angesprochen

**Im Spiel** Beispiele:

> "Boromirs Hand wandert öfter zum Ring. Er ist langsamer geworden, schweigsamer. Etwas zieht an ihm." → *Stufe 2*

> "Es ist Sam, der diesen Morgen das Lager aufgebrochen hat, während Frodo noch ins Leere blickte." → *Stufe 3*

> "Du gehst dem Pfad nach, aber dein Schatten geht voraus. Du siehst ihn manchmal, im falschen Winkel." → *Stufe 4*

---

## Verbundene Notizen

- [[000_System]]
- [[10_Charakterbogen_Vorlage]]
- [[024_Volk_Hobbits]] *(Hobbits sind besonders ringresistent — ihr Führerschaftsbonus wächst am stärksten)*
