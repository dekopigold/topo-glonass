#!/usr/bin/env python3
"""TOPO GLONASS : source unique du logo.

Tout le logo est défini ici, en géométrie pure (cercles, arcs, segments).
Chaque variante est calculée à partir des mêmes fonctions : aucun fichier
n'est dessiné à part. Lancer : python build_logo.py  (écrit ../SVG/*.svg)

Grille : lettres de hauteur 100, trait 14, jonctions à angle vif, extrémités plates.
Symbole : boîte de 240, centre (120, 120), cercle de rayon 88, trait 15.
"""
import math
import os

# --- Palette (valeurs issues de color_system.py) -----------------------------
NAVY = "#14283F"     # primaire
OCRE = "#B88B54"     # secondaire
ORANGE = "#E8602C"   # accent
CREME = "#F7F4EC"    # fond
BLACK = "#000000"
WHITE = "#FFFFFF"

# --- Mesures du système -------------------------------------------------------
CAP = 100          # hauteur de capitale du logotype
LW = 14            # trait des lettres
GAP = 24           # espace entre lettres
WORD_GAP = 60      # espace entre deux mots sur une ligne
SW_SYM = 15        # trait du symbole (boîte de 240)
R = 88             # rayon du cercle du symbole


def f(x):
    return f"{x:.2f}".rstrip("0").rstrip(".")


def pt(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy + r * math.sin(a)


# --- Lettres : (tracé, largeur hors tout) -------------------------------------
def g_T():
    return "M0 7H80M40 0V100", 80


def g_O():
    return "M7 50A43 43 0 1 1 93 50A43 43 0 1 1 7 50Z", 100


def g_P():
    return "M7 0V100M7 7H44A25 25 0 0 1 44 57H7", 76


def g_G():
    x0, y0 = pt(50, 50, 43, -55)
    return f"M{f(x0)} {f(y0)}A43 43 0 1 0 93 50H52", 100


def g_L():
    return "M7 0V100M0 93H64", 64


def g_N():
    return "M7 0V100M77 0V100M7 -4L77 104", 84


def g_A():
    return "M-5 110L48 0L101 110M16 70H80", 96


def g_S():
    rx, ry, cx = 28, 21.5, 35
    ux, uy = pt(cx, 28.5, 1, -35)  # non utilisé, gardé pour lisibilité
    x1 = cx + rx * math.cos(math.radians(-35))
    y1 = 28.5 + ry * math.sin(math.radians(-35))
    x2 = cx + rx * math.cos(math.radians(145))
    y2 = 71.5 + ry * math.sin(math.radians(145))
    return (f"M{f(x1)} {f(y1)}A{rx} {ry} 0 1 0 {f(cx)} 50"
            f"A{rx} {ry} 0 1 1 {f(x2)} {f(y2)}"), 70


GLYPHS = {"T": g_T, "O": g_O, "P": g_P, "G": g_G, "L": g_L, "N": g_N, "A": g_A, "S": g_S}


def word_width(text, gap=GAP):
    return sum(GLYPHS[c]()[1] for c in text) + gap * (len(text) - 1)


def word(text, color, x=0, y=0, scale=1.0, gap=GAP, sat=None, clip_id="cap"):
    """Un mot en traits. `sat` : couleur du point satellite dans le G (logotype seul)."""
    out = [f'<g transform="translate({f(x)} {f(y)}) scale({f(scale)})">',
           f'<g clip-path="url(#{clip_id})" fill="none" stroke="{color}" stroke-width="{LW}" '
           f'stroke-linejoin="miter" stroke-miterlimit="10" stroke-linecap="butt">']
    cx = 0
    extra = []
    for c in text:
        d, w = GLYPHS[c]()
        out.append(f'<path transform="translate({f(cx)} 0)" d="{d}"/>')
        if c == "G" and sat:
            sx, sy = pt(50, 50, 43, -28)
            extra.append(f'<circle cx="{f(cx + sx)}" cy="{f(sy)}" r="6.5" fill="{sat}"/>')
        cx += w + gap
    out.append("</g>")
    out.extend(extra)
    out.append("</g>")
    return "\n".join(out)


def clip_def(clip_id="cap"):
    return (f'<clipPath id="{clip_id}"><rect x="-20" y="0" width="3000" height="{CAP}"/></clipPath>')


# --- Symbole -------------------------------------------------------------------
def symbol(ring, point, sat, x=0, y=0, k=1.0, bg=None):
    """Le G visé : cercle ouvert, barre jusqu'au point exact, satellite dans l'ouverture."""
    cx = cy = 120
    sx0, sy0 = pt(cx, cy, R, -55)
    satx, saty = pt(cx, cy, R, -27)
    parts = [f'<g transform="translate({f(x)} {f(y)}) scale({f(k)})">']
    if bg:
        parts.append(f'<rect x="0" y="0" width="240" height="240" rx="54" fill="{bg}"/>')
    parts.append(
        f'<path d="M{f(sx0)} {f(sy0)}A{R} {R} 0 1 0 {cx + R} {cy}H{cx}" fill="none" '
        f'stroke="{ring}" stroke-width="{SW_SYM}" stroke-linecap="butt" stroke-linejoin="miter"/>')
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="15" fill="{point}"/>')
    parts.append(f'<circle cx="{f(satx)}" cy="{f(saty)}" r="12" fill="{sat}"/>')
    parts.append("</g>")
    return "\n".join(parts)


# Contenu réel du symbole : cercle de 23 à 217
SYM_MIN, SYM_MAX = 120 - R - SW_SYM / 2, 120 + R + SW_SYM / 2
SYM_SIZE = SYM_MAX - SYM_MIN


def svg(width, height, body, title, defs=""):
    pad = 6
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-pad} {-pad} {f(width + 2 * pad)} {f(height + 2 * pad)}" '
            f'role="img" aria-label="{title}">\n<title>{title}</title>\n<defs>{defs}</defs>\n{body}\n</svg>\n')


