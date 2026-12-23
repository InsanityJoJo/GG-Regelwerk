# Großerlacher Gefährten: Grundregelwerk

Regeln für *Großerlacher Gefährten*, ein kollaboratives Fitness-Rollenspiel. Die erste Reise führt
durch Mittelerde, weitere Welten folgen.
Reale Trainingseinheiten bringen Punkte, die Punkte tragen die Gemeinschaft durch ihre
Abenteuer. Dieses Repo erklärt das ganze Spiel: die Idee, das Erschaffen des Helden und alle
Regeln. Gerechnet wird vom Discord-Bot **Bilbot**.

**📖 Das PDF:** [`Grundregelwerk.pdf`](Grundregelwerk.pdf) hier im Repo (Version siehe
`VERSION`), zusätzlich bei jedem Push frisch gebaut unter
[Releases → „aktuell“](../../releases/tag/aktuell).

## Aufbau

| Pfad | Inhalt |
|---|---|
| `regelwerk/` | die Kapitel als Markdown — der Spielertext, auch direkt hier auf GitHub lesbar |
| `00_System/`, `10_Definitionen/` | Quellmaterial des GM (System-Überblick, Rat von Elrond, Taten, Klassen, Völker) — erzählende Fassung fürs Obsidian-Vault, Stand Akt 20; **nicht** Teil des PDFs. Bei Widerspruch gilt `regelwerk/` |
| `Grundregelwerk.pdf` | das fertige PDF, von `build.py` erzeugt und mit committet |
| `bilder/` | Karten, Wappen, Illustrationen (aus Obsidian o. Ä.) |
| `bilder/wappen/` | Wappen der Gefährten: `original_*.png` (Quelle), daraus freigestellt `banner`, `schild`, `rund`, `siegel(_klein)` — neu erzeugen mit `werkzeuge/wappen_freistellen.py` (braucht Pillow) |
| `bilder/Titelblatt/` | Titelblatt: `Layer_1` Hintergrund, `Layer_2` Gruppen, `Layer_3` Schrift und Wappen; `Entwuerfe/` alle Varianten, `titelblatt.jpg` das gewählte. Neu erzeugen mit `werkzeuge/titelblatt_bauen.py` (braucht Pillow und numpy) |
| `BRUECKE.md` | jede Regel → Code-Dateien und Tests im Bot |
| `vorlage/` | Layout des PDFs (Typst), Schriften, Pandoc-Filter |
| `<!-- seitenumbruch -->` | im Markdown auf eigener Zeile: im PDF beginnt eine neue Seite |
| `build.py` | baut `build/Grundregelwerk.pdf` und `build/seiten.md` (Regel → Seite) |
| `pruefen.py` | prüft, ob Regelwerk und Brücke zusammenpassen |

## Regeln schreiben

**Jede Regel ist eine Überschrift (`###`) mit fester Kennung am Ende:**

```markdown
### Der Überhang fließt zurück `SQ-04`
```

Die Kennung ändert sich nie, auch wenn die Regel umzieht oder umformuliert wird — sie ist
der Anker für Verweise, die Brücke und den Regel-Index im PDF. Neue Regeln bekommen die
nächste freie Nummer im Kürzel des Kapitels; gestrichene Nummern werden nicht neu vergeben.
Auf eine Regel verweisen: `[SQ-04](#SQ-04)`.

**Zahlentabellen nicht von Hand ändern.** Blöcke zwischen

```markdown
<!-- tabelle:streak BEGIN · … -->
<!-- tabelle:streak END -->
```

erzeugt der Bot aus seinem Rechenkern (`bilbot/tools/regelwerk_tabellen.py`). Erzählender
Text gehört dem GM, Zahlen kommen aus dem Code.

**Bilder** liegen in `bilder/` und werden relativ eingebunden: `![Karte](../bilder/karte.png)`.
**Heldenbilder** stehen am Rand, der Text läuft daneben: `<img src="../bilder/helden/Wolke.jpg" align="right" width="180" alt="Wolke">`
in einer eigenen Zeile, dann der Text, dann `<!-- bild-ende -->`. Der `alt`-Text wird zur Bildunterschrift.
Die Originale liegen in `bilder/SpielerCharackter/`, die Ausschnitte erzeugt `werkzeuge/heldenbilder.py`.

**Erzähltext** als Zitat (`> …`) erscheint im PDF als abgesetzter Kasten.

## Stil und Beispielhelden

**Keine Gedankenstriche, keine Semikolons** in `regelwerk/`. Stattdessen Doppelpunkt, Komma,
Klammer oder ein neuer Satz. `pruefen.py` meldet Verstöße.

Vier Beispielhelden erklären die Regeln in kurzen Szenen, meist nur einer oder zwei auf einmal.
Eine Szene ist ein Zitat, dessen erster Absatz `**Am Lagerfeuer**` lautet, im PDF wird daraus
ein eigener Kasten.

| Held | Volk, Klasse | Versprechen | Ton |
|---|---|---|---|
| Gloina | Zwergin, Kriegerin | 3 × 60 min, 2,0 | wortkarg, trocken, Eisen |
| x_X_Shadow_Sniper_X_x | Elb, Waldläufer | 6 × 60 min, 2,5 (viel zu viel) | Gamer-Slang, alles klein, überschätzt sich |
| Margit Müller | Hobbit, Jägerin | 2 × 45 min, 1,5 | Boomer: herzlich, einzelne Wörter GROSS, unterschreibt mit „GaLiGrü, Margit“, ab und zu „Live, Laugh, Love“ |
| Rollender Donner | Mensch, Reiter | 3 × 90 min, 1,5 | pathetisch, spricht von sich als „der Donner“ |

Punkte in den Szenen werden nicht geschätzt: Sie stammen aus
`bilbot/tools/regelwerk_tabellen.py` (`BEISPIELE`), `bilbot/test_regelwerk.py` prüft sie.

## Lokal bauen

```bash
python -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python pruefen.py                  # Zusammenhalt
.venv/bin/python pruefen.py --code ../bilbot # + gibt es die Code-Stellen noch?
.venv/bin/python build.py                    # → build/ + Grundregelwerk.pdf (committen!)
```

Pandoc und Typst kommen als Python-Pakete mit; sonst ist nichts zu installieren.

## Mit Obsidian synchronisieren

Den Repo-Ordner als Vault öffnen (oder in einen bestehenden legen) und das Plugin
**Obsidian Git** einrichten. Bilder per Drag & Drop in `bilder/` ablegen; in den
Obsidian-Einstellungen unter *Dateien & Links* „Markdown-Links“ statt Wikilinks wählen, damit
Links auch auf GitHub und im PDF funktionieren.

## Schriften

Überschriften: *Cinzel* (SIL Open Font License, `vorlage/schriften/OFL-Cinzel.txt`).
Fließtext: *Libertinus Serif* (in Typst enthalten).
