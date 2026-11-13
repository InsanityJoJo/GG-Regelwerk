# Schritte und zweites Frühstück

> Ein Hobbit, der nicht an sein zweites Frühstück denkt, ist entweder krank oder verliebt.

Neben dem eigentlichen Training gibt es zwei **Extras**, die du mit `/extra` meldest. Sie
zählen wie Rohpunkte für Charakter **und** Abenteuer (mit der Grenze aus [AC-01](#AC-01)).

### Schritte `EX-01`

Du meldest die **Schrittzahl eines Tages** der laufenden Woche, so oft du willst — Bilbot
zählt die Meldungen eines Tages zusammen. Die Punkte richten sich nach der **Tagessumme**,
nicht nach den einzelnen Meldungen: 10.000 und dann noch 5.000 Schritte zählen wie
15.000 Schritte. Schritte zählen immer für **Ausdauer**.

<!-- tabelle:schritte BEGIN · erzeugt aus bilbot (tools/regelwerk_tabellen.py) — nicht von Hand ändern -->

| Schritte am Tag (Summe) | Punkte |
|---|---|
| unter 5.000 | 0 |
| 5.000 – 7.499 | 10 |
| 7.500 – 9.999 | 20 |
| 10.000 – 14.999 | 35 |
| ab 15.000 | 50 |

<!-- tabelle:schritte END -->

### Zweites Frühstück `EX-02`

Mit `/breakfast` legst du **ein persönliches Ernährungsziel** fest — und den Wert, dem es
gutgeschrieben wird. Das Ziel gilt über alle Akte und lässt sich jederzeit ändern. In
`/extra` stellst du dann ein, an **wie vielen Tagen** der Woche du es geschafft hast; jeder
Tag bringt Punkte. Künftige Tage kannst du nicht vorab abhaken. Korrekturen nach unten sind
möglich.

### Obergrenzen je Woche `EX-03`

<!-- tabelle:extras_caps BEGIN · erzeugt aus bilbot (tools/regelwerk_tabellen.py) — nicht von Hand ändern -->

| Extra | Stat | Punkte | Obergrenze je Spielwoche |
|---|---|---|---|
| Schritte | Ausdauer | nach Tagessumme (Tabelle oben) | 350 Punkte |
| Zweites Frühstück | frei gewählt | 5 je erfülltem Tag | 35 Punkte (= 7 Tage) |

<!-- tabelle:extras_caps END -->

Was darüber hinausgeht, wird nicht angerechnet. Extras sind die Würze, nicht die Mahlzeit.
