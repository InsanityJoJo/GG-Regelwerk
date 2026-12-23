// Grundregelwerk „Großerlacher Gefährten" — Layout.
// Der Inhalt kommt aus regelwerk/*.md (Pandoc → build/inhalt.typ, siehe build.py).
// Hier steht nur das Aussehen: Schriften, Farben, Titelseite, Regel-Etiketten, Index.

#let stand = sys.inputs.at("stand", default: "Entwurf")

// --- Farben -----------------------------------------------------------------
#let tinte = rgb("#2b2118")      // Fließtext: warmes Dunkelbraun statt Schwarz
#let gold = rgb("#9a7425")       // Überschriften, Linien
#let pergament = rgb("#f6efdf")  // Seitenhintergrund
#let etikett = rgb("#e8dcc0")    // Hintergrund der Regel-Etiketten

// Wappen der Gefährten (freigestellt aus bilder/wappen/original_*.png,
// werkzeuge/wappen_freistellen.py). Pfade relativ zur Repo-Wurzel.
#let wappen-banner = "/bilder/wappen/banner.png"
#let wappen-schild = "/bilder/wappen/schild.png"
#let wappen-siegel = "/bilder/wappen/siegel_klein.png"

#let regel-id = regex("^[A-Z]+-\d+$")
#let klartext(c) = if c.has("text") { c.text } else if c.has("children") { c.children.map(klartext).join() } else if c.has("body") { klartext(c.body) } else { " " }
#let ist-regel(h) = h.has("label") and str(h.label).match(regel-id) != none


#set document(title: "Großerlacher Gefährten: Grundregelwerk", author: "Jo")
#set text(lang: "de", font: "Libertinus Serif", size: 10.5pt, fill: tinte)
#set par(justify: true, leading: 0.68em, spacing: 1.05em)
#set page(
  paper: "a4",
  fill: pergament,
  margin: (inside: 2.4cm, outside: 2cm, top: 2.2cm, bottom: 2.4cm),
)

// --- Titelseite --------------------------------------------------------------
#page(numbering: none)[
  #v(1.6cm)
  #align(center)[
    #text(font: "Cinzel", size: 13pt, fill: gold, tracking: 3pt)[Ein Fitness-Rollenspiel in Mittelerde]
    #v(0.5cm)
    #text(font: "Cinzel", size: 40pt, weight: "bold")[Großerlacher \ Gefährten]
    #v(0.2cm)
    #line(length: 50%, stroke: 0.8pt + gold)
    #v(0.2cm)
    #text(font: "Cinzel", size: 18pt)[Grundregelwerk]
    #v(1cm)
    #image(wappen-banner, height: 11.5cm)
    #v(1cm)
    #text(size: 10pt, style: "italic")[Stand: #stand]
  ]
]

// --- Seitenkopf & Nummern ab hier --------------------------------------------
#set page(
  numbering: "1",
  // Fußzeile: kleines Siegel der Gefährten, darunter die Seitenzahl
  footer: context align(center, stack(spacing: 2pt,
    image(wappen-siegel, height: 0.8cm),
    text(font: "Cinzel", size: 8.5pt, fill: gold, counter(page).display()),
  )),
  footer-descent: 25%,
  header: context {
    let vorher = query(heading.where(level: 1).before(here()))
    let hier = query(heading.where(level: 1)).filter(h => h.location().page() == here().page())
    if hier.len() == 0 and vorher.len() > 0 {
      align(right, text(font: "Cinzel", size: 8.5pt, fill: gold, vorher.last().body))
    }
  },
)

// --- Überschriften -------------------------------------------------------------
#set heading(numbering: (..n) => if n.pos().len() <= 2 { numbering("1.1", ..n) })

