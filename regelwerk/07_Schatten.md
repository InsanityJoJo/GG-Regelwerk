# Der Schatten des Rings

> Der Ring will gefunden werden. Und er findet am leichtesten die, die ihr Wort
> vergessen haben.

## Gehalten oder gebrochen

### Das Urteil über die Woche `SC-01`

Am Ende jeder Spielwoche wird dein Versprechen bewertet:

- **Gehalten** — du hast mindestens so viele zählende Einheiten geschafft, wie du
  versprochen hast ([VS-03](#VS-03)).
- **Gebrochen** — weniger. Auch zwei von drei sind gebrochen.
- **Pause** — die Woche zählt nicht ([PA-01](#PA-01)).

Bis Akt 01 gab es dazwischen *Teilweise* (trainiert, aber unter dem Versprechen); zwei
solche Wochen zählten wie eine gebrochene. Seit dem Zwischenakt 1.5 entfällt dieser Zwischenschritt.
Der GM kann eine Woche in begründeten Fällen von Hand festlegen.

### Schatten wirkt ab der Folgewoche `SC-02`

Schatten-Stufe und Führerschaftsbonus, die auf deine Punkte wirken, sind immer der Stand
**vor** der laufenden Woche. Eine starke Woche kann sich nicht selbst aus dem Schatten
holen und ihre eigenen Punkte aufwerten — sie wirkt ab der nächsten. Deshalb zählt auch die
erste Woche nach der Freigabe ([GR-03](#GR-03)) schon voll.

## Die Stufen

### Fünf Stufen der Dunkelheit `SC-03`

Jede gebrochene Woche zieht dich **eine Stufe** tiefer. Mit jeder Stufe verlierst du mehr
von dem, was dich stark macht:

<!-- tabelle:schattenstufen BEGIN · erzeugt aus bilbot (tools/regelwerk_tabellen.py) — nicht von Hand ändern -->

| Stufe | Name | Klassen-Faktor (passt) | Klassen-Faktor (passt nicht) | Führerschaftsbonus |
|---|---|---|---|---|
| 0 | Klar | ×1,5 | ×1,0 | aktiv |
| 1 | Erste Flüstern | ×1,5 | ×1,0 | pausiert |
| 2 | Schatten naht | ×1,0 | ×1,0 | pausiert |
| 3 | Im Bann | ×0,5 | ×1,0 | pausiert |
| 4 | Eidbrecher | — (scheidet aus) | — (scheidet aus) | — |

<!-- tabelle:schattenstufen END -->

Wie es sich anfühlt:

- **Klar** — Du gehst leicht. Dein Wort ist gehalten.
- **Erste Flüstern** — Der Ring beginnt zu flüstern. Eine Nacht voll unruhiger Träume.
- **Schatten naht** — Du schläfst schlecht. Die anderen merken, dass du langsamer wirst.
- **Im Bann** — Du trägst den Ring spürbar. Die anderen schauen dich an und sagen nichts.
- **Eidbrecher** — Dein Schatten geht dir voraus.

Auf *Im Bann* ist eine Aktivität, die **nicht** zu deiner Klasse passt, mehr wert als eine
passende. Das ist gewollt: wer im Bann steht, trägt wenig zur Quest bei.

### Der Weg zurück ins Licht `SC-04`

- **Zwei gehaltene Wochen am Stück** heben dich **eine Stufe** hinauf.
- **Vier gehaltene Wochen am Stück** machen dich wieder **Klar** — egal, wie tief du warst.
- Eine gebrochene Woche setzt die Serie zurück.
- Ein Gefährte kann dir mit Sams Hilfe eine Stufe abnehmen ([SA-01](#SA-01)).

![Wie sich der Schatten über zwölf Wochen entwickelt — gerechnet vom Bot. Ein einzelner Ausrutscher ist nach zwei gehaltenen Wochen vergessen; wer dauerhaft nur jede zweite Woche hält, wird nach acht Wochen Eidbrecher.](../bilder/schatten_verlauf.svg)

### Eidbrecher `SC-05`

Wer **Stufe 4** erreicht, ist **Eidbrecher**. Für den Rest des Akts trägt er nichts mehr
bei, und nichts holt ihn zurück — weder gehaltene Wochen noch Sam. Im nächsten Akt beginnt
er beim Rat von Elrond neu.

## Führerschaft

### Der Führerschaftsbonus `FU-01`

Wer **Woche für Woche** trainiert, führt die Gemeinschaft an. Jede Spielwoche mit
**mindestens einer Einheit** verlängert die Serie; der Bonus wächst mit ihrer Länge:

<!-- tabelle:streak BEGIN · erzeugt aus bilbot (tools/regelwerk_tabellen.py) — nicht von Hand ändern -->

| Wochen am Stück | alle Völker | Hobbits |
|---|---|---|
| 0 | ×1,0 | ×1,0 |
| 1 | ×1,0 | ×1,1 |
| 2 | ×1,0 | ×1,2 |
| 3 | ×1,15 | ×1,3 |
| 4 | ×1,15 | ×1,4 |
| 5 | ×1,15 | ×1,5 |
| 6+ | ×1,3 | ×1,5 |

<!-- tabelle:streak END -->

Für die Serie zählt jede Einheit, nicht das gehaltene Versprechen — auch eine gebrochene
Woche mit zwei Einheiten verlängert sie. Eine Woche **ohne** Einheit beendet sie, die
nächste beginnt bei 1. **Pausen** unterbrechen die Serie nicht, verlängern sie aber auch
nicht.

### Im Schatten ruht die Führung `FU-02`

Ab **Stufe 1** ist der Führerschaftsbonus ausgesetzt (×1,0). Die Serie läuft im Hintergrund
weiter und wirkt wieder, sobald du Klar bist.

## Rasten

### Pause `PA-01`

Mit `/pause` markierst du die **laufende Woche** als Pause: kein Schatten, kein Urteil, kein
Wochen-Auftrag, und deine Serie bleibt stehen. Höchstens **zwei Wochen am Stück**; für
mehr brauchst du den GM oder die Rast. Die Pause ist öffentlich — damit niemand eine
fehlende Einheit für Nachlässigkeit hält.

### Rast `PA-02`

Wenn es länger nicht geht — Verletzung, Krankheit, das Leben —, kannst du mit `/rast`
**den Rest des Akts aussetzen**. Ab der laufenden Woche sammelst du keinen Schatten mehr,
dafür kannst du in diesem Akt **nichts mehr eintragen**. Deine bisherigen Punkte, Taten und
Momente bleiben. Schatten aus den Wochen davor bleibt stehen.

Die Rast braucht **zwei Bestätigungen** und lässt sich von dir im laufenden Akt nicht
zurücknehmen (nur vom GM). Im **nächsten Akt** steigst du beim Rat von Elrond wieder ein.

## Sam

### Sam trägt dich ein Stück `SA-01`

> „Ich kann ihn nicht für Euch tragen, aber ich kann Euch tragen.“

Mit `/sam` nimmst du einem Gefährten **eine Schatten-Stufe** ab. Dafür musst du selbst
**Klar** sein und einen Führerschaftsbonus von **mindestens drei Wochen** haben. Jeder kann
das **einmal pro Akt**. Einem Eidbrecher kann auch Sam nicht mehr helfen.
