"""Wappen freistellen und in Arbeitsgrößen ablegen.

    python werkzeuge/wappen_freistellen.py     # braucht Pillow (nur lokal, Ergebnis wird committet)

Die Originale (bilder/wappen/original_*.png) haben einen hellen, teils strukturierten
Hintergrund. Freigestellt wird per Flutfüllung von den Rändern aus: alles, was mit dem Rand
verbunden und hell genug ist, wird transparent. Der Goldrahmen jedes Wappens stoppt die
Füllung, das Innere bleibt unberührt. Danach eine weiche Kante von 1 px.
"""

from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

HIER = Path(__file__).resolve().parent.parent / "bilder" / "wappen"

# Original → (Name, Zielhöhe in px). Größen nach Verwendung im PDF bei ~300 dpi.
ZIELE = {
    "original_1.png": [("schild", 700)],
    "original_2.png": [("banner", 1100)],
    "original_3.png": [("rund", 700)],
    "original_4.png": [("siegel", 700), ("siegel_klein", 200)],
}
# Farbabstand zum Randton, bis zu dem noch „Hintergrund“ gilt (Schild: fleckiges Pergament)
SCHWELLE = {"original_1.png": 110}
SCHWELLE_STANDARD = 60


def freistellen(bild: Image.Image, schwelle: int) -> Image.Image:
    rgb = bild.convert("RGB")
    w, h = rgb.size
    # Hilfsbild: Helligkeit; Hintergrund ist hell, Rahmen gold/dunkel
    maske = Image.new("L", (w, h), 0)
    arbeit = rgb.copy()
    marker = (255, 0, 255)
    for x, y in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1),
                 (w // 2, 0), (w // 2, h - 1), (0, h // 2), (w - 1, h // 2)]:
        if arbeit.getpixel((x, y)) != marker:
            ImageDraw.floodfill(arbeit, (x, y), marker, thresh=schwelle)
    r, g, b = arbeit.split()
    hintergrund = ImageChops.multiply(
        ImageChops.multiply(r.point(lambda v: 255 if v == 255 else 0),
                            g.point(lambda v: 255 if v == 0 else 0)),
        b.point(lambda v: 255 if v == 255 else 0))
    maske = ImageChops.invert(hintergrund)
    maske = maske.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1))
    rgba = rgb.convert("RGBA")
    rgba.putalpha(maske)
    return rgba.crop(rgba.getbbox())


def main() -> None:
    for quelle, ziele in ZIELE.items():
        frei = freistellen(Image.open(HIER / quelle), SCHWELLE.get(quelle, SCHWELLE_STANDARD))
        for name, hoehe in ziele:
            b = frei.copy()
            b.thumbnail((hoehe * 2, hoehe), Image.LANCZOS)
            b.save(HIER / f"{name}.png", optimize=True)
            print(f"{name}.png  {b.size}  {(HIER / f'{name}.png').stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
