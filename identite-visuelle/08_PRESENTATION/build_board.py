#!/usr/bin/env python3
"""Assemble la planche de présentation TOPO GLONASS (HTML, 1600 px).

Le logo n'est jamais redessiné ici : les <symbol> sont produits par les mêmes
fonctions que les fichiers SVG (01_LOGO/source/build_logo.py).
Lancer : python build_board.py  -> planche.html
"""
import importlib.util
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "build_logo", os.path.join(HERE, "..", "01_LOGO", "source", "build_logo.py"))
bl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bl)

SAT = "var(--sat,var(--accent))"


def fix(s):
    return s.replace(f'fill="{SAT}"', f'style="fill:{SAT}"')


def sym(id_, w, h, body):
    return (f'<symbol id="{id_}" viewBox="-6 -6 {bl.f(w + 12)} {bl.f(h + 12)}">'
            f'{fix(body)}</symbol>')


def defs():
    ink = "currentColor"
    parts = [f'<clipPath id="cap"><rect x="-20" y="0" width="3000" height="{bl.CAP}"/></clipPath>']
    body = bl.symbol(ink, ink, SAT, -bl.SYM_MIN, -bl.SYM_MIN, 1.0)
    parts.append(sym("mark", bl.SYM_SIZE, bl.SYM_SIZE, body))
    w, h, b = bl.lockup_h2(ink, ink, SAT);  parts.append(sym("logo-h", w, h, b))
    w, h, b = bl.lockup_v(ink, ink, SAT);   parts.append(sym("logo-v", w, h, b))
    w, h, b = bl.logotype(ink, SAT);        parts.append(sym("logotype", w, h, b))
    w, h, b = bl.monogram(ink, SAT);        parts.append(sym("tg", w, h, b))
    return "\n".join(parts)


def contour_lines():
    """Courbes de niveau décoratives (plan de la section 08)."""
    out = []
    for i, (rx, ry) in enumerate([(30, 20), (60, 42), (92, 66), (126, 92), (162, 120), (200, 150)]):
        cx, cy = 175 + i * 3, 150 - i * 2
        rot = -18 + i * 2.5
        out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" transform="rotate({rot} {cx} {cy})" '
                   f'fill="none" stroke="#B88B54" stroke-width="{1.4 if i % 5 == 4 else .8}"/>')
    return "\n".join(out)


