#!/usr/bin/env python3
"""Charte graphique TOPO GLONASS : HTML A4 paysage (21 pages), puis PDF par Edge.

Les logos viennent des mêmes fonctions que les fichiers SVG (build_logo.py) :
rien n'est redessiné ici. Lancer : python build_charte.py -> charte.html
"""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def load(name, rel):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, rel))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


bl = load("build_logo", "../01_LOGO/source/build_logo.py")
bb = load("build_board", "../08_PRESENTATION/build_board.py")

SAT = bb.SAT
VERSION = "Version 1.0 · décembre 2026"


# --- Définitions de symboles (mêmes sources que la planche) -------------------
def defs():
    ink = "currentColor"
    extra = []
    w, h, b = bl.lockup_h1(ink, ink, SAT)
    extra.append(bb.sym("logo-1", w, h, b))
    # icône réseaux : toujours bleu nuit, crème et orange
    w, h, b = bl.icon(bl.NAVY, bl.CREME, bl.CREME, bl.ORANGE)
    extra.append(bb.sym("icon", w, h, b))
    # symbole fautif (satellite détaché) pour la page des interdits
    cx = cy = 120
    sx0, sy0 = bl.pt(cx, cy, bl.R, -55)
    bad = (f'<g transform="translate({-bl.SYM_MIN} {-bl.SYM_MIN})">'
           f'<path d="M{bl.f(sx0)} {bl.f(sy0)}A{bl.R} {bl.R} 0 1 0 {cx + bl.R} {cy}H{cx}" fill="none" '
           f'stroke="currentColor" stroke-width="{bl.SW_SYM}"/>'
           f'<circle cx="{cx}" cy="{cy}" r="15" fill="currentColor"/>'
           f'<circle cx="214" cy="212" r="12" style="fill:var(--accent)"/></g>')
    extra.append(bb.sym("mark-bad", bl.SYM_SIZE, bl.SYM_SIZE, bad))
    return bb.defs() + "\n" + "\n".join(extra)


# --- Étapes du concept (page 4) ----------------------------------------------
def step_svg(ring=True, bar=False, point=False, sat=False, color="var(--primary)"):
    cx = cy = 120
    sx0, sy0 = bl.pt(cx, cy, bl.R, -55)
    satx, saty = bl.pt(cx, cy, bl.R, -27)
    p = []
    if ring:
        end = f"{cx + bl.R} {cy}"
        p.append(f'<path d="M{bl.f(sx0)} {bl.f(sy0)}A{bl.R} {bl.R} 0 1 0 {end}" fill="none" stroke="{color}" '
                 f'stroke-width="{bl.SW_SYM}"/>')
    if bar:
        p.append(f'<path d="M{cx + bl.R} {cy}H{cx}" fill="none" stroke="{color}" stroke-width="{bl.SW_SYM}"/>')
    if point:
        p.append(f'<circle cx="{cx}" cy="{cy}" r="15" fill="{color}"/>')
    if sat:
        p.append(f'<circle cx="{bl.f(satx)}" cy="{bl.f(saty)}" r="12" fill="var(--accent)"/>')
    return (f'<svg viewBox="{bl.SYM_MIN} {bl.SYM_MIN} {bl.SYM_SIZE} {bl.SYM_SIZE}" width="170" height="170">'
            + "".join(p) + "</svg>")


# --- Zone de protection (page 8) ---------------------------------------------
def protection_svg():
    w, h, _ = bl.lockup_h2("c", "c", "c")
    x = h / 4
    pad = x + 40
    vw, vh = w + 2 * pad, h + 2 * pad
    return f'''<svg viewBox="{bl.f(-pad)} {bl.f(-pad)} {bl.f(vw)} {bl.f(vh)}" width="640" style="color:var(--primary)">
  <rect x="{bl.f(-x)}" y="{bl.f(-x)}" width="{bl.f(w + 2 * x)}" height="{bl.f(h + 2 * x)}" fill="none" stroke="var(--accent)" stroke-dasharray="5 5"/>
  <use href="#logo-h" x="-6" y="-6" width="{bl.f(w + 12)}" height="{bl.f(h + 12)}"/>
  <g fill="var(--accent)" fill-opacity=".18" stroke="var(--accent)" stroke-width=".8">
    <rect x="{bl.f(-x)}" y="{bl.f(h / 2 - x / 2)}" width="{bl.f(x)}" height="{bl.f(x)}"/>
    <rect x="{bl.f(w)}" y="{bl.f(h / 2 - x / 2)}" width="{bl.f(x)}" height="{bl.f(x)}"/>
    <rect x="{bl.f(w / 2 - x / 2)}" y="{bl.f(-x)}" width="{bl.f(x)}" height="{bl.f(x)}"/>
    <rect x="{bl.f(w / 2 - x / 2)}" y="{bl.f(h)}" width="{bl.f(x)}" height="{bl.f(x)}"/>
  </g>
  <g font-size="14" fill="var(--accent)" font-family="Inter,sans-serif" text-anchor="middle">
    <text x="{bl.f(-x / 2)}" y="{bl.f(h / 2 + 5)}">x</text><text x="{bl.f(w + x / 2)}" y="{bl.f(h / 2 + 5)}">x</text>
    <text x="{bl.f(w / 2)}" y="{bl.f(-x / 2 + 5)}">x</text><text x="{bl.f(w / 2)}" y="{bl.f(h + x / 2 + 5)}">x</text>
  </g>
</svg>'''


