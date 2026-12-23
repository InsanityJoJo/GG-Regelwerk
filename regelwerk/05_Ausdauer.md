# Ausdauer: Strecken und Tempo

> Die Straße gleitet fort und fort, weg von der Tür, wo sie begann.

## Disziplinen

### Die Ausdauer-Disziplinen `DI-01`

Hat deine Einheit einen Ausdauer-Anteil, wählst du die **Disziplin**. Sie bestimmt, was
abgefragt wird und welche Tabelle gilt:

<!-- tabelle:disziplinen BEGIN · erzeugt aus bilbot (tools/regelwerk_tabellen.py), nicht von Hand ändern -->

| Disziplin | Eingabe | effektive Distanz | Tempo-Bonus |
|---|---|---|---|
| Gehen | km | 1:1 | keiner |
| Wandern | km + Höhenmeter | km + Höhenmeter ÷ 100 | keiner |
| Rennen | km | 1:1 | ab 6:00 min/km |
| Rad | km + Höhenmeter | km ÷ 2 + Höhenmeter ÷ 100 | ab 25 km/h |
| E-Bike | km + Höhenmeter | km ÷ 3 + Höhenmeter ÷ 100 | ab 30 km/h |
| Inliner | km + Höhenmeter | km ÷ 2 + Höhenmeter ÷ 100 | ab 20 km/h |
| Schwimmen | Meter | 1:1 | ab 2:30 min/100 m |
| Reiten | km | 1:1 | keiner |
| HIIT | keine Strecke | fester Faktor ×2,0 | keiner |
| Ausdauer ohne Distanz | keine Strecke | fester Faktor ×1,5 | keiner |

<!-- tabelle:disziplinen END -->

- **Gehen** ist der bewusste Spaziergang in der Ebene. Nicht zusätzlich als Schritte melden.
- **Wandern** sind Touren mit Höhenmetern oder Gelände.
- **Reiten**: Das Tempo ist Sache des Pferdes, den Anstieg leistet es auch. Deshalb gibt es weder
  Tempo-Bonus noch Höhenmeter. Die Tabelle ist ein Startwert und wird nach den ersten
  Ausritten justiert.

### Effektive Distanz `DI-02`

Damit eine Radtour und ein Lauf vergleichbar sind, rechnet Bilbot manche Strecken auf eine
**effektive Distanz** um:

- Rad und Inliner zählen die **Hälfte**, E-Bike ein **Drittel** der Strecke.
- Bei Wandern, Rad, E-Bike und Inliner kommen **Höhenmeter** dazu: **100 Höhenmeter = 1 km**.

Beispiel: 30 km Rad mit 300 Höhenmetern sind 30 ÷ 2 + 3 = **18 effektive km**.
Schwimmen gibst du in **Metern** ein.

## Boni

### Distanz-Bonus `DI-03`

Lange Strecken in einem Stück werden belohnt. Der Faktor gilt auf die effektive Distanz,
eine Schwelle zählt ab ihrem Wert („ab 10 km“ heißt: 10 km reichen).

<!-- tabelle:distanzboni BEGIN · erzeugt aus bilbot (tools/regelwerk_tabellen.py), nicht von Hand ändern -->

| Disziplin | ab … → Faktor |
|---|---|
| **Gehen** | 6&nbsp;km&nbsp;→&nbsp;×1,1 · 12&nbsp;km&nbsp;→&nbsp;×1,2 |
| **Wandern** | 12&nbsp;km eff.&nbsp;→&nbsp;×1,2 · 25&nbsp;km eff.&nbsp;→&nbsp;×1,5 · 32&nbsp;km eff.&nbsp;→&nbsp;×1,8 · 45&nbsp;km eff.&nbsp;→&nbsp;×2,0 |
| **Rennen** | 3&nbsp;km&nbsp;→&nbsp;×1,1 · 5&nbsp;km&nbsp;→&nbsp;×1,2 · 10&nbsp;km&nbsp;→&nbsp;×1,3 · 15&nbsp;km&nbsp;→&nbsp;×1,4 · 21&nbsp;km&nbsp;→&nbsp;×1,5 · 25&nbsp;km&nbsp;→&nbsp;×1,6 · 30&nbsp;km&nbsp;→&nbsp;×1,7 · 35&nbsp;km&nbsp;→&nbsp;×1,8 · 40&nbsp;km&nbsp;→&nbsp;×1,9 · 42&nbsp;km&nbsp;→&nbsp;×2,0 |
| **Rad** | 10&nbsp;km eff.&nbsp;→&nbsp;×1,2 · 15&nbsp;km eff.&nbsp;→&nbsp;×1,5 · 21&nbsp;km eff.&nbsp;→&nbsp;×1,8 · 40&nbsp;km eff.&nbsp;→&nbsp;×2,0 |
| **E-Bike** | 10&nbsp;km eff.&nbsp;→&nbsp;×1,2 · 15&nbsp;km eff.&nbsp;→&nbsp;×1,5 · 21&nbsp;km eff.&nbsp;→&nbsp;×1,8 · 40&nbsp;km eff.&nbsp;→&nbsp;×2,0 |
| **Inliner** | 10&nbsp;km eff.&nbsp;→&nbsp;×1,2 · 15&nbsp;km eff.&nbsp;→&nbsp;×1,5 · 21&nbsp;km eff.&nbsp;→&nbsp;×1,8 · 40&nbsp;km eff.&nbsp;→&nbsp;×2,0 |
| **Schwimmen** | 401&nbsp;m&nbsp;→&nbsp;×1,2 · 801&nbsp;m&nbsp;→&nbsp;×1,3 · 1500&nbsp;m&nbsp;→&nbsp;×1,5 · 2000&nbsp;m&nbsp;→&nbsp;×1,8 · 2500&nbsp;m&nbsp;→&nbsp;×2,0 |
| **Reiten** | 6&nbsp;km&nbsp;→&nbsp;×1,1 · 12&nbsp;km&nbsp;→&nbsp;×1,2 · 18&nbsp;km&nbsp;→&nbsp;×1,4 · 30&nbsp;km&nbsp;→&nbsp;×1,7 · 45&nbsp;km&nbsp;→&nbsp;×2,0 |

