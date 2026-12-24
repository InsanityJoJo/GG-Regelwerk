# Brücke: Regel → Code → Tests

Dieses Dokument verbindet das **Grundregelwerk** (Spielertext, `regelwerk/`) mit der
**Umsetzung im Bot** (Repo `bilbot` auf dem Pi). Jede Regel hat eine feste Kennung; sie steht
im Regelwerk am Ende der Überschrift, hier in der ersten Spalte. Auf welcher **Seite im PDF**
eine Regel steht, erzeugt der Build in `seiten.md` (liegt jedem Release bei).

**Spalten:** *Code* und *Tests* nennen `datei.py:funktion` (oder nur die Datei). `pruefen.py
--code ../bilbot` kontrolliert, dass jede Datei und jede Funktion noch existiert.

**Pflege:** Wird im Bot eine Regel geändert, ändern sich im selben Zug das Kapitel und diese
Zeile (siehe `bilbot/CLAUDE.md` → „Grundregelwerk“). Zahlentabellen im Regelwerk werden nicht
von Hand gepflegt, sondern von `bilbot/tools/regelwerk_tabellen.py` aus dem Code erzeugt.

## 1 · Die Gemeinschaft bricht auf

| ID | Regel | Code | Tests |
|---|---|---|---|
| GR-01 | Ein Akt besteht aus Abenteuern | `db.py:get_active_quest`, `db.py:close_active_quest_if_fulfilled`, `commands/gm.py` | `test_quest_completion.py` |
| GR-02 | Spielwoche Montag–Sonntag | `db.py:week_start_of`, `config.py`, `db.py:_migrate_week_start` | `test_week_start.py` |
| GR-03 | Zählung beginnt mit der Freigabe | `db.py:zaehlt_woche`, `db.py:anrechnung_ab`, `db.py:build_week_inputs`, `commands/gm.py` | `test_zaehlung.py` |
| GR-04 | Akt endet mit der letzten vollen Woche | `db.py:akt_ende_fuer` | `test_zaehlung.py` |
| GR-05 | Ergebnisse sind öffentlich | `commands/training.py`, `commands/extra.py`, `commands/player.py` | — |
| GR-06 | Einheiten am selben Tag eintragen | `db.py:insert_training_session` | — |

## 2 · Dein Held

| ID | Regel | Code | Tests |
|---|---|---|---|
| CH-01 | Der Heldenname bleibt | `db.py:player_label`, `commands/rat.py` | — |
| CH-02 | Klasse und Volk je Akt | `db.py:get_character_act`, `commands/rat.py` | — |
| CH-03 | Kraft, Ausdauer, Kontrolle | `calc.py:STATS`, `db.py:_migrate_stat_rename` | `test_db_migration.py` |
| CH-04 | Die vier Klassen | `calc.py:klassen_faktor`, `calc.py:KLASSEN` | `test_calc.py` |
| CH-05 | Der Modus entscheidet, nicht die Liste | `commands/training.py` (Selbstauskunft `class_match`) | — |
| CH-06 | Die vier Völker | `calc.py:volk_faktor`, `calc.py:VOELKER` | `test_calc.py` |
| CH-07 | Hobbits halten durch | `calc.py:streak_faktor`, `calc.py:volk_faktor` | `test_calc.py` |
| CH-08 | Zwei Achsen: Modus und Umstand | `commands/training.py` (zwei getrennte Ja/Nein-Fragen) | — |
| CH-09 | Krieger | `commands/training.py` (Selbstauskunft `class_match`) | — |
| CH-10 | Waldläufer | `commands/training.py` (Selbstauskunft `class_match`) | — |
| CH-11 | Reiter | `commands/training.py` (Selbstauskunft `class_match`) | — |
| CH-12 | Jäger | `commands/training.py` (Selbstauskunft `class_match`) | — |
| CH-13 | Grenzfälle (HIIT, Klettern, Präzision) | `commands/training.py` (Selbstauskunft) | — |
| CH-14 | Block, nicht Alibi | `commands/training.py` (Selbstauskunft `volk_match`) | — |
| CH-15 | Menschen | `commands/rat.py:VOLK_BESCHREIBUNG`, `calc.py:VOLK_FRAGE` | `test_klassen_volk_texte.py` |
| CH-16 | Elben | `commands/rat.py:VOLK_BESCHREIBUNG` | — |
| CH-17 | Zwerge | `commands/rat.py:VOLK_BESCHREIBUNG`, `commands/training.py:ZWERG_HINWEIS` | — |
| CH-18 | Hör ruhig auf dein Herz | — (Grundsatz) | — |

## 3 · Der Rat von Elrond

