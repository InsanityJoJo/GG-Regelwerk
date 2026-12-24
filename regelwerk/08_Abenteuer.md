# Abenteuer

> Gefährlich ist es, aus der Tür hinauszugehen. Man betritt die Straße, und wenn man nicht
> auf seine Füße aufpasst, weiß man nicht, wohin sie einen tragen.

## Der Weg der Gemeinschaft

### Ein Abenteuer zur Zeit `QU-01`

Der GM startet ein Abenteuer mit `/abenteuer`. Es läuft sofort los, ohne festes Ende, und es
gibt immer nur **eines**. Im Abenteuer-Dashboard steht eine Nachricht, die sich mit jeder
Einheit aktualisiert: Fortschritt je Wert, wer beigetragen hat, und die **Reisekarte**, auf
der die Gemeinschaft vorankommt. Ist das Abenteuer geschafft, bleibt die Nachricht als
Erinnerung stehen, und das nächste beginnt darunter.

### Anforderungen `QU-02`

Jedes Abenteuer verlangt eine **Punktzahl je Wert**, etwa 3000 Ausdauer und 1500 Kraft.
Dazu kann es ein **Mindestmaß** verlangen (etwa für einen Endkampf) und einen
**Wochen-Auftrag** ([WA-01](#WA-01)).

### Das Abenteuer endet von selbst `QU-03`

Sobald alle Anforderungen erfüllt sind, schließt Bilbot das Abenteuer automatisch, mit
einer feierlichen Meldung. Es schließt **nicht**, solange ein Wochen-Auftrag in
Schwierigkeiten ist ([WA-02](#WA-02)) oder eine Nebenquest unterwegs ist ([SQ-10](#SQ-10)).

### Nichts geht verloren `QU-04`

Was du trainierst, während gerade kein Abenteuer läuft, wird dem **nächsten** Abenteuer des
Akts gutgeschrieben, sobald es beginnt. Einzige Ausnahme ist die Zeit vor der Freigabe zu
Beginn eines Akts ([GR-03](#GR-03)).

## Gemeinsam, nicht allein

### Niemand trägt die Quest allein `AC-01`

Ein Abenteuer soll die **Gemeinschaft** bestehen. Deshalb zählt für die Quest nur ein
**begrenzter Anteil** pro Spieler und Wert. Die ersten Punkte zählen voll, danach immer
weniger, bis die Obergrenze erreicht ist:

- bis 60 % deines Höchstanteils: voll,
- bis 100 %: zur Hälfte,
- darüber: zu einem Viertel, bis der Höchstanteil voll ist,
- danach: nichts mehr für die Quest.

<!-- tabelle:anti_carry BEGIN · erzeugt aus bilbot (tools/regelwerk_tabellen.py), nicht von Hand ändern -->

Beispiel: Anforderung R = 1000, Standard-Anteil 50% (höchstens 500 Punkte je Spieler).

| eigene Rohpunkte | zählen für die Quest | Anteil |
|---|---|---|
| 100 | 100 | 100% |
| 300 | 300 | 100% |
| 400 | 350 | 88% |
| 500 | 400 | 80% |
| 700 | 450 | 64% |
| 900 | 500 | 56% |
| 1200 | 500 | 42% |

<!-- tabelle:anti_carry END -->

Mehr Training bringt dabei **nie weniger**, die Kurve steigt nur langsamer. Und für deinen
Helden zählt jeder Punkt ([PU-06](#PU-06)).

> **Am Lagerfeuer**
>
> Das Tor von Moria verlangt 1000 Kraft. **Gloina** stemmt ganz allein 900 Rohpunkte.
>
> **Gloina:** „Fast fertig.“
>
> Nicht ganz. Für das Abenteuer zählen davon 500, und mehr geht für sie nicht. Die andere
> Hälfte müssen die Gefährten bringen.
>
> **Margit Müller:** „Ich habe noch zwei Hanteln im Keller, die blauen. GaLiGrü, Margit“

### Der Höchstanteil gehört zum Abenteuer `AC-02`

Wie groß der Höchstanteil ist, legt der GM **je Abenteuer** fest. Üblich sind 50 %, bei
einer großen Runde auch weniger. Er bestimmt, wie viele Gefährten mindestens beitragen
müssen: bei 50 % zwei, bei 25 % vier. Der Wert steht im Abenteuer-Dashboard.

### Wer zuletzt kommt `AC-03`

Ein Wert ist voll, sobald seine Anforderung erreicht ist. Was danach noch hineinkommt, zählt
nicht mehr für die Quest: Wer zuletzt einträgt, geht leer aus (für die Quest, nicht für den
Helden).

## Wochen-Aufträge

### Jeder muss jede Woche liefern `WA-01`

Manche Abenteuer verlangen von **jedem einzelnen** Gefährten ein **wöchentliches
Mindestmaß** in einem Wert, etwa: *Auf der Flucht vor den Schwarzen Reitern muss jeder jede
Woche mindestens 200 Ausdauer-Punkte schaffen.* Es zählen Rohpunkte aus Training und
Extras. Gewertet wird ab der ersten **vollen** Woche des Abenteuers.

> **Am Lagerfeuer**
>
> **Margit Müller:** „200 Punkte Ausdauer? Ich mache doch GYMNASTIK! GaLiGrü, Margit“
>
> Kein Problem: Extras zählen mit. An sechs Tagen je 10.000 Schritte sind sechsmal 35, also
> 210 Punkte. Die Schwarzen Reiter haben selten jemanden so gemütlich fliehen sehen.

### Schwierigkeiten statt Scheitern `WA-02`

Reißt auch nur **einer** das Mindestmaß in einer abgeschlossenen Woche, gerät das Abenteuer
in **Schwierigkeiten**: Bilbot meldet es einmal im Chat, und das Abenteuer kann nicht mehr
abschließen. Es scheitert aber nicht. Der GM verarbeitet das in der Geschichte und löst die
Schwierigkeit auf: Verpasste Wochen sind damit vergeben, die Anforderung gilt weiter.

### Wer ausgenommen ist `WA-03`

Pause-Wochen, Rastende und Eidbrecher zählen beim Wochen-Auftrag nicht. Die laufende Woche
wird erst bewertet, wenn sie vorbei ist.
