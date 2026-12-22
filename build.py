"""Grundregelwerk bauen: regelwerk/*.md → build/Grundregelwerk.pdf (+ build/seiten.md).

    pip install -r requirements.txt
    python build.py                     # Stand = „v<VERSION> · heutiges Datum“
    python build.py --stand "Akt 20"

Das fertige PDF landet in build/ UND als Kopie im Repo-Hauptordner (Grundregelwerk.pdf) —
die Kopie wird mit committet, damit das PDF ohne Release direkt im Repo liegt.

Ablauf:
1. Pandoc wandelt alle Kapitel (in Dateinamen-Reihenfolge) nach Typst; der Lua-Filter
   macht aus `XX-nn` am Ende einer Überschrift eine Sprungmarke.
2. Typst setzt das PDF mit der Vorlage vorlage/regelwerk.typ.
3. Ein Typst-Query liest aus dem fertigen Satz, auf welcher Seite jede Regel steht,
   und schreibt build/seiten.md — so stimmen Seitenzahlen ohne Handarbeit.
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from datetime import date
from pathlib import Path

import pypandoc
import typst

REPO = Path(__file__).resolve().parent
BUILD = REPO / "build"
SCHRIFTEN = [str(REPO / "vorlage" / "schriften")]


def kapitel() -> list[Path]:
    return sorted((REPO / "regelwerk").glob("[0-9]*.md"))


def baue(stand: str) -> int:
    BUILD.mkdir(exist_ok=True)
    quellen = [str(p) for p in kapitel()]
    if not quellen:
        print("Keine Kapitel gefunden.", file=sys.stderr)
        return 2

    inhalt = pypandoc.convert_file(
        quellen, "typst", format="gfm+attributes+implicit_figures",
        extra_args=["--lua-filter", str(REPO / "vorlage" / "regel-ids.lua"), "--wrap=preserve"],
    )
    inhalt = '#import "../vorlage/pandoc-hilfen.typ": *\n\n' + inhalt
    (BUILD / "inhalt.typ").write_text(inhalt, encoding="utf-8")

    vorlage = str(REPO / "vorlage" / "regelwerk.typ")
    inputs = {"stand": stand}
    pdf = BUILD / "Grundregelwerk.pdf"
    typst.compile(vorlage, output=str(pdf), root=str(REPO), font_paths=SCHRIFTEN, sys_inputs=inputs)

    roh = typst.query(vorlage, "<regel-seite>", field="value", root=str(REPO),
                      font_paths=SCHRIFTEN, sys_inputs=inputs)
    regeln = json.loads(roh)
    zeilen = ["# Regel → Seite im Grundregelwerk", "",
              f"Stand: {stand} · automatisch erzeugt von build.py", "",
              "| Kennung | Regel | Seite |", "|---|---|---|"]
    zeilen += [f"| `{r['id']}` | {r['titel']} | {r['seite']} |" for r in regeln]
    (BUILD / "seiten.md").write_text("\n".join(zeilen) + "\n", encoding="utf-8")

    shutil.copyfile(pdf, REPO / "Grundregelwerk.pdf")
    print(f"{pdf.relative_to(REPO)} (+ Kopie im Hauptordner): {len(regeln)} Regeln, {pdf.stat().st_size // 1024} KB")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    version = (REPO / "VERSION").read_text(encoding="utf-8").strip()
    ap.add_argument("--stand", default=f"v{version} · {date.today():%d.%m.%Y}")
    return baue(ap.parse_args().stand)


if __name__ == "__main__":
    sys.exit(main())