def board_snippets():
    t = bb.TEMPLATE
    a = t.index("<!-- Gilet de chantier -->")
    b = t.index("<!-- Cartouche de plan -->")
    c = t.index("</svg>", t.rindex("</svg>", 0, t.index('<p class="note">'))) + 6
    vest = t[a:b].replace('width="380"', 'width="250"')
    plan = t[b:c].replace(' width="360" style=', ' width="270" style=').replace('style="filter:drop-shadow(0 30px 40px rgba(0,0,0,.22))"', 'style="box-shadow:0 14px 26px -10px rgba(0,0,0,.3)"').replace("@@CONTOURS@@", bb.contour_lines())
    return vest, plan


def contour_motif(w=420, h=300, color="#B88B54"):
    out = []
    for i, (rx, ry) in enumerate([(24, 16), (50, 34), (78, 54), (108, 76), (140, 100), (172, 124)]):
        cx, cy = w * .5 + i * 2, h * .5 - i * 1.5
        out.append(f'<ellipse cx="{bl.f(cx)}" cy="{bl.f(cy)}" rx="{rx}" ry="{ry}" '
                   f'transform="rotate({-18 + i * 2.5} {bl.f(cx)} {bl.f(cy)})" fill="none" stroke="{color}" '
                   f'stroke-width="{1.4 if i % 4 == 3 else .8}"/>')
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">' + "".join(out) + "</svg>"


# --- Pages ---------------------------------------------------------------------
pages = []


def page(section, title, body, cls=""):
    pages.append((section, title, body, cls))


def tile(svg, cls="white", label="", note="", color="var(--primary)", extra=""):
    return (f'<figure class="tile {cls}" style="color:{color};{extra}"><div class="tv">{svg}</div>'
            f'<figcaption><b>{label}</b>{note}</figcaption></figure>')


# 1 Couverture
page("", "", f'''
<div class="cover"><svg width="760" height="183" style="color:var(--bg)"><use href="#logo-h"/></svg>
<p class="ct">Charte graphique</p><p class="cs">{VERSION}</p>
<p class="cn">Les noms, numéros, adresses et sites montrés dans les exemples sont fictifs.</p></div>''', "cov")

# 2 Introduction
page("Introduction", "À qui sert cette charte", f'''
<div class="two"><div>
<p>Cette charte explique comment utiliser le logo, les couleurs et les polices de TOPO GLONASS. Elle sert à toute personne qui crée un support : plan, devis, site, panneau, vêtement, publication.</p>
<p>Une règle domine toutes les autres : on prend les fichiers du dossier <b>01_LOGO</b>, on ne redessine jamais le logo. Les pages suivantes donnent les mesures exactes pour le placer, le réduire et l'associer aux couleurs.</p>
<p>En cas de doute sur un support qui n'est pas prévu ici, on garde le fond clair, le logo bleu nuit et beaucoup d'espace autour.</p>
<ol class="toc">
<li><span>Notre marque</span><i>3</i></li><li><span>Le logo</span><i>4</i></li><li><span>Les couleurs</span><i>12</i></li>
<li><span>La typographie</span><i>14</i></li><li><span>Éléments graphiques et ton</span><i>16</i></li>
<li><span>Applications</span><i>18</i></li><li><span>Fichiers et validation</span><i>21</i></li></ol></div>
<div class="art">{contour_motif(430, 420)}</div></div>''')

# 3 Notre marque
page("Notre marque", "Précise, rassurante, simple", '''
<div class="two"><div>
<h3>Positionnement</h3>
<p>Pour les propriétaires de terrain, TOPO GLONASS est le cabinet de topographie qui donne des limites sûres à leur parcelle, parce que chaque point est mesuré par satellite et vérifié sur le terrain.</p>
<h3>Valeurs</h3>
<ol class="vals"><li>L'exactitude avant la vitesse.</li><li>Des limites claires, pour éviter les litiges.</li><li>Un langage simple pour des gens qui ne sont pas techniciens.</li></ol>
</div><div>
<table class="tbl"><tr><th>Nous sommes</th><th>mais pas</th></tr>
<tr><td>Précis</td><td>froid</td></tr><tr><td>Rassurant</td><td>solennel</td></tr>
<tr><td>Technique</td><td>inaccessible</td></tr><tr><td>Terrien</td><td>folklorique</td></tr></table>
<div class="promise"><small>Promesse</small><p>Votre terrain, au centimètre près.</p></div></div></div>''')