#show heading.where(level: 1): it => {
  pagebreak(weak: true)
  v(1.5cm)
  // Kapitelanfang: Titel links, Schild der Gefährten rechts
  block(width: 100%)[
    #grid(columns: (1fr, auto), gutter: 0.6cm, align: (left + bottom, right + bottom),
      [
        #text(font: "Cinzel", size: 11pt, fill: gold, tracking: 2pt)[#if it.numbering != none [Kapitel #counter(heading).display("1")] else [Anhang]]
        #v(0.1cm)
        #par(justify: false, text(font: "Cinzel", size: 24pt, weight: "bold", hyphenate: false, it.body))
      ],
      image(wappen-schild, height: 2.2cm),
    )
    #v(0.1cm)
    #line(length: 100%, stroke: 0.8pt + gold)
  ]
  v(0.6cm)
}

#show heading.where(level: 2): it => block(above: 1.6em, below: 0.8em,
  text(font: "Cinzel", size: 14pt, weight: "bold", fill: tinte)[
    #if it.numbering != none [#counter(heading).display() #h(0.4em)]#it.body
  ])

#show heading: it => {
  if it.level >= 3 {
    block(above: 1.3em, below: 0.6em, sticky: true, grid(
      columns: (1fr, auto), gutter: 0.6em, align: (left + bottom, right + bottom),
      text(size: 11.5pt, weight: "bold", style: "italic", it.body),
      if ist-regel(it) {
        box(fill: etikett, inset: (x: 4pt, y: 2pt), radius: 2pt,
          text(font: "DejaVu Sans Mono", size: 7.5pt, fill: gold, str(it.label)))
      },
    ))
  } else { it }
  // Für build.py: Regel-ID → Seite (typst query "<regel-seite>")
  if ist-regel(it) {
    context [#metadata((id: str(it.label), seite: counter(page).get().first(), titel: klartext(it.body)))<regel-seite>]
  }
}

// --- Tabellen ------------------------------------------------------------------
#set table(stroke: (x, y) => (bottom: if y == 0 { 0.8pt + gold } else { 0.3pt + gold.lighten(50%) }),
           inset: (x: 6pt, y: 4pt))
#show table.cell.where(y: 0): set text(weight: "bold", size: 9.5pt)
#show table: set text(size: 9.5pt)
#show table.cell: set align(left)
#show table.cell: set par(justify: false)
#show figure.where(kind: table): set block(breakable: false)
#show figure: set block(above: 1em, below: 1.2em)
#show figure.where(kind: image): set figure(supplement: "Abbildung")
#show figure.caption: it => text(size: 9pt, style: "italic", fill: tinte.lighten(20%), it)

// --- Zitate als Erzählkasten ---------------------------------------------------
#show quote.where(block: true): it => block(
  width: 100%, inset: (left: 12pt, rest: 8pt), stroke: (left: 2pt + gold),
  fill: etikett.lighten(40%), text(style: "italic", it.body))

#show link: it => if type(it.dest) == label { underline(stroke: 0.4pt + gold, it) } else { it }
#show raw.where(block: false): set text(font: "DejaVu Sans Mono", size: 0.9em)

// --- Inhaltsverzeichnis ----------------------------------------------------------
#page(numbering: none, header: none, footer: none)[
  #text(font: "Cinzel", size: 22pt, weight: "bold")[Inhalt]
  #v(0.4cm)
  #show outline.entry.where(level: 1): set text(weight: "bold")
  #outline(title: none, depth: 2, indent: 1.2em)
]

#counter(page).update(1)
#include "../build/inhalt.typ"

// --- Anhang: Regel-Index -----------------------------------------------------------
#heading(level: 1, numbering: none)[Regel-Index]
Jede Regel trägt eine feste Kennung. Sie ändert sich nie, auch wenn sich Seitenzahlen
verschieben. Wer auf eine Regel verweist, nennt die Kennung.
#v(0.4cm)
#context {
  let regeln = query(heading).filter(ist-regel)
  set text(size: 9.5pt)
  table(
    columns: (auto, 1fr, auto),
    table.header([Kennung], [Regel], [Seite]),
    ..regeln.map(h => (
      raw(str(h.label)),
      link(h.location(), h.body),
      str(counter(page).at(h.location()).first()),
    )).flatten()
  )
}