| ID | Regel | Code | Tests |
|---|---|---|---|
| VS-01 | Einmal je Akt, vor dem ersten Abenteuer | `commands/rat.py` | — |
| VS-02 | Ein Satz über jede einzelne Einheit | `commands/rat.py`, `db.py:build_week_inputs` | `test_promise_session.py` |
| VS-03 | Welche Einheit zählt | `calc.py:qualifiziert`, `db.py:session_intensities`, `db.py:qualified_units_in_week` | `test_promise_session.py` |
| VS-04 | Wofür du trainierst | `commands/rat.py`, `group_dashboard.py:render_player_card` | `test_group_dashboard.py` |
| VS-05 | Was Bilbot dazu meldet | `promise_notice.py`, `scheduler.py`, `db.py:wochen_urteil` | `test_promise_notice.py` |
| VS-06 | Ein Werkzeug für dich, keine Kontrolle | — (Grundsatz) | — |
| VS-07 | Später dazukommen | `commands/rat.py` | — |

## 4 · Training und Punkte

| ID | Regel | Code | Tests |
|---|---|---|---|
| PU-01 | Die Sport-Einheit | `commands/training.py` (Mindestdauer 10 min) | — |
| PU-02 | Die Grundformel | `calc.py:raw_points` | `test_calc.py` |
| PU-03 | Eine Einheit, mehrere Werte | `calc.py:split_durations`, `db.py:insert_training_session`, `db.py:_units_in_week` | `test_calc.py` |
| PU-04 | Intensität | `calc.py:STAT_MARKER`, `calc.py:intensity_from_talk_test`, `calc.py:intensity_from_rir`, `calc.py:intensity_from_fokus`, `commands/training.py` | `test_calc.py` |
| PU-05 | Der Talk-Test hat das letzte Wort | `calc.py:intensity_from_talk_test` | `test_calc.py` |
| PU-06 | Rohpunkte und Abenteuer-Punkte | `calc.py:raw_points`, `calc.py:quest_stat_progress` | `test_calc.py` |

## 5 · Ausdauer: Strecken und Tempo

| ID | Regel | Code | Tests |
|---|---|---|---|
| DI-01 | Die Ausdauer-Disziplinen | `calc.py:DISCIPLINES`, `commands/distanzen.py` | `test_distanzen.py` |
| DI-02 | Effektive Distanz | `calc.py:effective_distance`, `calc.py:HM_PER_KM` | `test_calc.py` |
| DI-03 | Distanz-Bonus | `calc.py:distanz_bonus`, `commands/distanzen.py:boni_lines` | `test_calc.py`, `test_distanzen.py` |
| DI-04 | HIIT und Ausdauer ohne Strecke | `calc.py:HIIT_FAKTOR`, `calc.py:SONSTIGE_FAKTOR` | `test_calc.py` |
| DI-05 | Tempo-Bonus | `calc.py:pace_factor`, `calc.py:PACE_K`, `calc.py:PACE_CLAMP`, `db.py:_pace_duration` | `test_calc.py` |
| DI-06 | Vergleich mit dir selbst | `calc.py:pace_vergleich`, `calc.py:pace_band`, `db.py:pace_history`, `commands/distanzen.py:fmt_pace_vergleich` | `test_pace_vergleich.py` |
| DI-07 | Strecken lösen keine Heldentat aus | `db.py:_migrate_distance_feats` | `test_distance_feat_migration.py` |

## 6 · Schritte und zweites Frühstück

| ID | Regel | Code | Tests |
|---|---|---|---|
| EX-01 | Schritte | `calc.py:steps_points`, `commands/extra.py` | `test_calc.py` |
| EX-02 | Zweites Frühstück | `commands/breakfast.py`, `commands/extra.py`, `calc.py:LIFESTYLE_PER_DAY` | — |
| EX-03 | Obergrenzen je Woche | `calc.py:STEPS_CAP_WEEK`, `calc.py:LIFESTYLE_CAP_WEEK` | `test_calc.py` |

## 7 · Der Schatten des Rings

| ID | Regel | Code | Tests |
|---|---|---|---|
| SC-01 | Das Urteil über die Woche | `calc.py:week_status`, `db.py:strict_promise_of` | `test_promise_session.py`, `test_calc.py` |
| SC-02 | Schatten wirkt ab der Folgewoche | `calc.py:derive_weeks` | `test_calc.py`, `test_quest_week_factors.py` |
| SC-03 | Fünf Stufen der Dunkelheit | `calc.py:SCHATTEN_NAMEN`, `calc.py:klassen_faktor`, `db.py:bann_alles_of` | `test_calc.py`, `test_rast.py` |
| SC-04 | Der Weg zurück ins Licht | `calc.py:derive_weeks` | `test_calc.py` |
| SC-05 | Eidbrecher | `calc.py:derive_weeks`, `db.py:ist_eidbrecher` | `test_calc.py`, `test_rast.py` |
| FU-01 | Der Führerschaftsbonus | `calc.py:streak_faktor`, `calc.py:derive_weeks` | `test_calc.py` |
| FU-02 | Im Schatten ruht die Führung | `calc.py:streak_faktor` | `test_calc.py` |
| PA-01 | Pause | `db.py:consecutive_pause_weeks`, `db.py:MAX_CONSEC_PAUSE`, `commands/player.py` | `test_rast.py` |
| PA-02 | Rast | `db.py:rastet`, `db.py:build_week_inputs`, `commands/player.py` | `test_rast.py` |
| SA-01 | Sam trägt dich ein Stück | `calc.py:sam_giver_eligible`, `commands/sam.py` | `test_calc.py` |