# 4 Concept
page("Le logo", "Le point fixé", f'''
<p class="lead">Le G de GLONASS est dessiné comme un viseur : un cercle ouvert, une barre qui va droit au point exact, un satellite dans l'ouverture.</p>
<div class="steps">
<div>{step_svg(True)}<b>1. Le cercle</b><span>Le G, ouvert sur 55°. Il évoque l'horizon et l'objectif d'un instrument.</span></div>
<div>{step_svg(True, True, True)}<b>2. Le point exact</b><span>La barre mène au point plein : la position mesurée sur le terrain.</span></div>
<div>{step_svg(True, True, True, True)}<b>3. Le satellite</b><span>Le disque orange se loge dans l'ouverture. Il fixe le point : c'est la signature.</span></div></div>
<p class="note2">Dans le logotype, le G reprend le même geste. Quand le symbole est absent, le satellite se place dans l'ouverture du G.</p>''')

# 5 Primaire
page("Le logo", "Le logo primaire", '''
<div class="two"><div class="hero1"><svg width="440" height="106" style="color:var(--primary)"><use href="#logo-h"/></svg></div>
<div><p>Le symbole à gauche, TOPO au-dessus de GLONASS à droite. C'est la version à utiliser par défaut, sur fond clair.</p>
<p>Le symbole est aussi haut que les deux lignes du nom. Le satellite orange est la seule touche de couleur vive.</p>
<p>Fichier : <b>topo-glonass_logo_primaire_couleur.svg</b></p></div></div>''')

# 6 Variantes
page("Le logo", "Les variantes", '''
<div class="g4">''' + "".join([
    tile('<svg width="200" height="48"><use href="#logo-h"/></svg>', "white", "Primaire", "Usage par défaut."),
    tile('<svg width="130" height="120"><use href="#logo-v"/></svg>', "white", "Verticale", "Affiches, formats carrés."),
    tile('<svg width="220" height="42"><use href="#logo-1"/></svg>', "white", "Horizontale", "En-têtes, signatures."),
    tile('<svg width="190" height="100"><use href="#logotype"/></svg>', "white", "Logotype seul", "Quand le symbole fait doublon."),
    tile('<svg width="90" height="90"><use href="#mark"/></svg>', "white", "Symbole", "Avatar, motif, tampon."),
    tile('<svg width="120" height="64"><use href="#tg"/></svg>', "white", "Monogramme TG", "Broderie, petits formats."),
    tile('<svg width="90" height="90"><use href="#icon"/></svg>', "light", "Icône réseaux", "Profils, application."),
    tile('<svg width="200" height="48"><use href="#logo-h"/></svg>', "prim", "Fond sombre", "Sur bleu nuit ou photo sombre.", "var(--bg)"),
]) + '</div>')

# 7 Construction
page("Le logo", "Construction et grille", f'''
<div class="two"><div class="art">{bb.construction_svg().replace('width="640" height="640"', 'width="470" height="470"')}</div>
<div><h3>Le symbole</h3><p>Boîte de 240 unités, centre au milieu. Cercle de rayon 88, trait de 15. Point central de rayon 15. Satellite de rayon 12, placé à 27° au-dessus de la barre. Ouverture du cercle : 55°.</p>
<h3>Le logotype</h3><p>Lettres tracées à la main : hauteur de capitale 100, trait 14, extrémités plates, espace de 24 entre les lettres. Aucune police n'est nécessaire pour l'afficher.</p>
<p>Le dessin est produit par un seul programme (<b>build_logo.py</b>) : toutes les variantes en dérivent.</p></div></div>''')

# 8 Zone de protection
page("Le logo", "Zone de protection", f'''
<div class="two"><div class="art">{protection_svg().replace('width="640"', 'width="560"')}</div>
<div><p>Un espace libre entoure toujours le logo. Il vaut <b>x</b>, soit un quart de la hauteur du symbole, sur les quatre côtés.</p>
<p>Rien n'entre dans cette zone : ni texte, ni bord de page, ni autre logo, ni photo chargée.</p>
<p>La même règle vaut pour le symbole seul, le logotype seul et le monogramme.</p></div></div>''')

# 9 Tailles minimales
page("Le logo", "Tailles minimales", '''
<div class="g4">
<figure class="tile white"><div class="tv" style="height:110px"><svg style="width:25mm;color:var(--primary)" viewBox="0 0 100 24"><use href="#logo-h" width="100" height="24"/></svg></div><figcaption><b>Impression</b>25 mm de large pour le logo primaire.</figcaption></figure>
<figure class="tile white"><div class="tv" style="height:110px"><svg width="120" height="29" style="color:var(--primary)"><use href="#logo-h"/></svg></div><figcaption><b>Écran</b>120 px de large pour le logo primaire.</figcaption></figure>
<figure class="tile white"><div class="tv" style="height:110px;gap:18px"><svg width="16" height="16" style="color:var(--primary)"><use href="#mark"/></svg><svg width="32" height="32" style="color:var(--primary)"><use href="#mark"/></svg></div><figcaption><b>Symbole seul</b>16 px au minimum (favicon), 32 px pour un confort de lecture.</figcaption></figure>
<figure class="tile white"><div class="tv" style="height:110px"><svg width="32" height="32"><use href="#icon"/></svg></div><figcaption><b>Icône réseaux</b>32 px au minimum. En dessous, utiliser le symbole seul.</figcaption></figure>
</div>
<p class="note2">Les tailles ci-dessus sont montrées à l'échelle réelle. En dessous du minimum, les lettres s'épaississent et le satellite se confond avec le cercle.</p>''')

