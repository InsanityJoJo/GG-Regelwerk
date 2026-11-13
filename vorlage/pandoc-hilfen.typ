// Hilfsfunktionen, die Pandocs Typst-Ausgabe voraussetzt. build.py importiert sie
// am Anfang von build/inhalt.typ (eingebundene Dateien sehen die Vorlage nicht).
#let horizontalrule = align(center, block(above: 1.2em, below: 1.2em,
  line(length: 40%, stroke: 0.6pt + rgb("#9a7425"))))