## 8 · Abenteuer

| ID | Regel | Code | Tests |
|---|---|---|---|
| QU-01 | Ein Abenteuer zur Zeit | `commands/gm.py`, `dashboard.py:render_quest_embed` | `test_dashboard_karte.py` |
| QU-02 | Anforderungen | `commands/gm.py`, `db.py:quest_is_fulfilled` | — |
| QU-03 | Das Abenteuer endet von selbst | `db.py:close_active_quest_if_fulfilled` | `test_quest_completion.py` |
| QU-04 | Nichts geht verloren | `db.py:assign_orphan_entries_to_quest` | — |
| AC-01 | Niemand trägt die Quest allein | `calc.py:anti_carry_f`, `calc.py:quest_stat_progress` | `test_calc.py` |
| AC-02 | Der Höchstanteil gehört zum Abenteuer | `calc.py:DEFAULT_ANTI_CARRY_SHARE`, `commands/gm.py` | `test_calc.py` |
| AC-03 | Wer zuletzt kommt | `calc.py:quest_stat_progress` | `test_calc.py` |
| WA-01 | Jeder muss jede Woche liefern | `calc.py:evaluate_weekly_minimum`, `db.py:quest_weekly_check` | `test_weekly_trouble.py` |
| WA-02 | Schwierigkeiten statt Scheitern | `db.py:quest_weekly_doomed`, `db.py:pop_weekly_trouble_alert`, `db.py:reset_weekly_grace` | `test_weekly_trouble.py` |
| WA-03 | Wer ausgenommen ist | `db.py:quest_weekly_check` | `test_weekly_trouble.py`, `test_rast.py` |

## 9 · Nebenquests

| ID | Regel | Code | Tests |
|---|---|---|---|
| SQ-01 | Der Katalog | `commands/sidequest.py`, `db.py:katalog_verfuegbar` | `test_sidequests.py` |
| SQ-02 | Eine Gruppe bilden | `commands/sidequest.py` | `test_sidequests.py` |
| SQ-03 | Die Nebenquest verschluckt alles | `db.py:_sq_absorbiert`, `db.py:_sq_beitraege` | `test_sidequests.py` |
| SQ-04 | Der Überhang fließt zurück | `calc.py:sidequest_absorb` | `test_sidequests.py` |
| SQ-05 | Was verfällt | `db.py:_sq_beitraege`, `db.py:_sq_absorbiert` | `test_sidequests.py` |
| SQ-06 | Mindest-Intensität | `db.py:_sq_beitraege` | `test_sidequests.py` |
| SQ-07 | Belohnung: Multiplikator | `calc.py:sidequest_multi_trifft`, `calc.py:sidequest_faktor` | `test_sidequests.py` |
| SQ-08 | Belohnung: Punkte | `calc.py:Contribution` (`cap_free`) | `test_sidequests.py` |
| SQ-09 | Belohnung: Heldentat | `db.py:materialisiere_sidequest_heldentat` | `test_sidequests.py` |
| SQ-10 | Erst ins Lager zurückkehren | `db.py:sidequest_rueckkehr_hinweis`, `db.py:close_active_quest_if_fulfilled` | `test_sidequests.py` |
| SQ-11 | Abbruch | `commands/sidequest.py` | `test_sidequests.py` |

## 10 · Heldentaten und Aufstieg

| ID | Regel | Code | Tests |
|---|---|---|---|
| HT-01 | Heldentaten wählst du selbst | `commands/heldentat.py`, `db.py:insert_heldentat` | — |
| HT-02 | Die Legendentat | `commands/heldentat.py`, `db.py:insert_heldentat` | — |
| HT-03 | Der GM bestätigt | `commands/heldentat.py` | — |
| HT-04 | Alte Strecken-Taten bleiben | `db.py:_migrate_distance_feats` | `test_distance_feat_migration.py` |
| HT-05 | Ohne Plan ist es ein Wunsch | `commands/heldentat.py` | — |
| HT-06 | Verfehlt ist nicht gebrochen | — (GM) | — |
| LV-01 | Drei Bedingungen | `db.py:levelup_eligibility`, `db.py:heldentat_reached_in_act` | — |
| LV-02 | Die Belohnung | `calc.py:level_faktor` | `test_calc.py` |
| LV-03 | Den Aufstieg einlösen | `commands/levelup.py` | — |
| LV-04 | Dein Ruf eilt dir voraus | — (erzählt der GM) | — |