# 10 Versions couleur
page("Le logo", "Versions couleur", '''
<div class="g3">''' + "".join([
    tile('<svg width="230" height="55"><use href="#logo-h"/></svg>', "white", "Couleur sur fond clair", "Version de référence."),
    tile('<svg width="230" height="55"><use href="#logo-h"/></svg>', "prim", "Crème sur bleu nuit", "Fond sombre ou photo sombre.", "var(--bg)"),
    tile('<svg width="230" height="55"><use href="#logo-h"/></svg>', "white", "Noir 100 %", "Fax, tampon, gravure, presse.", "#000", "--sat:#000;"),
    tile('<svg width="230" height="55"><use href="#logo-h"/></svg>', "dark", "Blanc 100 %", "Fond noir ou couleur foncée.", "#fff", "--sat:#fff;"),
    tile('<svg width="100" height="100"><use href="#mark"/></svg>', "ocre", "Symbole sur ocre", "Encre sur aplat ocre.", "var(--dark)", "--sat:var(--dark);"),
    tile('<svg width="100" height="100"><use href="#mark"/></svg>', "orange", "Symbole sur orange", "Bleu nuit, satellite de même teinte.", "var(--primary)", "--sat:var(--primary);"),
]) + '</div><p class="note2">En version noire ou blanche, le satellite prend la couleur du reste : il ne reste jamais orange seul.</p>')

# 11 Interdits
bad = lambda svg, label, style="", cls="white": (
    f'<figure class="tile bad {cls}"><div class="tv"><div style="{style}">{svg}</div></div>'
    f'<span class="x"></span><figcaption><b>{label}</b></figcaption></figure>')
page("Le logo", "Ce qu'il ne faut pas faire", '<div class="g3">' + "".join([
    bad('<svg width="210" height="50" style="color:var(--primary)"><use href="#logo-h"/></svg>', "Déformer", "transform:scale(1.35,.7)"),
    bad('<svg width="210" height="50" style="color:#2a9d3f;--sat:#7b2cbf"><use href="#logo-h"/></svg>', "Changer les couleurs"),
    bad('<svg width="210" height="50" style="color:var(--primary)"><use href="#logo-h"/></svg>', "Ajouter une ombre", "filter:drop-shadow(5px 6px 4px rgba(0,0,0,.45))"),
    bad('<svg width="210" height="50" style="color:var(--primary)"><use href="#logo-h"/></svg>', "Pivoter", "transform:rotate(-14deg)"),
    bad('<svg width="90" height="90" style="color:var(--primary)"><use href="#mark-bad"/></svg>', "Séparer le satellite"),
    bad('<svg width="210" height="50" style="color:var(--primary)"><use href="#logo-h"/></svg>', "Poser sur un fond chargé",
        "padding:14px;background:repeating-linear-gradient(45deg,#e8602c 0 8px,#2a9d8f 8px 16px,#e9c46a 16px 24px)"),
]) + '</div>')

# 12 Couleurs
page("Les couleurs", "La palette", '''
<div class="swatches">
<div style="flex:4;background:var(--primary);color:#fff"><b>Bleu nuit</b>Primaire<br>#14283F<br>RGB 20 40 63<br>CMYK 68 37 0 75</div>
<div style="flex:2;background:var(--secondary);color:var(--dark)"><b>Ocre</b>Secondaire<br>#B88B54<br>RGB 184 139 84<br>CMYK 0 24 54 28</div>
<div style="flex:1.4;background:var(--accent);color:var(--dark)"><b>Orange borne</b>Accent<br>#E8602C<br>RGB 232 96 44<br>CMYK 0 59 81 9</div>
<div style="flex:1.4;background:var(--dark);color:#fff"><b>Encre</b>Texte<br>#1B1F24<br>RGB 27 31 36<br>CMYK 25 14 0 86</div>
<div style="flex:1.4;background:var(--steel);color:#fff"><b>Acier</b>Texte secondaire<br>#59636F<br>RGB 89 99 111<br>CMYK 20 11 0 56</div>
<div style="flex:1.4;background:var(--light)"><b>Sable</b>Fond<br>#E7E1D3<br>RGB 231 225 211<br>CMYK 0 3 9 9</div>
<div style="flex:1.4;background:var(--bg);box-shadow:inset 0 0 0 1px #0002"><b>Crème</b>Fond<br>#F7F4EC<br>RGB 247 244 236<br>CMYK 0 1 4 3</div></div>
<p class="note2">Le CMYK est une conversion mathématique sans profil ICC : à faire valider par l'imprimeur (profil FOGRA39 conseillé). Pantone : le plus proche est à choisir sur nuancier, aucune référence n'est donnée ici.</p>''')

