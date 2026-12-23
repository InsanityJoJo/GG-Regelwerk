# Training und Punkte

> Ein Schritt ist ein Schritt. Aber hundert Schritte im Regen, wenn man lieber im Bett
> geblieben wäre: Die zählen doppelt. Zumindest fühlt es sich so an.

## Was als Training zählt

### Die Sport-Einheit `PU-01`

Mit `/training` trägst du eine **Sport-Einheit** ein. Sie muss **mindestens 10 Minuten**
dauern und dich spürbar fordern. Bewegung darunter (der Weg zum Bäcker, ein kurzer
Spaziergang) ist eine *Aktivität* und zählt über die Schritte (siehe [EX-01](#EX-01)).

### So läuft die Eingabe

1. **Verteilung:** auf welche Werte zahlt die Einheit ein? (z. B. Kraft 2 · Ausdauer 1)
2. **Intensität:** je Wert eine Frage (Kraft: Wiederholungen in Reserve, Ausdauer:
   Talk-Test, Kontrolle: Konzentration).
3. **Passt es zu Klasse und Volk?** zwei Ja/Nein-Fragen für die ganze Einheit.
4. **Disziplin:** bei Ausdauer-Anteil: Laufen, Rad, Schwimmen … (Kapitel 5).
5. **Details:** Dauer, ggf. Strecke und Höhenmeter, und eine **Notiz** als kleines
   Trainingstagebuch.

## Die Punkte

### Die Grundformel `PU-02`

Die Punkte einer Einheit ergeben sich aus ihrer Dauer und einer Reihe von Faktoren, die
alle **miteinander multipliziert** werden:

> **Punkte = Minuten × Intensität × Klasse × Volk × Führerschaft × Aufstieg × Distanz × Tempo**

| Faktor | Woher | Regel |
|---|---|---|
| Intensität | wie hart es war, ×1,0 bis ×3,0 | [PU-04](#PU-04) |
| Klasse | ×1,5, wenn die Einheit zur Klasse passt | [CH-04](#CH-04), [SC-03](#SC-03) |
| Volk | ×1,2, wenn sie zum Volk passt (nicht Hobbits) | [CH-06](#CH-06) |
| Führerschaft | Wochen am Stück mit Training | [FU-01](#FU-01) |
| Aufstieg | +0,1 je Aufstieg in diesem Wert | [LV-02](#LV-02) |
| Distanz | lange Strecken in Ausdauer | [DI-03](#DI-03) |
| Tempo | schneller als das Referenztempo | [DI-05](#DI-05) |

Die Reihenfolge spielt keine Rolle. Ein Faktor, der nicht zutrifft, ist ×1,0.

### Vier Einheiten, vier Rechnungen

So sieht die Formel in der Praxis aus. Alle vier Helden trainieren seit fünf Wochen ohne
Lücke, niemand steht im Schatten:

<!-- tabelle:beispiel_einheiten BEGIN · erzeugt aus bilbot (tools/regelwerk_tabellen.py), nicht von Hand ändern -->

| Held | Einheit | Minuten und Faktoren | Punkte |
|---|---|---|---|
| **Gloina** | 60 min Krafttraining, RIR 2 | 60 min · Intensität&nbsp;×2,0 · Klasse&nbsp;×1,5 · Volk&nbsp;×1,2 · Führerschaft&nbsp;×1,15 | **248** |
| **x_X_Shadow_Sniper_X_x** | 10 km Lauf in 50 min, nur einzelne Worte | 50 min · Intensität&nbsp;×2,5 · Klasse&nbsp;×1,5 · Führerschaft&nbsp;×1,15 · Distanz&nbsp;×1,3 · Tempo&nbsp;×1,27 | **355** |
| **Martina Müller** | 45 min Yoga, Konzentration 1,5 | 45 min · Intensität&nbsp;×1,5 · Klasse&nbsp;×1,5 · Führerschaft&nbsp;×1,5 | **152** |
| **Rollender Donner** | 40 km Rad mit 300 Höhenmetern im Verein, 100 min | 100 min · Intensität&nbsp;×1,5 · Klasse&nbsp;×1,5 · Volk&nbsp;×1,2 · Führerschaft&nbsp;×1,15 · Distanz&nbsp;×1,8 | **559** |

<!-- tabelle:beispiel_einheiten END -->

> **Am Lagerfeuer**
>
> **x_X_Shadow_Sniper_X_x:** „bin 10 km gerannt und der typ auf dem FAHRRAD kriegt mehr???“
>
> **Rollender Donner:** „Der Donner rollte doppelt so lange, kleiner Bruder. Und er rollte
> nicht allein.“
>
> **Martina Müller:** „Ich finde meine Punkte sehr schön. Gruß, Martina Müller“

### Eine Einheit, mehrere Werte `PU-03`

Eine Einheit kann auf mehrere Werte einzahlen. Die **Dauer wird im Verhältnis aufgeteilt**:
Kraft 2 · Ausdauer 1 über 60 Minuten ergibt 40 Minuten Kraft und 20 Minuten Ausdauer. Jeder
Anteil hat seine **eigene Intensität**. Strecke und Distanz-Bonus gehören zum
Ausdauer-Anteil. Klasse, Volk, Führerschaft und Schatten gelten für die ganze Einheit. Für
Versprechen und Führerschaft bleibt es **eine** Einheit.

> **Am Lagerfeuer**
>
> **Gloina** war beim Zirkeltraining. 60 Minuten, Kraft 2 und Ausdauer 1. Das sind 40 Minuten
> Kraft mit Intensität 2,0 und 20 Minuten Ausdauer mit 1,5.
>
> Punkte gibt es für beide Anteile. Für ihr Versprechen (Intensität 2,0) reicht es nicht:
> Im Schnitt kommt die Einheit auf 1,83.
>
> **Gloina:** „Zu viel Gehopse. Zu wenig Eisen.“

### Intensität `PU-04`

Die Intensität fragt Bilbot je Wert unterschiedlich ab, jeweils mit dem Maß, das man
ehrlich beantworten kann:

<!-- tabelle:intensitaet BEGIN · erzeugt aus bilbot (tools/regelwerk_tabellen.py), nicht von Hand ändern -->

| Faktor | Ausdauer: Talk-Test | Kraft: Reps in Reserve | Kontrolle: Konzentration & Spannung |
|---|---|---|---|
| ×1,0 | Ganze Sätze, mühelos | RIR ≥ 4 (locker) | 1,0 |
| ×1,5 | Ganze Sätze, aber spürbar | RIR 3 | 1,5 |
| ×2,0 | Kurze Sätze, außer Atem | RIR 2 | 2,0 |
| ×2,5 | Nur einzelne Worte | RIR 1 | 2,5 |
| ×3,0 | Kein Sprechen mehr | RIR 0 (Muskelversagen) | 3,0 |

<!-- tabelle:intensitaet END -->

Bei **Kontrolle** gibt es bewusst keine Beschreibung je Stufe. Die Frage lautet: *Wie viel
Konzentration und Körperspannung war notwendig, um die Übung sauber auszuführen?*

### Der Talk-Test hat das letzte Wort `PU-05`

Fühlt sich eine Ausdauer-Einheit härter an, als der Talk-Test sagt, gilt der **Talk-Test**.
Er ist das ehrlichere Maß, und er passt sich deiner Fitness an: Was für den einen locker ist,
ist für die andere Schwerstarbeit, und beides wird gleich gewertet.

> **Am Lagerfeuer**
>
> **x_X_Shadow_Sniper_X_x:** „lauf war komplett am limit, trag 3,0 ein“
>
> **Martina Müller:** „Aber du hast uns doch die GANZE Zeit am Telefon von deinem neuen
> Computer erzählt. Gruß, Martina Müller“
>
> Wer ganze Sätze spricht, ist höchstens bei ×1,5. Der Talk-Test gewinnt, auch gegen das
> Ego.

### Rohpunkte und Abenteuer-Punkte `PU-06`

Bilbot unterscheidet zwei Arten von Punkten:

- **Rohpunkte:** alles, was du geleistet hast. Sie gehören **deinem Helden**: wer den
  Marathon lief, bleibt der Held dieser Geschichte.
- **Angerechnete Punkte:** der Teil davon, der das **Abenteuer** voranbringt. Hier greift
  die Grenze, damit niemand allein eine Quest trägt (siehe [AC-01](#AC-01)).

Nach jeder Einheit siehst du beides: erzielte Punkte und davon angerechnet.
