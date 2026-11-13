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

-- Links auf Regeln wie [SQ-03](#SQ-03) funktionieren damit in beiden Welten:
-- im PDF als Sprung, auf GitHub zumindest als lesbare ID.