# 13 Proportions et contrastes
page("Les couleurs", "Proportions et paires de texte", '''
<div class="prop"><div style="flex:40;background:var(--primary);color:#fff">Bleu nuit 40 %</div><div style="flex:35;background:var(--bg);box-shadow:inset 0 0 0 1px #0002">Crème et sable 35 %</div><div style="flex:12;background:var(--secondary)">Ocre 12 %</div><div style="flex:8;background:var(--dark);color:#fff">Encre 8 %</div><div style="flex:5;background:var(--accent)">5 %</div></div>
<div class="two" style="margin-top:22px"><table class="tbl"><tr><th>Paire autorisée</th><th>Contraste</th><th>Pour</th></tr>
<tr><td>Encre sur crème</td><td>15,07 : 1</td><td>texte courant</td></tr>
<tr><td>Bleu nuit sur crème</td><td>13,6 : 1</td><td>titres, logo</td></tr>
<tr><td>Acier sur crème</td><td>5,56 : 1</td><td>légendes</td></tr>
<tr><td>Ocre sur bleu nuit</td><td>4,88 : 1</td><td>texte clair sur fond sombre</td></tr>
<tr><td>Encre sur orange</td><td>4,84 : 1</td><td>boutons</td></tr></table>
<table class="tbl"><tr><th>À éviter</th><th>Contraste</th><th>Pourquoi</th></tr>
<tr><td>Orange sur crème</td><td>3,11 : 1</td><td>gros titres seulement</td></tr>
<tr><td>Ocre sur crème</td><td>2,79 : 1</td><td>jamais pour du texte</td></tr>
<tr><td>Acier sur bleu nuit</td><td>2,45 : 1</td><td>illisible</td></tr>
<tr><td>Ocre sur orange</td><td>1,12 : 1</td><td>aucune lecture</td></tr></table></div>''')

# 14 Typographie
page("Typographie", "Deux familles", '''
<div class="two"><div style="font-family:var(--display)"><div class="aa">Aa</div><small>JOST · 400 / 500 / 600 · licence OFL</small>
<p class="alpha" style="font-weight:500">ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>abcdefghijklmnopqrstuvwxyz<br>0123456789 &amp; @ € FCFA % ( ) ! ?</p>
<p class="use">Titres, chiffres mis en avant, légendes de plan.</p></div>
<div><div class="aa" style="font-family:var(--body);font-weight:500">Aa</div><small>INTER · 400 / 500 / 600 · licence OFL</small>
<p class="alpha" style="font-family:var(--body)">ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>abcdefghijklmnopqrstuvwxyz<br>0123456789 &amp; @ € FCFA % ( ) ! ?</p>
<p class="use">Textes courants, tableaux, devis, interface.</p></div></div>
<p class="note2">Web : <code>font-family: 'Jost', 'Century Gothic', system-ui, sans-serif</code> pour les titres, <code>'Inter', system-ui, sans-serif</code> pour le texte. Le logotype n'est pas une police : on utilise toujours les fichiers.</p>''')

# 15 Hiérarchie
page("Typographie", "Hiérarchie", '''
<table class="tbl hier"><tr><th>Niveau</th><th>Police</th><th>Graisse</th><th>Taille web</th><th>Interligne</th><th>Exemple</th></tr>
<tr><td>H1</td><td>Jost</td><td>500</td><td>56 px</td><td>1,1</td><td style="font:500 30px/1.1 Jost">Plan de bornage</td></tr>
<tr><td>H2</td><td>Jost</td><td>500</td><td>36 px</td><td>1,2</td><td style="font:500 24px/1.2 Jost">Les limites de la parcelle</td></tr>
<tr><td>H3</td><td>Inter</td><td>600</td><td>22 px</td><td>1,3</td><td style="font:600 18px/1.3 Inter">Points relevés sur le terrain</td></tr>
<tr><td>Texte</td><td>Inter</td><td>400</td><td>17 px</td><td>1,55</td><td style="font:400 15px/1.5 Inter">Chaque borne est mesurée deux fois.</td></tr>
<tr><td>Légende</td><td>Inter</td><td>500</td><td>13 px</td><td>1,4</td><td style="font:500 12px/1.4 Inter;letter-spacing:.02em;color:var(--steel)">Exemple · Échelle 1/500</td></tr></table>
<p class="note2">Titres en bleu nuit, texte en encre, légendes en acier. Pas de texte en orange ou en ocre sur fond clair. Tailles d'impression : texte courant 10 à 11 pt minimum.</p>''')

# 16 Éléments graphiques
page("Éléments graphiques", "Courbes de niveau, point et filets", f'''
<div class="two"><div class="art">{contour_motif(420, 330)}</div>
<div><h3>Courbes de niveau</h3><p>Lignes fines ocre, de 0,8 à 1,4 px, qui encerclent un point. Elles servent de fond sur les couvertures et les cartouches. Jamais derrière du texte courant.</p>
<h3>Le point orange</h3><p>Un petit disque orange marque l'essentiel : un repère sur un plan, un chiffre clé, un bouton.</p>
<h3>Photo et illustration</h3><p>Terrain en lumière rasante, instruments en gros plan, équipes en gilet orange, cadres droits. Pas de globe ni de satellite de banque d'images. Illustrations : plans, coupes, courbes fines.</p></div></div>''')

