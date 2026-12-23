// Hilfsfunktionen, die Pandocs Typst-Ausgabe voraussetzt. build.py importiert sie
// am Anfang von build/inhalt.typ (eingebundene Dateien sehen die Vorlage nicht).
#let horizontalrule = align(center, block(above: 1.2em, below: 1.2em,
  line(length: 40%, stroke: 0.6pt + rgb("#9a7425"))))

// Szene mit den Beispielhelden (siehe regel-ids.lua): eigener Kasten, damit man Beispiel
// und Regel auf einen Blick unterscheidet.
#let lagerfeuer(inhalt) = block(
  width: 100%, above: 1.3em, below: 1.5em, inset: (x: 12pt, y: 10pt), radius: 4pt,
  fill: rgb("#fbf7ec"), stroke: 0.7pt + rgb("#b5562b"),
)[
  #set par(justify: false, spacing: 0.75em)
  #set text(size: 10pt)
  #block(sticky: true, below: 0.8em,
    text(font: "Cinzel", size: 9.5pt, weight: "bold", fill: rgb("#b5562b"), tracking: 1pt)[Am Lagerfeuer])
  #inhalt
]