def construction_svg():
    """Construction du symbole : cercle, axes, point, zone de protection."""
    size = 400
    k = size / bl.SYM_SIZE
    cx = cy = 350
    unit = size / 4
    ox = cx - 120 * k
    oy = cy - 120 * k
    ring_r = bl.R * k
    sx, sy = bl.pt(cx, cy, ring_r, -27)
    ax, ay = bl.pt(cx, cy, ring_r, -55)
    return f'''<svg viewBox="0 0 700 700" width="640" height="640">
  <defs><pattern id="g" width="25" height="25" patternUnits="userSpaceOnUse"><path d="M25 0H0V25" fill="none" stroke="#000" stroke-opacity=".08"/></pattern></defs>
  <rect width="700" height="700" fill="url(#g)"/>
  <rect x="{cx - size / 2 - unit}" y="{cy - size / 2 - unit}" width="{size + 2 * unit}" height="{size + 2 * unit}" fill="none" stroke="var(--accent)" stroke-dasharray="6 6"/>
  <rect x="{cx - size / 2}" y="{cy - size / 2}" width="{size}" height="{size}" fill="none" stroke="var(--accent)" stroke-width=".8" stroke-opacity=".6"/>
  <g style="color:var(--primary)" transform="translate({bl.f(ox)} {bl.f(oy)}) scale({bl.f(k)})">{fix(bl.symbol("currentColor", "currentColor", SAT, 0, 0, 1.0))}</g>
  <circle cx="{cx}" cy="{cy}" r="{bl.f(ring_r)}" fill="none" stroke="var(--accent)" stroke-width=".9"/>
  <circle cx="{cx}" cy="{cy}" r="{bl.f(ring_r + bl.SW_SYM * k / 2)}" fill="none" stroke="var(--accent)" stroke-width=".6" stroke-opacity=".6"/>
  <circle cx="{cx}" cy="{cy}" r="{bl.f(ring_r - bl.SW_SYM * k / 2)}" fill="none" stroke="var(--accent)" stroke-width=".6" stroke-opacity=".6"/>
  <line x1="{cx - size / 2 - unit}" y1="{cy}" x2="{cx + size / 2 + unit}" y2="{cy}" stroke="var(--accent)" stroke-width=".8"/>
  <line x1="{cx}" y1="{cy - size / 2 - unit}" x2="{cx}" y2="{cy + size / 2 + unit}" stroke="var(--accent)" stroke-width=".8"/>
  <line x1="{cx}" y1="{cy}" x2="{bl.f(sx)}" y2="{bl.f(sy)}" stroke="var(--accent)" stroke-width=".8" stroke-dasharray="3 4"/>
  <line x1="{cx}" y1="{cy}" x2="{bl.f(ax)}" y2="{bl.f(ay)}" stroke="var(--accent)" stroke-width=".8" stroke-dasharray="3 4"/>
  <text x="{cx - size / 2 - unit + 8}" y="{cy - size / 2 - unit + 20}" font-size="14" fill="var(--accent)">x = ¼ de la hauteur du symbole</text>
  <text x="{cx - 36}" y="{cy + 62}" font-size="13" fill="var(--accent)">point exact</text>
  <line x1="{bl.f(sx + 12)}" y1="{bl.f(sy)}" x2="{cx + size / 2 + 8}" y2="{bl.f(sy)}" stroke="var(--accent)" stroke-width=".6"/>
  <text x="{cx + size / 2 + 12}" y="{bl.f(sy + 4)}" font-size="13" fill="var(--accent)">satellite · 27°</text>
  <line x1="{bl.f(ax)}" y1="{bl.f(ay)}" x2="{cx + size / 2 + 8}" y2="{bl.f(ay)}" stroke="var(--accent)" stroke-width=".6"/>
  <text x="{cx + size / 2 + 12}" y="{bl.f(ay + 4)}" font-size="13" fill="var(--accent)">ouverture 55°</text>
</svg>'''