# 17 Ton
page("Éléments graphiques", "Le ton", '''
<div class="two"><div><h3>Trois principes</h3>
<ol class="vals"><li>Dire le chiffre exact, avec son unité.</li><li>Parler simple : un mot technique s'explique une fois.</li><li>Rassurer sans promettre l'impossible.</li></ol>
<table class="tbl" style="margin-top:14px"><tr><th>À employer</th><th>À éviter</th></tr><tr><td>borne, limite, parcelle, plan, repère, mesure</td><td>solutions innovantes, révolutionnaire, de pointe, leader</td></tr></table></div>
<div><h3>Avant, après</h3>
<div class="ba"><small>Avant</small><p>Nous offrons des solutions topographiques innovantes et de pointe.</p></div>
<div class="ba ok"><small>Après</small><p>Nous posons les bornes de votre parcelle et vous remettons un plan.</p></div>
<p class="note2">Exemple de ton. À adapter aux prestations réellement proposées.</p></div></div>''')

# 18 Papeterie
page("Applications", "Papeterie", '''
<div class="apps"><div><div class="mock card1 prim" style="color:var(--bg)"><svg width="72" height="72"><use href="#mark"/></svg><small>TOPO-GLONASS.EXEMPLE</small></div>
<div class="mock card1 white" style="color:var(--primary);margin-top:14px"><svg width="170" height="41"><use href="#logo-h"/></svg><div class="cc"><b>Prénom NOM</b><br>Géomètre-topographe<br>+228 00 00 00 00</div></div>
<p class="cap">Carte de visite 85 × 55 mm, fond perdu 3 mm, zone de sécurité 4 mm. Recto bleu nuit, verso blanc.</p></div>
<div><div class="mock a4" style="color:var(--primary)"><svg width="150" height="36"><use href="#logo-h"/></svg><div class="lines"><i></i><i></i><i></i><i></i></div></div>
<p class="cap">En-tête A4, marges 20 à 25 mm. Pied de page avec mentions légales (RCCM, NIF, adresse) si elles sont fournies.</p></div>
<div><div class="mock env" style="color:var(--primary)"><svg width="150" height="36"><use href="#logo-h"/></svg><span style="display:block;height:5px;width:60px;background:var(--secondary);margin-top:60px"></span></div>
<p class="cap">Enveloppe DL 110 × 220 mm. Signature e-mail : 600 px de large au maximum, logo en PNG, texte en vrai texte.</p></div></div>''')

# 19 Digital
page("Applications", "Numérique", '''
<div class="apps2"><div><div class="mock site"><div class="sh" style="color:var(--primary)"><svg width="140" height="34"><use href="#logo-h"/></svg><small>Services · Contact</small></div><div class="sb"><p>Votre terrain, au centimètre près.</p></div></div>
<p class="cap">Site : logo horizontal en en-tête, 120 px de large au minimum.</p></div>
<div class="ico"><div class="av"><svg width="64" height="64"><use href="#mark"/></svg></div><p class="cap">Profil 400 × 400 px, affiché en cercle : marge de 20 %.</p>
<div class="appi"><svg width="92" height="92"><use href="#icon"/></svg></div><p class="cap">Icône d'application 1024 × 1024 px, sans transparence.</p></div>
<div class="ico"><div class="banner" style="color:var(--bg)"><svg width="230" height="55"><use href="#logo-h"/></svg></div><p class="cap">Bannière LinkedIn 1584 × 396 px. Logo au centre, hors des 150 px de chaque bord.</p>
<div class="post"><svg width="64" height="64" style="color:var(--bg)"><use href="#mark"/></svg></div><p class="cap">Publication 1080 × 1080 px. Favicon : 32 et 16 px, depuis le symbole.</p></div></div>''')

# 20 Terrain
vest, plan = board_snippets()
page("Applications", "Terrain et plans", f'''
<div class="apps3"><div>{vest}<p class="cap">Gilet orange : symbole de 7 à 9 cm de large, côté cœur, en bleu nuit. Le nom complet peut figurer dans le dos.</p></div>
<div><div class="badge1"><div class="bh"><svg width="52" height="52" style="color:var(--bg)"><use href="#mark"/></svg></div><div class="bp"></div><b>Prénom NOM</b><small>Géomètre-topographe</small></div>
<p class="cap">Badge CR80 85,6 × 54 mm : photo, nom, fonction, logo.</p></div>
<div>{plan}<p class="cap">Cartouche de plan : logo en bas à gauche, contours ocre, points de repère en orange.</p></div></div>
<p class="note2">Véhicule : logo lisible à 30 m, grands aplats de bleu nuit, numéro de téléphone en gros caractères, aucun petit texte.</p>''')

