"""Schneidet aus bilder/SpielerCharackter/ die Porträts fürs Buch nach bilder/helden/.

Nur diese verkleinerten Ausschnitte landen im PDF, damit es klein bleibt. Neues Bild:
Zeile in AUSSCHNITTE ergänzen (links, oben, rechts, unten in Pixeln des Originals).
Braucht Pillow. Einbinden im Markdown: siehe README, Abschnitt Bilder.
"""
from pathlib import Path

from PIL import Image

BILDER = Path(__file__).resolve().parent.parent / "bilder"
BREITE = 640
AUSSCHNITTE = {
    "Edomir.jpg": (200, 32, 880, 640),
    "Furgas.png": (60, 200, 860, 1500),
    "Luin_Nen.jpg": (22, 24, 688, 950),
    "Lumira.jpg": (0, 0, 404, 660),
    "Tirithiel.jpg": (110, 0, 1080, 1268),
    "Wolke.jpg": (292, 0, 758, 740),
    "Zerando.jpg": (220, 0, 1006, 962),
}

if __name__ == "__main__":
    ziel = BILDER / "helden"
    ziel.mkdir(exist_ok=True)
    for name, box in AUSSCHNITTE.items():
        b = Image.open(BILDER / "SpielerCharackter" / name).convert("RGB").crop(box)
        if b.width > BREITE:
            b = b.resize((BREITE, round(b.height * BREITE / b.width)), Image.LANCZOS)
        aus = ziel / (Path(name).stem + ".jpg")
        b.save(aus, quality=86, optimize=True)
        print(aus.name, b.size, aus.stat().st_size // 1024, "KB")