def sym_at(ring, point, sat, x, y, size):
    """Place le symbole pour que son contenu occupe un carré `size` à partir de (x, y)."""
    k = size / SYM_SIZE
    return symbol(ring, point, sat, x - SYM_MIN * k, y - SYM_MIN * k, k)


# --- Variantes -----------------------------------------------------------------
def lockup_h2(ink, point, sat, bg=None):
    """Primaire : symbole à gauche, TOPO au-dessus de GLONASS."""
    s = 0.7
    cap = CAP * s
    line_gap = 22
    h = cap * 2 + line_gap
    gap_sym = 38
    wg = word_width("GLONASS") * s
    w = h + gap_sym + wg
    body = (sym_at(ink, point, sat, 0, 0, h) + "\n"
            + word("TOPO", ink, h + gap_sym, 0, s) + "\n"
            + word("GLONASS", ink, h + gap_sym, cap + line_gap, s))
    return w, h, body


def lockup_h1(ink, point, sat):
    """Horizontale : symbole + TOPO GLONASS sur une ligne."""
    s = 0.62
    cap = CAP * s
    h = cap * 1.0 * 2.0  # symbole = 2 x hauteur de capitale
    gap_sym = 34
    wt = word_width("TOPO") * s
    wg = word_width("GLONASS") * s
    ww = WORD_GAP * s
    y = (h - cap) / 2
    body = (sym_at(ink, point, sat, 0, 0, h) + "\n"
            + word("TOPO", ink, h + gap_sym, y, s) + "\n"
            + word("GLONASS", ink, h + gap_sym + wt + ww, y, s))
    return h + gap_sym + wt + ww + wg, h, body


def lockup_v(ink, point, sat):
    """Verticale : symbole centré au-dessus de TOPO / GLONASS centrés."""
    s = 0.7
    cap = CAP * s
    wg = word_width("GLONASS") * s
    wt = word_width("TOPO") * s
    sym = 150
    gap = 34
    line_gap = 22
    w = max(wg, sym)
    h = sym + gap + cap * 2 + line_gap
    body = (sym_at(ink, point, sat, (w - sym) / 2, 0, sym) + "\n"
            + word("TOPO", ink, (w - wt) / 2, sym + gap, s) + "\n"
            + word("GLONASS", ink, (w - wg) / 2, sym + gap + cap + line_gap, s))
    return w, h, body