# 21 Fichiers
page("Fichiers", "Fichiers et validation", '''
<div class="two"><div><pre class="tree">BRAND_IDENTITY/
├─ 01_LOGO/
│  ├─ SVG/                   12 fichiers vectoriels
│  ├─ PNG_transparent/       512 px, favicons 32 et 16 px
│  ├─ PNG_haute_resolution/  3000 px
│  └─ source/build_logo.py   source unique du dessin
├─ 02_COLOR_PALETTE/         palette.md, .json, .svg
├─ 07_BRAND_GUIDELINES/      stratégie, charte (PDF)
└─ 08_PRESENTATION/          planche de présentation</pre></div>
<div><h3>Nommer un fichier</h3><p><b>topo-glonass_logo_primaire_couleur.svg</b><br>nom de marque, objet, variante, version de couleur.</p>
<h3>Quel format choisir</h3><p>SVG pour l'impression et le web. PNG transparent pour les présentations. PNG 3000 px pour les grands formats.</p>
<h3>Validation</h3><p>Tout nouveau support passe par une personne désignée avant diffusion.<br><b>[Nom et contact à compléter]</b></p></div></div>''')


# --- CSS et assemblage ---------------------------------------------------------
CSS = r"""
@page{size:297mm 210mm;margin:0}
:root{--primary:#14283F;--secondary:#B88B54;--accent:#E8602C;--dark:#1B1F24;--steel:#59636F;--light:#E7E1D3;--bg:#F7F4EC;--white:#fff;
--display:'Jost','Century Gothic',system-ui,sans-serif;--body:'Inter',system-ui,sans-serif}
*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{background:#888;font-family:var(--body);color:var(--dark);-webkit-font-smoothing:antialiased}
.page{width:297mm;height:210mm;background:var(--bg);position:relative;overflow:hidden;page-break-after:always;break-after:page;
 padding:15mm 17mm 14mm;display:flex;flex-direction:column;margin:0 auto}
.page.cov{background:var(--primary);color:var(--bg);justify-content:center;align-items:center;text-align:center;padding:0}
.head{display:flex;justify-content:space-between;font-size:10px;letter-spacing:.14em;text-transform:uppercase;font-weight:600;color:var(--steel);margin-bottom:6mm}
h2{font-family:var(--display);font-weight:500;font-size:34px;line-height:1.1;letter-spacing:-.01em;margin-bottom:6mm;color:var(--primary)}
h3{font-family:var(--display);font-weight:500;font-size:19px;margin:12px 0 5px;color:var(--primary)}
h3:first-child{margin-top:0}
p{font-size:13.5px;line-height:1.55;margin-bottom:9px;max-width:600px}
.lead{font-size:18px;line-height:1.5;max-width:760px;margin-bottom:10mm;font-family:var(--display)}
.foot{position:absolute;left:17mm;right:17mm;bottom:8mm;display:flex;justify-content:space-between;font-size:9.5px;color:var(--steel)}
.body{flex:1;min-height:0}
.two{display:grid;grid-template-columns:1fr 1fr;gap:12mm;align-items:start}
.art{display:flex;align-items:center;justify-content:center}
.g4{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}.g3{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.tile{border-radius:10px;overflow:hidden;position:relative;display:flex;flex-direction:column;background:var(--white)}
.tile.prim{background:var(--primary)}.tile.dark{background:var(--dark)}.tile.light{background:var(--light)}
.tile.ocre{background:var(--secondary)}.tile.orange{background:var(--accent)}
.tv{height:138px;display:flex;align-items:center;justify-content:center;padding:10px}
.g3 .tv{height:150px}
figcaption{padding:0 14px 14px;font-size:12px;line-height:1.4;opacity:.92}figcaption b{display:block;font-size:13px;margin-bottom:2px}
.tile.bad .tv{height:150px}
.tile.bad .x{position:absolute;inset:0;background:linear-gradient(to top right,transparent calc(50% - 1.5px),rgba(27,31,36,.55) 50%,transparent calc(50% + 1.5px));pointer-events:none}
.tile.bad figcaption{color:var(--dark)}
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.steps div{display:flex;flex-direction:column;align-items:flex-start;gap:6px;background:var(--white);border-radius:10px;padding:18px}
.steps b{font-family:var(--display);font-size:18px;margin-top:6px;color:var(--primary)}.steps span{font-size:12.5px;line-height:1.45}
.note2{font-size:12px;color:var(--steel);margin-top:7mm;max-width:900px}
.hero1{background:var(--white);border-radius:12px;display:flex;align-items:center;justify-content:center;height:300px}
.tbl{border-collapse:collapse;width:100%;font-size:12.5px;background:var(--white)}
.tbl th{text-align:left;font-size:10.5px;letter-spacing:.08em;text-transform:uppercase;color:var(--steel);padding:8px 10px;border-bottom:1.5px solid var(--primary)}
.tbl td{padding:8px 10px;border-bottom:1px solid #0001}
.hier td:last-child{white-space:nowrap}
.vals{margin:0 0 0 18px;font-size:13.5px;line-height:1.6}
.promise{margin-top:14px;background:var(--primary);color:var(--bg);border-radius:10px;padding:18px 20px}
.promise small{color:var(--bg);opacity:.75;font-size:10px;letter-spacing:.12em;text-transform:uppercase}
.promise p{font-family:var(--display);font-size:24px;line-height:1.2;margin:6px 0 0}
.toc{list-style:none;margin-top:12px;max-width:420px}.toc li{display:flex;justify-content:space-between;border-bottom:1px solid #0002;padding:6px 0;font-size:13px}
.toc i{font-style:normal;color:var(--steel)}
.swatches{display:flex;height:105mm;border-radius:12px;overflow:hidden}
.swatches div{padding:14px;display:flex;flex-direction:column;justify-content:flex-end;font-size:11px;line-height:1.5}
.swatches b{font-size:13px;text-transform:uppercase;letter-spacing:.06em}
.prop{display:flex;height:22mm;border-radius:10px;overflow:hidden;font-size:11px;font-weight:600}
.prop div{padding:10px;display:flex;align-items:flex-end}
.aa{font-size:118px;line-height:1}small{font-size:10.5px;letter-spacing:.06em;color:var(--steel)}
.alpha{font-size:17px;line-height:1.5;margin-top:10px;max-width:none}.use{font-size:12px;color:var(--steel)}
code{font-family:ui-monospace,Consolas,monospace;font-size:11.5px;background:#0000000d;padding:1px 4px;border-radius:3px}
.ba{background:var(--white);border-radius:10px;padding:12px 16px;margin-bottom:10px;border-left:4px solid var(--steel)}
.ba.ok{border-left-color:var(--primary)}.ba p{margin:4px 0 0;font-size:14px}
.cover{display:flex;flex-direction:column;align-items:center}.ct{font-family:var(--display);font-size:34px;letter-spacing:.24em;text-transform:uppercase;margin-top:30mm;max-width:none}
.cs{font-size:13px;opacity:.7;letter-spacing:.1em;margin-top:4mm;max-width:none}.cn{position:absolute;bottom:14mm;font-size:11px;opacity:.6;max-width:none}
.apps{display:grid;grid-template-columns:1.1fr 1fr 1fr;gap:10mm;align-items:start}
.mock{box-shadow:0 14px 26px -10px rgba(0,0,0,.3);background:var(--white)}
.card1{width:240px;height:155px;border-radius:5px;padding:16px;display:flex;flex-direction:column;justify-content:space-between}.card1.prim{background:var(--primary)}
.card1 small{color:inherit;opacity:.7;font-size:9px}.cc{font-size:10px;line-height:1.5;color:var(--dark)}
.a4{width:195px;height:276px;padding:18px}.lines{margin-top:50px}.lines i{display:block;height:5px;background:#0002;margin-bottom:8px;border-radius:2px}
.env{width:260px;height:130px;padding:16px}
.cap{font-size:11.5px;line-height:1.45;color:var(--steel);margin-top:10px;max-width:260px}
.apps2{display:grid;grid-template-columns:1.2fr .8fr 1fr;gap:10mm;align-items:start}
.site{width:100%;height:210px;border-radius:8px;overflow:hidden;background:var(--bg)}.sh{display:flex;justify-content:space-between;align-items:center;padding:12px 16px}
.sb{background:var(--primary);color:var(--bg);padding:34px 18px;height:140px}.sb p{font-family:var(--display);font-size:22px;line-height:1.15;margin:0;max-width:230px}
.ico .av{width:100px;height:100px;border-radius:50%;background:var(--primary);color:var(--bg);display:flex;align-items:center;justify-content:center}
.appi{margin-top:14px;width:92px;height:92px;border-radius:21px;overflow:hidden;box-shadow:0 10px 20px -8px rgba(0,0,0,.35)}
.banner{height:70px;background:var(--primary);display:flex;align-items:center;justify-content:center;border-radius:6px}
.post{margin-top:14px;width:120px;height:120px;background:var(--primary);display:flex;align-items:center;justify-content:center;border-radius:4px}
.apps3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10mm;align-items:start}.apps3>div{display:flex;flex-direction:column;align-items:center}
.badge1{width:150px;height:238px;border-radius:9px;background:var(--white);box-shadow:0 14px 26px -10px rgba(0,0,0,.3);text-align:center;overflow:hidden}
.badge1 .bh{background:var(--primary);padding:14px;display:flex;justify-content:center}.badge1 .bp{width:60px;height:60px;border-radius:50%;background:var(--light);margin:14px auto 8px}
.badge1 b{display:block;font-size:12px}.badge1 small{font-size:9.5px}
.tree{font-family:ui-monospace,Consolas,monospace;font-size:12px;line-height:1.55;background:var(--white);border-radius:10px;padding:16px 18px;white-space:pre}
"""


def build():
    out = []
    total = len(pages)
    for i, (section, title, body, cls) in enumerate(pages, 1):
        if cls == "cov":
            out.append(f'<section class="page cov">{body}</section>')
            continue
        out.append(f'<section class="page"><div class="head"><span>TOPO GLONASS · Charte graphique</span><span>{section}</span></div>'
                   f'<h2>{title}</h2><div class="body">{body}</div>'
                   f'<div class="foot"><span>{VERSION}</span><span>{i} / {total}</span></div></section>')
    return f'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><title>TOPO GLONASS : charte graphique</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Jost:wght@400;500;600&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
{defs()}
</defs></svg>
{"".join(out)}
</body></html>'''


if __name__ == "__main__":
    path = os.path.join(HERE, "charte.html")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(build())
    print(path, len(pages), "pages")
