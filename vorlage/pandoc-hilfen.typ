// Hilfsfunktionen, die Pandocs Typst-Ausgabe voraussetzt. build.py importiert sie
// am Anfang von build/inhalt.typ (eingebundene Dateien sehen die Vorlage nicht).
#let horizontalrule = align(center, block(above: 1.2em, below: 1.2em,
  line(length: 40%, stroke: 0.6pt + rgb("#9a7425"))))

// Szene mit den Beispielhelden (siehe regel-ids.lua): eigener Kasten, damit man Beispiel
// und Regel auf einen Blick unterscheidet.
#let lagerfeuer(inhalt) = block(breakable: false,
  width: 100%, above: 1.3em, below: 1.5em, inset: (x: 12pt, y: 10pt), radius: 4pt,
  fill: rgb("#fbf7ec"), stroke: 0.7pt + rgb("#b5562b"),
)[
  #set par(justify: false, spacing: 0.75em)
  #set text(size: 10pt)
  #block(sticky: true, below: 0.8em,
    text(font: "Cinzel", size: 9.5pt, weight: "bold", fill: rgb("#b5562b"), tracking: 1pt)[Am Lagerfeuer])
  #inhalt
]

// Heldenbild am Rand, der Text läuft daneben (siehe regel-ids.lua). Unterschrift = Heldenname.
#let heldenbild(datei, name, links: false, inhalt) = {
  let bild = align(center)[
    #block(radius: 4pt, clip: true, stroke: 0.7pt + rgb("#9a7425"), image(datei, width: 100%, alt: name))
    #v(-0.5em)
    #text(font: "Cinzel", size: 9pt, weight: "bold", fill: rgb("#9a7425"), tracking: 0.5pt, name)
  ]
  if links { grid(columns: (4.4cm, 1fr), column-gutter: 0.6cm, bild, inhalt) }
  else { grid(columns: (1fr, 4.4cm), column-gutter: 0.6cm, inhalt, bild) }
}
