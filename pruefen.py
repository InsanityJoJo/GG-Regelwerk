"""Regelwerk und Brücke auf Zusammenhalt prüfen.

    python pruefen.py                    # nur dieses Repo (läuft auch in GitHub Actions)
    python pruefen.py --code ../bilbot   # zusätzlich: gibt es Dateien/Funktionen im Bot noch?

Geprüft wird:
1. Jede Regel-Kennung im Regelwerk ist eindeutig.
2. Jede Kennung im Regelwerk steht in der BRUECKE.md und umgekehrt.
3. Jeder Verweis [XX-nn](#XX-nn) im Regelwerk zeigt auf eine existierende Regel.
4. Jede Tabellen-Markierung hat BEGIN und END und ist nicht leer.
5. Stil: keine Gedankenstriche und keine Semikolons im Regelwerk.
6. (mit --code) Jede in der Brücke genannte Datei existiert, jede Funktion/Konstante
   `datei.py:name` ist dort definiert.
Exit-Code 1, sobald etwas nicht stimmt.
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parent
ID = r"[A-Z]{2,3}-\d{2}"


def stilfehler(name: str, text: str) -> list[str]:
    """Gedankenstriche und Semikolons, außer in HTML-Kommentaren und Entities (&nbsp;)."""
    text = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group().count("\n"), text, flags=re.S)
    text = re.sub(r"&#?\w+;", " ", text)
    return [f"{name}:{nr}: Gedankenstrich oder Semikolon: {zeile.strip()[:70]}"
            for nr, zeile in enumerate(text.splitlines(), 1)
            if re.search(r"[—–;]|\w - \w", zeile)]


def regeln_im_regelwerk() -> tuple[Counter, set[str], list[str]]:
    ids: Counter = Counter()
    verweise: set[str] = set()
    fehler: list[str] = []
    for pfad in sorted((REPO / "regelwerk").glob("*.md")):
        text = pfad.read_text(encoding="utf-8")
        for m in re.finditer(rf"^#+ .*`({ID})`\s*$", text, re.M):
            ids[m.group(1)] += 1
        verweise |= set(re.findall(rf"\]\(#({ID})\)", text))
        fehler += stilfehler(pfad.name, text)
        anfang = re.findall(r"<!-- tabelle:([a-z0-9_]+) BEGIN", text)
        ende = re.findall(r"<!-- tabelle:([a-z0-9_]+) END", text)
        if anfang != ende:
            fehler.append(f"{pfad.name}: Tabellen-Markierungen passen nicht zusammen")
        for name in anfang:
            m = re.search(rf"<!-- tabelle:{name} BEGIN[^>]*-->\n(.*?)<!-- tabelle:{name} END", text, re.S)
            if m and not m.group(1).strip():
                fehler.append(f"{pfad.name}: Tabelle „{name}“ ist leer — "
                              "bilbot/tools/regelwerk_tabellen.py laufen lassen")
    return ids, verweise, fehler


def bruecke() -> dict[str, list[str]]:
    """ID → Liste der Code-/Test-Angaben in Backticks."""
    zeilen: dict[str, list[str]] = {}
    for zeile in (REPO / "BRUECKE.md").read_text(encoding="utf-8").splitlines():
        m = re.match(rf"\|\s*({ID})\s*\|", zeile)
        if m:
            spalten = zeile.split("|")[3:]
            zeilen[m.group(1)] = re.findall(r"`([^`]+)`", "|".join(spalten))
    return zeilen


def pruefe_code(code: Path, b: dict[str, list[str]]) -> list[str]:
    fehler = []
    for rid, angaben in b.items():
        for a in angaben:
            datei, _, name = a.partition(":")
            if not datei.endswith(".py"):
                continue  # z. B. `cap_free` — Hinweis, keine Fundstelle
            pfad = code / datei
            if not pfad.exists():
                fehler.append(f"{rid}: Datei {datei} gibt es nicht")
                continue
            if name:
                quelle = pfad.read_text(encoding="utf-8")
                muster = rf"^(?:def|class|async def)\s+{re.escape(name)}\b|^{re.escape(name)}\s*[:=]"
                if not re.search(muster, quelle, re.M):
                    fehler.append(f"{rid}: {name} ist in {datei} nicht definiert")
    return fehler


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--code", type=Path, help="Pfad zum bilbot-Repo")
    args = ap.parse_args()

    ids, verweise, fehler = regeln_im_regelwerk()
    b = bruecke()
    fehler += [f"{i}: kommt {n}× im Regelwerk vor" for i, n in ids.items() if n > 1]
    fehler += [f"{i}: steht im Regelwerk, fehlt in BRUECKE.md" for i in sorted(set(ids) - set(b))]
    fehler += [f"{i}: steht in BRUECKE.md, fehlt im Regelwerk" for i in sorted(set(b) - set(ids))]
    fehler += [f"Verweis auf {i}: diese Regel gibt es nicht" for i in sorted(verweise - set(ids))]
    if args.code:
        fehler += pruefe_code(args.code, b)

    for f in fehler:
        print("✗", f)
    print(f"{len(ids)} Regeln, {len(verweise)} Verweise"
          + (", Code geprüft" if args.code else "") + f" — {len(fehler)} Probleme")
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main())
