-- <!-- seitenumbruch --> im Markdown beginnt im PDF eine neue Seite.
function RawBlock(el)
  if el.format:match("html") and el.text:match("^<!%-%-%s*seitenumbruch%s*%-%->") then
    return pandoc.RawBlock("typst", "#pagebreak(weak: true)")
  end
end

-- Regel-IDs: Eine Überschrift, die mit einem Code-Schnipsel wie `SQ-03` endet, ist
-- eine Regel. Auf GitHub bleibt das Schnipsel sichtbar (kleiner grauer Kasten);
-- im PDF wird es zur Sprungmarke <SQ-03>, die Vorlage zeichnet daraus das Etikett
-- am Rand und den Regel-Index mit Seitenzahl.
function Header(h)
  local letzter = h.content[#h.content]
  if letzter and letzter.t == "Code" and letzter.text:match("^%u+%-%d+$") then
    h.identifier = letzter.text
    h.content:remove(#h.content)
    while #h.content > 0 and h.content[#h.content].t == "Space" do
      h.content:remove(#h.content)
    end
  end
  return h
end

-- Szenen mit den Beispielhelden: Ein Zitat, dessen erster Absatz nur aus **Am Lagerfeuer**
-- besteht, wird im PDF zum eigenen Kasten (#lagerfeuer in pandoc-hilfen.typ). Auf GitHub
-- bleibt es ein normales Zitat.
function BlockQuote(q)
  local kopf = q.content[1]
  if kopf and kopf.t == "Para" and #kopf.content == 1 and kopf.content[1].t == "Strong"
     and pandoc.utils.stringify(kopf) == "Am Lagerfeuer" then
    local bloecke = pandoc.List({pandoc.RawBlock("typst", "#lagerfeuer[")})
    for i = 2, #q.content do bloecke:insert(q.content[i]) end
    bloecke:insert(pandoc.RawBlock("typst", "]"))
    return bloecke
  end
end

-- Links auf Regeln wie [SQ-03](#SQ-03) funktionieren damit in beiden Welten:
-- im PDF als Sprung, auf GitHub zumindest als lesbare ID.

-- Heldenbilder: <img src="../bilder/helden/X.jpg" align="right" width="180" alt="Name"> in einer
-- eigenen Zeile, dahinter der Text, der danebenstehen soll, dann <!-- bild-ende -->. GitHub lässt
-- den Text von selbst um das Bild laufen, im PDF baut #heldenbild dasselbe nach.
function Blocks(bs)
  local aus, offen = pandoc.List(), false
  for _, b in ipairs(bs) do
    local html = b.t == "RawBlock" and b.format:match("html") and b.text or ""
    local datei = html:match('^<img src="%.%./(bilder/helden/[^"]+)"')
    if datei then
      assert(not offen, "Heldenbild ohne <!-- bild-ende -->: " .. datei)
      offen = true
      aus:insert(pandoc.RawBlock("typst", string.format('#heldenbild("/%s", "%s", links: %s)[',
        datei, html:match('alt="([^"]+)"'), html:match('align="left"') and "true" or "false")))
    elseif html:match("^<!%-%-%s*bild%-ende%s*%-%->") then
      assert(offen, "<!-- bild-ende --> ohne Heldenbild")
      offen = false
      aus:insert(pandoc.RawBlock("typst", "]"))
    else
      aus:insert(b)
    end
  end
  assert(not offen, "Heldenbild ohne <!-- bild-ende -->")
  return aus
end