def logotype(ink, sat):
    """Secondaire : logotype seul, le point satellite se loge dans le G."""
    s = 1.0
    line_gap = 30
    wg = word_width("GLONASS")
    h = CAP * 2 + line_gap
    body = (word("TOPO", ink, 0, 0, s, sat=None) + "\n"
            + word("GLONASS", ink, 0, CAP + line_gap, s, sat=sat))
    return wg, h, body


def monogram(ink, sat):
    """TG : les deux lettres du logotype, le G porte le point satellite."""
    wt = GLYPHS["T"]()[1]
    wgl = GLYPHS["G"]()[1]
    gap = 20
    body = (word("T", ink, 0, 0, 1, gap=0) + "\n"
            + word("G", ink, wt + gap, 0, 1, gap=0, sat=sat))
    return wt + gap + wgl, CAP, body


def icon(bg, ring, point, sat):
    """Icône réseaux / app : symbole dans un carré arrondi, marge 20 %."""
    size = 240
    inner = symbol(ring, point, sat, 0, 0, 1.0)
    # symbole réduit à 60 % dans le carré
    k = 0.70
    off = (240 - SYM_SIZE * k) / 2 - SYM_MIN * k
    body = (f'<rect width="240" height="240" rx="54" fill="{bg}"/>\n'
            + symbol(ring, point, sat, off, off, k))
    return size, size, body


def write(folder, name, w, h, body, title, bg=None):
    defs = clip_def()
    if bg:
        body = f'<rect x="-6" y="-6" width="{f(w + 12)}" height="{f(h + 12)}" fill="{bg}"/>\n' + body
    with open(os.path.join(folder, name + ".svg"), "w", encoding="utf-8") as fh:
        fh.write(svg(w, h, body, title, defs))


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, "..", "SVG")
    os.makedirs(out, exist_ok=True)
    P = "topo-glonass_logo_"
    T = "TOPO GLONASS"

    w, h, b = lockup_h2(NAVY, NAVY, ORANGE);       write(out, P + "primaire_couleur", w, h, b, T)
    w, h, b = lockup_h2(CREME, CREME, ORANGE);     write(out, P + "primaire_fond-sombre", w, h, b, T, bg=NAVY)
    w, h, b = lockup_h2(BLACK, BLACK, BLACK);      write(out, P + "primaire_noir", w, h, b, T)
    w, h, b = lockup_h2(WHITE, WHITE, WHITE);      write(out, P + "primaire_blanc", w, h, b, T)
    w, h, b = lockup_h1(NAVY, NAVY, ORANGE);       write(out, P + "horizontale_couleur", w, h, b, T)
    w, h, b = lockup_v(NAVY, NAVY, ORANGE);        write(out, P + "verticale_couleur", w, h, b, T)
    w, h, b = logotype(NAVY, ORANGE);              write(out, P + "secondaire_logotype", w, h, b, T)
    w, h, b = monogram(NAVY, ORANGE);              write(out, P + "monogramme_couleur", w, h, b, "TG")
    s = 240
    sym_body = symbol(NAVY, NAVY, ORANGE, -SYM_MIN, -SYM_MIN, 1.0)
    write(out, P + "symbole_couleur", SYM_SIZE, SYM_SIZE, sym_body, T)
    sym_body = symbol(CREME, CREME, ORANGE, -SYM_MIN, -SYM_MIN, 1.0)
    write(out, P + "symbole_fond-sombre", SYM_SIZE, SYM_SIZE, sym_body, T, bg=NAVY)
    sym_body = symbol(BLACK, BLACK, BLACK, -SYM_MIN, -SYM_MIN, 1.0)
    write(out, P + "symbole_noir", SYM_SIZE, SYM_SIZE, sym_body, T)
    w, h, b = icon(NAVY, CREME, CREME, ORANGE);    write(out, P + "icone_reseaux", w, h, b, T)
    print("SVG écrits dans", os.path.normpath(out))


if __name__ == "__main__":
    main()
