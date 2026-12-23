"""Titelblatt aus den drei Ebenen in bilder/Titelblatt/ zusammensetzen.

    python werkzeuge/titelblatt_bauen.py [B B_gross …]

Ergebnis: bilder/Titelblatt/Entwuerfe/titelblatt_<Version>.jpg (3072 x 4608).
Version B_G03_vorne ist das Titelblatt des Regelwerks und landet zusätzlich in bilder/Titelblatt/titelblatt.jpg.
Koordinaten sind Pixel der Ebene 1 (1024 x 1536). Braucht Pillow und numpy.
Wichtiges liegt zwischen y = 44 und 1492, damit der A4-Beschnitt nichts trifft.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter

ORDNER = Path(__file__).resolve().parent.parent / "bilder" / "Titelblatt"
Z = 3  # Ausgabe dreimal so groß wie Ebene 1, damit die Figuren beim Zoomen scharf bleiben
GEWAEHLT = "B_G03_vorne"

# Höhe eines Erwachsenen im Original, damit alle Gruppen im selben Maßstab stehen
ERWACHSEN = {"G01": 1475, "G02": 1430, "G03": 1450, "G04": 1500,
             "G05": 1270, "G06": 1410, "G07": 1260}

VERSIONEN = {
    # links/rechts: Rand der Reihe; fuss(t): Standlinie, t = -1 (links) bis 1 (rechts)
    "A": dict(links=34, rechts=992, luecke=7, fuss=lambda t: 1212 - 30 * t * t,
              tiefe=0.0, licht=0.0, titel=1.0),
    "B": dict(links=75, rechts=968, luecke=9, fuss=lambda t: 1142 + 52 * abs(t) ** 1.4,
              tiefe=0.0042, licht=0.25, titel=1.0),
    "C": dict(links=165, rechts=875, luecke=9, fuss=lambda t: 1172 - 12 * t * t,
              tiefe=0.0, licht=0.6, titel=1.06),
}
# Wie B, nur G03 (zeigt nach vorn) mittig an der Spitze
VERSIONEN["B_G03_vorne"] = dict(VERSIONEN["B"],
                                folge=("G01", "G02", "G04", "G03", "G05", "G06", "G07"))
# Wie B, nur so groß, wie es ohne Überlappung geht: Umrisse statt Rechtecke aneinander
VERSIONEN["B_gross"] = dict(VERSIONEN["B"], links=6, rechts=1018, luecke=5, dicht=True,
                            fuss=lambda t: 1152 + 48 * abs(t) ** 1.4)


def gruppen():
    aus = []
    for name, hoehe in ERWACHSEN.items():
        im = Image.open(ORDNER / "Layer_2" / f"{name}.png").convert("RGBA")
        box = im.getchannel("A").point(lambda v: 255 * (v > 40)).getbbox()
        aus.append((name, im.crop(box), hoehe))
    return aus


def umriss(im, s):
    """Linker und rechter Rand der Figur je Bildzeile, von der Sohle aufwärts gezählt."""
    a = im.getchannel("A").resize((max(1, round(im.width * s)), max(1, round(im.height * s))))
    a = np.asarray(a.filter(ImageFilter.MaxFilter(9)))[::-1] > 40  # 4 px Luft ringsum
    da = a.any(axis=1)
    li = np.where(da, a.argmax(axis=1), 10**6)
    re = np.where(da, a.shape[1] - 1 - a[:, ::-1].argmax(axis=1), -10**6)
    return li, re


def abstand(l_im, l_s, l_fuss, r_im, r_s, r_fuss):
    """Kleinster Versatz (linke Kante zu linker Kante), bei dem sich nichts berührt."""
    _, re = umriss(l_im, l_s)
    li, _ = umriss(r_im, r_s)
    zl = {round(l_fuss) - i: v for i, v in enumerate(re)}
    return max(zl.get(round(r_fuss) - i, -10**6) - v for i, v in enumerate(li))


def aufstellen(gr, v):
    """Maßstab suchen, bei dem die Reihe genau zwischen links und rechts passt."""
    halb = (v["rechts"] - v["links"]) / 2
    mitte = (v["rechts"] + v["links"]) / 2
    groesse, xs = 150.0, [mitte + halb * (i - 3) / 3.5 for i in range(7)]
    for _ in range(60):
        fuss = [v["fuss"]((x - mitte) / halb) for x in xs]
        vorn = max(fuss)
        s = [groesse / h * (1 - v["tiefe"] * (vorn - f)) for (_, _, h), f in zip(gr, fuss)]
        b = [im.width * k for (_, im, _), k in zip(gr, s)]
        schritt = [w + v["luecke"] for w in b[:-1]]
        if v.get("dicht"):
            schritt = [abstand(gr[i][1], s[i], fuss[i], gr[i + 1][1], s[i + 1], fuss[i + 1])
                       + v["luecke"] for i in range(6)]
        groesse *= (2 * halb / (sum(schritt) + b[-1])) ** 0.8
        x, xs = v["links"], []
        for w, d in zip(b, schritt + [0]):
            xs.append(x + w / 2)
            x += d
    return [(xs[i], fuss[i], s[i]) for i in range(7)], groesse


def schatten(bild, fig, x, y):
    """Licht kommt aus den Portalen: Schatten fällt nach vorn, dazu Kontakt an den Sohlen."""
    a = fig.getchannel("A")
    lang = a.transpose(Image.FLIP_TOP_BOTTOM).resize((fig.width, int(fig.height * 0.30)))
    verlauf = Image.linear_gradient("L").transpose(Image.FLIP_TOP_BOTTOM).resize(lang.size)
    lang = ImageChops.multiply(lang, verlauf)
    m = Image.new("L", bild.size, 0)
    m.paste(lang, (x, y - int(fig.height * 0.025)))
    m = m.filter(ImageFilter.GaussianBlur(3 * Z)).point(lambda v: int(v * 0.60))
    k = Image.new("L", bild.size, 0)
    zeichne = ImageDraw.Draw(k)
    arr = np.asarray(a) > 128
    r = int(1.6 * Z)
    for sp in np.flatnonzero(arr.any(axis=0)):
        unten = fig.height - 1 - int(arr[::-1, sp].argmax())
        if unten > fig.height * 0.90:
            zeichne.ellipse((x + sp - r, y - fig.height + unten - r,
                             x + sp + r, y - fig.height + unten + r), fill=225)
    k = k.filter(ImageFilter.GaussianBlur(1.6 * Z))
    bild.paste((12, 9, 8), (0, 0), ImageChops.lighter(m, k))


def leuchten(bild, staerke):
    """Warmer Schein auf dem Steinkreis (Negativ multiplizieren)."""
    if not staerke:
        return bild
    m = Image.new("L", bild.size, 0)
    ImageDraw.Draw(m).ellipse([c * Z for c in (190, 1085, 850, 1225)], fill=int(200 * staerke))
    m = m.filter(ImageFilter.GaussianBlur(45 * Z))
    farbe = Image.composite(Image.new("RGB", bild.size, (255, 178, 70)),
                            Image.new("RGB", bild.size), m)
    return ImageChops.screen(bild, farbe)


def schrift(bild, v):
    """Titel und Wappen getrennt setzen: jeweils mittig und im A4-Bereich."""
    ebene = Image.open(next((ORDNER / "Layer_3").glob("*.png"))).convert("RGBA")
    for oben, unten, faktor, rand in ((0, 700, v["titel"] * 0.95, ("oben", 74)),
                                      (700, 1536, 0.69, ("unten", 1468))):
        teil = ebene.crop((0, oben, ebene.width, unten))
        teil = teil.crop(teil.getchannel("A").point(lambda q: 255 * (q > 40)).getbbox())
        teil = teil.resize((int(teil.width * faktor * Z), int(teil.height * faktor * Z)),
                           Image.LANCZOS)
        x = 512 * Z - teil.width // 2
        y = rand[1] * Z - (teil.height if rand[0] == "unten" else 0)
        schein = Image.new("L", bild.size, 0)
        schein.paste(teil.getchannel("A"), (x, y))
        schein = schein.filter(ImageFilter.GaussianBlur(9 * Z)).point(lambda q: int(q * 0.75))
        bild.paste((3, 10, 9), (0, 0), schein)
        bild.paste(teil, (x, y), teil)


def baue(name, gr):
    v = VERSIONEN[name]
    if "folge" in v:
        nach_name = {g[0]: g for g in gr}
        gr = [nach_name[n] for n in v["folge"]]
    bild = Image.open(next((ORDNER / "Layer_1").glob("*.png"))).convert("RGB")
    bild = bild.resize((bild.width * Z, bild.height * Z), Image.LANCZOS)
    bild = leuchten(bild, v["licht"])
    plaetze, groesse = aufstellen(gr, v)
    fertig, belegt = [], np.zeros((bild.height, bild.width), bool)
    for (gname, im, _), (x, y, s) in zip(gr, plaetze):
        fig = im.resize((round(im.width * s * Z), round(im.height * s * Z)), Image.LANCZOS)
        a = fig.getchannel("A")
        fig = ImageEnhance.Brightness(fig.convert("RGB")).enhance(0.95)
        fig.putalpha(a)
        px = round(x * Z - fig.width / 2)
        py = round(y * Z)
        assert px >= 0 and px + fig.width <= bild.width, f"{gname} ragt aus dem Bild"
        feld = belegt[py - fig.height:py, px:px + fig.width]
        maske = np.asarray(a) > 40
        assert not (feld & maske).any(), f"{gname} überlappt"
        feld |= maske
        fertig.append((fig, px, py))
    for f in fertig:
        schatten(bild, *f)
    for fig, x, y in fertig:
        bild.paste(fig, (x, y - fig.height), fig)
    schrift(bild, v)
    ziel = ORDNER / "Entwuerfe"
    ziel.mkdir(exist_ok=True)
    bild.save(ziel / f"titelblatt_{name}.jpg", quality=92, subsampling=0, dpi=(372, 372))
    if name == GEWAEHLT:
        bild.save(ORDNER / "titelblatt.jpg", quality=92, subsampling=0, dpi=(372, 372))
    print(name, f"Erwachsene etwa {groesse:.0f} px hoch, keine Überlappung")


if __name__ == "__main__":
    alle = gruppen()
    for n in sys.argv[1:] or VERSIONEN:
        baue(n, alle)