TEMPLATE = r'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>TOPO GLONASS — Brand Identity</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Jost:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root{
  --primary:#14283F; --secondary:#B88B54; --accent:#E8602C;
  --dark:#1B1F24; --steel:#59636F; --light:#E7E1D3; --bg:#F7F4EC; --white:#FFFFFF;
  --display:'Jost', 'Century Gothic', system-ui, sans-serif; --body:'Inter', system-ui, sans-serif;
  --shadow:0 30px 60px -20px rgba(0,0,0,.25);
}
*{box-sizing:border-box;margin:0;padding:0}
body{background:var(--bg);color:var(--dark);font-family:var(--body);-webkit-font-smoothing:antialiased}
.board{width:1600px;margin:0 auto}
section{padding:120px 80px;position:relative}
.eyebrow{font-size:13px;letter-spacing:.14em;text-transform:uppercase;font-weight:600;opacity:.6;margin-bottom:16px}
h2{font-family:var(--display);font-weight:500;font-size:56px;line-height:1.1;margin-bottom:56px;letter-spacing:-.01em}
.grid{display:grid;gap:24px}
.tile{border-radius:16px;display:flex;align-items:center;justify-content:center;aspect-ratio:4/3}
.dark{background:var(--dark);color:var(--white)}
.prim{background:var(--primary);color:var(--white)}
.light{background:var(--light)}
.white{background:var(--white)}
small{font-size:12px;letter-spacing:.06em;opacity:.7}
.hero{height:900px;display:flex;flex-direction:column;align-items:center;justify-content:center;background:var(--primary);color:var(--bg)}
.hero .tagline{margin-top:40px;font-size:20px;letter-spacing:.2em;text-transform:uppercase;opacity:.85}
.swatches{display:flex;height:420px;border-radius:16px;overflow:hidden}
.sw{padding:24px;display:flex;flex-direction:column;justify-content:flex-end;font-size:13px;line-height:1.6}
.sw b{font-size:15px;text-transform:uppercase;letter-spacing:.08em}
.aa{font-size:220px;line-height:1}
.alpha{font-size:28px;line-height:1.5;word-break:break-all}
.device{background:#111;border-radius:24px;padding:18px;box-shadow:var(--shadow)}
.screen{background:var(--bg);border-radius:8px;overflow:hidden;height:100%}
.phone{width:300px;height:620px;border-radius:44px;padding:14px}
.phone .screen{border-radius:32px}
.card{width:425px;height:275px;border-radius:6px;box-shadow:var(--shadow);padding:32px;display:flex;flex-direction:column;justify-content:space-between}
.letter{width:420px;height:594px;background:var(--white);box-shadow:var(--shadow);padding:40px;font-size:11px}
.env{width:550px;height:275px;background:var(--white);box-shadow:var(--shadow);padding:28px}
.badge{width:270px;height:428px;border-radius:14px;background:var(--white);box-shadow:var(--shadow);overflow:hidden;text-align:center}
.grain::after{content:"";position:absolute;inset:0;pointer-events:none;opacity:.04;
  background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='200' height='200'%3E%3Cfilter id='n'%3E%3CfeTurbulence baseFrequency='.9'/%3E%3C/filter%3E%3Crect width='200' height='200' filter='url(%23n)'/%3E%3C/svg%3E")}
.note{padding:40px 80px;font-size:13px;opacity:.6}
</style>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
@@DEFS@@
</defs></svg>

<div class="board">

<!-- 01 HERO -->
<section class="hero grain">
  <svg width="900" height="217" style="color:var(--bg)"><use href="#logo-h"/></svg>
  <p class="tagline">Votre terrain, au centimètre près</p>
</section>

<!-- 02 VARIANTES -->
<section>
  <p class="eyebrow">02 — Logo Variations</p>
  <h2>Un système, plusieurs voix.</h2>
  <div class="grid" style="grid-template-columns:repeat(3,1fr)">
    <div class="tile white" style="color:var(--primary)"><svg width="380" height="92"><use href="#logo-h"/></svg></div>
    <div class="tile light" style="color:var(--primary)"><svg width="260" height="240"><use href="#logo-v"/></svg></div>
    <div class="tile prim" style="color:var(--bg)"><svg width="380" height="92"><use href="#logo-h"/></svg></div>
    <div class="tile dark" style="color:var(--white)"><svg width="260" height="140"><use href="#tg"/></svg></div>
    <div class="tile white" style="color:#000;--sat:#000"><svg width="380" height="92"><use href="#logo-h"/></svg></div>
    <div class="tile" style="background:var(--secondary);color:var(--dark);--sat:var(--dark)"><svg width="170" height="170"><use href="#mark"/></svg></div>
  </div>
  <p style="margin-top:28px;font-size:14px;opacity:.65">Primaire · Verticale · Fond sombre · Monogramme · Monochrome noir · Symbole sur ocre. Le logotype seul (secondaire) et l'icône réseaux complètent le jeu, dans <code>01_LOGO</code>.</p>
</section>

<!-- 03 CONSTRUCTION -->
<section class="white">
  <p class="eyebrow">03 — Logo Construction</p>
  <h2>Géométrie &amp; zone de protection.</h2>
  <div class="grid" style="grid-template-columns:1.3fr 1fr;align-items:center;gap:48px">
    @@CONSTRUCTION@@
    <div style="font-size:18px;line-height:1.7">
      <p><b>Concept</b> — le G de GLONASS est un viseur : un cercle, une barre qui va droit au point exact, et un satellite qui se loge dans l'ouverture.</p>
      <p style="margin-top:16px"><b>Unité x</b> — ¼ de la hauteur du symbole.</p>
      <p><b>Zone de protection</b> — x sur les 4 côtés, du symbole comme du logotype.</p>
      <p><b>Taille minimale</b> — impression 25 mm de large · écran 120 px · symbole seul 16 px · icône réseaux 32 px.</p>
      <p style="margin-top:16px"><b>Interdits</b> — déformer, changer les couleurs, ajouter une ombre, pivoter, séparer le satellite du cercle, placer sur un fond chargé.</p>
    </div>
  </div>
</section>

<!-- 04 TYPOGRAPHIE -->
<section>
  <p class="eyebrow">04 — Typography</p>
  <h2>Un tracé géométrique, une lecture facile.</h2>
  <div class="grid" style="grid-template-columns:1fr 1fr;gap:64px">
    <div style="font-family:var(--display)">
      <div class="aa" style="font-weight:500">Aa</div><p style="margin:16px 0"><small>TITRES — JOST · 400 / 500 / 600 · OFL</small></p>
      <p class="alpha" style="font-weight:500">ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>abcdefghijklmnopqrstuvwxyz<br>0123456789 &amp;@€ FCFA %!?</p>
    </div>
    <div style="font-family:var(--body)">
      <div class="aa" style="font-weight:500">Aa</div><p style="margin:16px 0"><small>TEXTE — INTER · 400 / 500 / 600 · OFL</small></p>
      <p class="alpha">ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>abcdefghijklmnopqrstuvwxyz<br>0123456789 &amp;@€ FCFA %!?</p>
    </div>
  </div>
  <p style="margin-top:40px;font-size:20px;max-width:900px;line-height:1.6">Le logotype est dessiné sur mesure, en traits constants (hauteur de capitale 100, trait 14). Jost partage la même géométrie (cercles parfaits, branches nettes) pour les titres ; Inter assure la lecture des textes et des chiffres de bornage.</p>
</section>

<!-- 05 COULEURS -->
<section class="white">
  <p class="eyebrow">05 — Color Palette</p>
  <h2>Une palette tenue.</h2>
  <div class="swatches">
    <div class="sw" style="flex:4;background:var(--primary);color:#fff"><b>Primaire · bleu nuit</b>#14283F<br>RGB 20 40 63<br>CMYK 68 37 0 75</div>
    <div class="sw" style="flex:2;background:var(--secondary);color:var(--dark)"><b>Secondaire · ocre</b>#B88B54<br>RGB 184 139 84<br>CMYK 0 24 54 28</div>
    <div class="sw" style="flex:1.2;background:var(--accent);color:var(--dark)"><b>Accent · orange borne</b>#E8602C<br>RGB 232 96 44<br>CMYK 0 59 81 9</div>
    <div class="sw" style="flex:1.4;background:var(--dark);color:#fff"><b>Encre</b>#1B1F24<br>RGB 27 31 36<br>CMYK 25 14 0 86</div>
    <div class="sw" style="flex:1.4;background:var(--steel);color:#fff"><b>Acier</b>#59636F<br>RGB 89 99 111<br>CMYK 20 11 0 56</div>
    <div class="sw" style="flex:1.4;background:var(--light)"><b>Sable</b>#E7E1D3<br>RGB 231 225 211<br>CMYK 0 3 9 9</div>
    <div class="sw" style="flex:1.4;background:var(--bg);border-left:1px solid #0001"><b>Fond</b>#F7F4EC<br>RGB 247 244 236<br>CMYK 0 1 4 3</div>
  </div>
  <p style="margin-top:28px;font-size:15px;line-height:1.7;max-width:1100px">Paires de texte validées : encre / fond 15,07:1 · primaire / fond 13,6:1 · acier / fond 5,56:1 · ocre / primaire 4,88:1. L'orange sert au point et aux repères (jamais en petit texte sur fond clair : 3,11:1). CMYK approximatif, à valider chez l'imprimeur.</p>
</section>

<!-- 06 DIGITAL -->
<section class="light">
  <p class="eyebrow">06 — Digital</p>
  <h2>Pensée pour l'écran.</h2>
  <div style="display:flex;gap:48px;align-items:flex-end">
    <div class="device" style="width:820px;height:520px"><div class="screen">
      <div style="display:flex;justify-content:space-between;align-items:center;padding:20px 32px;color:var(--primary)"><svg width="190" height="46"><use href="#logo-h"/></svg><small>Services · Réalisations · Contact</small></div>
      <div style="background:var(--primary);color:var(--bg);padding:56px 32px;height:240px"><p style="font-family:var(--display);font-weight:500;font-size:40px;max-width:520px;line-height:1.15">Votre terrain, au centimètre près.</p><p style="margin-top:18px;font-size:15px;opacity:.8;max-width:420px">Bornage, plans et implantation. Texte d'exemple.</p></div>
      <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:16px;padding:24px 32px"><div class="tile white" style="aspect-ratio:3/2"></div><div class="tile white" style="aspect-ratio:3/2"></div><div class="tile white" style="aspect-ratio:3/2"></div></div>
    </div></div>
    <div class="device phone"><div class="screen" style="text-align:center;padding-top:60px">
      <div style="width:110px;height:110px;border-radius:50%;background:var(--primary);color:var(--bg);margin:0 auto;display:flex;align-items:center;justify-content:center"><svg width="70" height="70"><use href="#mark"/></svg></div>
      <p style="margin-top:14px;font-weight:600">topoglonass</p><small>[Bio d'exemple]</small>
      <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:3px;margin-top:24px">
        <div style="aspect-ratio:1;background:var(--primary)"></div><div style="aspect-ratio:1;background:var(--secondary)"></div><div style="aspect-ratio:1;background:var(--light)"></div>
        <div style="aspect-ratio:1;background:var(--light)"></div><div style="aspect-ratio:1;background:var(--accent)"></div><div style="aspect-ratio:1;background:var(--primary)"></div>
      </div>
    </div></div>
    <div style="width:180px;height:180px;border-radius:40px;background:var(--primary);color:var(--bg);display:flex;align-items:center;justify-content:center;box-shadow:var(--shadow)"><svg width="124" height="124"><use href="#mark"/></svg></div>
  </div>
</section>

<!-- 07 PAPETERIE -->
<section class="grain" style="background:#D9D4CA">
  <p class="eyebrow">07 — Stationery</p>
  <h2>Le papier aussi parle.</h2>
  <div style="display:flex;gap:48px;align-items:flex-start;flex-wrap:wrap">
    <div class="letter"><svg width="200" height="48" style="color:var(--primary)"><use href="#logo-h"/></svg>
      <div style="margin-top:80px;line-height:2;opacity:.5">Kpalimé, le [date]<br><br>Objet : …<br>████████████ ██████ █████████<br>██████ ████████████ ██████</div></div>
    <div style="display:flex;flex-direction:column;gap:32px">
      <div class="card prim" style="color:var(--bg);transform:rotate(-4deg)"><svg width="90" height="90"><use href="#mark"/></svg><small>TOPO-GLONASS.EXEMPLE</small></div>
      <div class="card white" style="transform:rotate(2deg)"><svg width="210" height="51" style="color:var(--primary)"><use href="#logo-h"/></svg>
        <div style="font-size:12px;line-height:1.6"><b>Prénom NOM</b><br>Géomètre-topographe<br>+228 00 00 00 00 · contact@topo-glonass.exemple</div></div>
    </div>
    <div class="env"><svg width="190" height="46" style="color:var(--primary)"><use href="#logo-h"/></svg><div style="height:6px;background:var(--secondary);width:80px;margin-top:150px"></div></div>
  </div>
</section>

<!-- 08 MAQUETTES -->
<section>
  <p class="eyebrow">08 — Brand in Use</p>
  <h2>Sur le terrain et sur le plan.</h2>
  <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:32px;align-items:center;justify-items:center">
    <div style="position:relative;padding-top:80px">
      <div style="position:absolute;top:0;left:50%;width:36px;height:120px;margin-left:-18px;background:var(--primary)"></div>
      <div class="badge" style="position:relative"><div style="background:var(--primary);color:var(--bg);padding:24px"><svg width="70" height="70"><use href="#mark"/></svg></div>
        <div style="width:110px;height:110px;border-radius:50%;background:var(--light);margin:24px auto"></div><b>Prénom NOM</b><br><small>Géomètre-topographe</small></div>
    </div>
    <!-- Gilet de chantier -->
    <svg viewBox="0 0 400 420" width="380">
      <defs><clipPath id="vest"><path d="M120 20 L170 20 L200 90 L230 20 L280 20 L300 110 L320 400 L80 400 L100 110 Z"/></clipPath></defs>
      <path d="M120 20 L170 20 L200 90 L230 20 L280 20 L300 110 L320 400 L80 400 L100 110 Z" fill="var(--accent)"/>
      <g clip-path="url(#vest)" fill="var(--light)">
        <rect x="60" y="300" width="300" height="26"/>
        <rect x="128" y="0" width="20" height="420"/>
        <rect x="252" y="0" width="20" height="420"/>
      </g>
      <g style="color:var(--primary);--sat:var(--primary)"><svg x="182" y="120" width="58" height="58"><use href="#mark"/></svg></g>
      <path d="M170 20 L200 90 L230 20" fill="none" stroke="var(--primary)" stroke-width="5" stroke-linejoin="round"/>
    </svg>
    <!-- Cartouche de plan -->
    <svg viewBox="0 0 360 420" width="360" style="filter:drop-shadow(0 30px 40px rgba(0,0,0,.22))">
      <rect width="360" height="420" fill="#fff"/>
      <rect x="14" y="14" width="332" height="392" fill="none" stroke="var(--primary)" stroke-width="1.5"/>
      <g transform="translate(0 20)" clip-path="url(#plan)">@@CONTOURS@@</g>
      <defs><clipPath id="plan"><rect x="15" y="15" width="330" height="250"/></clipPath></defs>
      <polygon points="120,110 230,92 262,170 168,214 112,172" fill="none" stroke="var(--primary)" stroke-width="2"/>
      <g fill="var(--accent)"><rect x="116" y="106" width="8" height="8"/><rect x="226" y="88" width="8" height="8"/><rect x="258" y="166" width="8" height="8"/><rect x="164" y="210" width="8" height="8"/><rect x="108" y="168" width="8" height="8"/></g>
      <rect x="14" y="290" width="332" height="116" fill="none" stroke="var(--primary)" stroke-width="1.5"/>
      <line x1="150" y1="290" x2="150" y2="406" stroke="var(--primary)"/>
      <line x1="14" y1="348" x2="346" y2="348" stroke="var(--primary)"/>
      <svg x="28" y="302" width="108" height="26" style="color:var(--primary)"><use href="#logo-h"/></svg>
      <text x="28" y="372" font-size="11" fill="var(--steel)" font-family="Inter,sans-serif">PLAN DE BORNAGE</text>
      <text x="28" y="392" font-size="10" fill="var(--steel)" font-family="Inter,sans-serif">Exemple · Échelle 1/500</text>
      <text x="164" y="312" font-size="10" fill="var(--steel)" font-family="Inter,sans-serif">Parcelle n° 000 (exemple)</text>
      <text x="164" y="332" font-size="10" fill="var(--steel)" font-family="Inter,sans-serif">Kpalimé · Togo</text>
      <text x="164" y="372" font-size="10" fill="var(--steel)" font-family="Inter,sans-serif">Dressé par : Prénom NOM</text>
      <g stroke="var(--primary)" stroke-width="2"><line x1="164" y1="392" x2="244" y2="392"/><line x1="164" y1="387" x2="164" y2="397"/><line x1="204" y1="389" x2="204" y2="395"/><line x1="244" y1="387" x2="244" y2="397"/></g>
      <text x="252" y="396" font-size="9" fill="var(--steel)" font-family="Inter,sans-serif">0   20 m</text>
    </svg>
  </div>
</section>

<p class="note">Noms, adresses, numéros et sites d'exemple : aucune coordonnée réelle n'a été fournie. Planche générée à partir de <code>01_LOGO/source/build_logo.py</code>.</p>
</div>
</body>
</html>
'''


def main():
    html = (TEMPLATE.replace("@@DEFS@@", defs())
            .replace("@@CONSTRUCTION@@", construction_svg())
            .replace("@@CONTOURS@@", contour_lines()))
    out = os.path.join(HERE, "planche.html")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(html)
    print(out)


if __name__ == "__main__":
    main()