<!-- tabelle:distanzboni END -->

Schwimmen folgt dem Deutschen Schwimmabzeichen (ü30). `/distanzen` zeigt alle Tabellen auch
im Discord.

> **Am Lagerfeuer**
>
> **Rollender Donner:** „30 Kilometer! 300 Höhenmeter! Der Berg erzitterte!“
>
> Das sind 18 effektive Kilometer, also ×1,5. Ab 21 gäbe es ×1,8. Es fehlen drei effektive
> Kilometer: 6 km auf dem Rad oder 300 Höhenmeter.
>
> **Rollender Donner:** „Der Donner dreht noch eine Runde.“

### HIIT und Ausdauer ohne Strecke `DI-04`

Manche Ausdauer-Einheiten haben keine sinnvolle Strecke:

- **HIIT** (hochintensives Intervalltraining): Die Dauer zählt **doppelt** (×2,0).
- **Ausdauer ohne Distanz:** Ergometer, Laufband, Hula-Hoop, Trampolin, Zirkel.
  Dafür gibt es den festen Bonus **×1,5**.

### Tempo-Bonus `DI-05`

Ohne Ausgleich brächte ein langsamer Lauf über dieselbe Strecke mehr Punkte als ein
schneller, nur weil er länger dauert. Deshalb gibt es bei Rennen, Rad, E-Bike, Inliner und
Schwimmen einen **Tempo-Bonus**, sobald du schneller bist als das Referenztempo aus der
Tabelle bei [DI-01](#DI-01):

> **Tempo-Faktor = (Referenztempo ÷ dein Tempo) hoch Exponent**, begrenzt auf den
> Bereich unten

<!-- tabelle:tempo BEGIN · erzeugt aus bilbot (tools/regelwerk_tabellen.py), nicht von Hand ändern -->

| Größe | Wert |
|---|---|
| Exponent | 1,3 |
| kleinster Faktor (kein Malus) | ×1,0 |
| größter Faktor | ×2,0 |

<!-- tabelle:tempo END -->

Der Tempo-Faktor ist **nur ein Bonus, nie eine Strafe**: wer langsamer ist, bekommt ×1,0.
Die persönliche Anstrengung erfasst ohnehin die Intensität.

> **Am Lagerfeuer**
>
> **X_X_Shadow_Sniper_X_x** läuft 10 km in 50 Minuten, also 5:00 min/km. Sein Tempo-Faktor
> ist ×1,27, und der Lauf aus Kapitel 4 bringt ihm 355 Punkte. Hätte er sich bei gleicher
> Intensität 60 Minuten Zeit gelassen, wären es 336.
>
> **X_X_Shadow_Sniper_X_x:** „speedrun meta bestätigt“

### Vergleich mit dir selbst `DI-06`

Nach jeder Einheit mit Strecke ordnet Bilbot dein Tempo in **deine eigene** bisherige
Leistung in derselben Disziplin ein, etwa als neue Bestleistung oder als 1:23 min/km
schneller als dein Schnitt aus 12 Einheiten. Verglichen wird mit ähnlich langen Strecken (bis zum
Anderthalbfachen kürzer oder länger), damit ein langer Lauf nicht gegen kurze Sprints
verliert. Es gibt **keinen Vergleich mit den anderen**: Jeder läuft sein eigenes Rennen.

### Strecken lösen keine Heldentat aus `DI-07`

Eine große Strecke bringt ihren Distanz-Bonus, aber **keine** Heldentat. Heldentaten wählt
ihr selbst (Kapitel 10). Heldentaten, die früher automatisch für Strecken vergeben wurden,
bleiben euch erhalten.
