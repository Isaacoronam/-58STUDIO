#!/usr/bin/env python3
"""Genera los SVG originales de Chamibot para +58Studio.

Uso: python social/tools/build_chamibot.py
Salida: shared/58studio-growth/assets/brand/chamibot/*.svg
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "shared" / "58studio-growth" / "assets" / "brand" / "chamibot"
OUT.mkdir(parents=True, exist_ok=True)

INK = "#171412"
CREAM = "#F4EBDD"
PAPER = "#FAF5ED"
ORANGE = "#F28C22"
RED = "#A8202B"
DEEP = "#71131D"

W, H = 420, 480


def arm(points, claw_angle, accent=ORANGE, front=True):
    """Brazo tubular con hombro, codo y pinza. points: [(x,y), ...] de 2 o 3 puntos."""
    shoulder = points[0]
    elbow = points[1]
    hand = points[-1]
    d = " ".join(f"{'M' if i == 0 else 'L'} {x} {y}" for i, (x, y) in enumerate(points))
    parts = [
        f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/>',
        f'<path d="{d}" fill="none" stroke="{CREAM}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>',
    ]
    for cx, cy, r, inner in [(shoulder[0], shoulder[1], 21, accent), (elbow[0], elbow[1], 17, accent)]:
        parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{CREAM}" stroke="{INK}" stroke-width="9"/>')
        parts.append(f'<circle cx="{cx}" cy="{cy}" r="6" fill="{inner}" stroke="none"/>')
    parts.append(
        f'<g transform="translate({hand[0]},{hand[1]}) rotate({claw_angle})">'
        f'<path d="M0 0 C-27 5 -33 31 -22 48 C-17 31 -10 23 0 18" fill="{CREAM}" stroke="{INK}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<path d="M0 0 C27 5 33 31 22 48 C17 31 10 23 0 18" fill="{CREAM}" stroke="{INK}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<circle cx="0" cy="0" r="19" fill="{CREAM}" stroke="{INK}" stroke-width="9"/>'
        f'<circle cx="0" cy="0" r="7" fill="{accent}" stroke="none"/>'
        f"</g>"
    )
    return "".join(parts)


POSE_ARMS = {
    "neutral": {
        "left": ([(112, 258), (72, 320), (82, 380)], 8),
        "right": ([(308, 258), (348, 320), (338, 380)], -8),
        "mouth": f'<path d="M192 170 Q210 184 228 170" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>',
        "eyes": "normal",
    },
    "saluda": {
        "left": ([(112, 258), (72, 320), (82, 380)], 8),
        "right": ([(308, 258), (354, 224), (384, 160)], -138),
        "mouth": f'<path d="M190 168 Q210 188 230 168" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>',
        "eyes": "normal",
    },
    "senala": {
        "left": ([(112, 258), (72, 320), (82, 380)], 8),
        "right": ([(308, 258), (360, 272), (398, 250)], -98),
        "mouth": f'<path d="M194 172 Q210 180 226 170" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>',
        "eyes": "look-right",
    },
    "piensa": {
        "left": ([(112, 258), (72, 320), (82, 380)], 8),
        "right": ([(308, 258), (368, 322), (314, 206)], 172),
        "mouth": f'<path d="M196 174 Q210 174 224 174" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>',
        "eyes": "look-up",
    },
    "alerta": {
        "left": ([(112, 258), (62, 214), (44, 158)], 136),
        "right": ([(308, 258), (358, 214), (376, 158)], -136),
        "mouth": f'<circle cx="210" cy="176" r="9" fill="{INK}" stroke="none"/>',
        "eyes": "wide",
    },
    "celebra": {
        "left": ([(112, 258), (66, 208), (54, 146)], 158),
        "right": ([(308, 258), (354, 208), (366, 146)], -158),
        "mouth": f'<path d="M186 164 Q210 192 234 164 Z" fill="{INK}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>',
        "eyes": "happy",
    },
}


def eyes_svg(kind):
    lx, rx, cy = 170, 250, 142
    if kind == "happy":
        return (
            f'<path d="M144 146 Q170 120 196 146" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>'
            f'<path d="M224 146 Q250 120 276 146" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>'
        )
    if kind == "wide":
        return (
            f'<circle cx="{lx}" cy="{cy}" r="30" fill="{PAPER}" stroke="{INK}" stroke-width="8"/>'
            f'<circle cx="{lx}" cy="{cy}" r="17" fill="{ORANGE}" stroke="{INK}" stroke-width="7"/>'
            f'<circle cx="{lx+2}" cy="{cy-3}" r="5" fill="{INK}" stroke="none"/>'
            f'<circle cx="{rx}" cy="{cy}" r="30" fill="{PAPER}" stroke="{INK}" stroke-width="8"/>'
            f'<circle cx="{rx}" cy="{cy}" r="17" fill="{ORANGE}" stroke="{INK}" stroke-width="7"/>'
            f'<circle cx="{rx+2}" cy="{cy-3}" r="5" fill="{INK}" stroke="none"/>'
        )
    dx, dy = (0, 0)
    if kind == "look-right":
        dx = 6
    if kind == "look-up":
        dy = -6
    return (
        f'<circle cx="{lx}" cy="{cy}" r="27" fill="{PAPER}" stroke="{INK}" stroke-width="8"/>'
        f'<circle cx="{lx+dx}" cy="{cy+dy}" r="14" fill="{ORANGE}" stroke="{INK}" stroke-width="7"/>'
        f'<circle cx="{lx+dx+5}" cy="{cy+dy-5}" r="4" fill="{INK}" stroke="none"/>'
        f'<circle cx="{rx}" cy="{cy}" r="27" fill="{PAPER}" stroke="{INK}" stroke-width="8"/>'
        f'<circle cx="{rx+dx}" cy="{cy+dy}" r="14" fill="{ORANGE}" stroke="{INK}" stroke-width="7"/>'
        f'<circle cx="{rx+dx+5}" cy="{cy+dy-5}" r="4" fill="{INK}" stroke="none"/>'
    )


def concept_a(pose="neutral"):
    spec = POSE_ARMS[pose]
    left = spec["left"]
    right = spec["right"]
    spark = ""
    if pose == "celebra":
        spark = (
            f'<g stroke="{ORANGE}" stroke-width="8" stroke-linecap="round">'
            f'<path d="M56 88v22 M45 99h22"/><path d="M364 76v18 M355 85h18"/>'
            f'<path d="M332 384v16 M324 392h16" stroke="{RED}"/>'
            f"</g>"
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="Chamibot, mascota de +58Studio">
<title>Chamibot</title>
<ellipse cx="210" cy="456" rx="148" ry="16" fill="{INK}" opacity="0.10"/>
{spark}
<g stroke="{INK}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round">
  <!-- antenas -->
  <path d="M156 76 L136 34" fill="none"/>
  <path d="M264 76 L284 34" fill="none"/>
  <circle cx="132" cy="26" r="14" fill="{ORANGE}"/>
  <circle cx="288" cy="26" r="14" fill="{ORANGE}"/>
  <!-- ruedas -->
  <circle cx="136" cy="394" r="58" fill="{CREAM}"/>
  <circle cx="136" cy="394" r="27" fill="{ORANGE}"/>
  <circle cx="136" cy="394" r="8" fill="{INK}" stroke="none"/>
  <path d="M136 352v9 M136 427v9 M94 394h9 M169 394h9" stroke-width="6" fill="none"/>
  <circle cx="284" cy="394" r="58" fill="{CREAM}"/>
  <circle cx="284" cy="394" r="27" fill="{ORANGE}"/>
  <circle cx="284" cy="394" r="8" fill="{INK}" stroke="none"/>
  <path d="M284 352v9 M284 427v9 M242 394h9 M317 394h9" stroke-width="6" fill="none"/>
  <!-- cuello y torso -->
  <rect x="182" y="198" width="56" height="42" rx="16" fill="#E8DCC8"/>
  <rect x="112" y="226" width="196" height="152" rx="56" fill="{CREAM}"/>
  <path d="M127 324 Q210 342 293 324" fill="none" stroke-width="7"/>
  <rect x="156" y="256" width="108" height="56" rx="28" fill="{INK}" stroke-width="7"/>
  <text x="210" y="295" text-anchor="middle" font-family="Arial Black, Arial, sans-serif" font-size="33" font-weight="900" fill="{CREAM}" stroke="none" letter-spacing="-1">+58</text>
  <circle cx="136" cy="352" r="6" fill="{ORANGE}" stroke-width="4"/>
  <circle cx="284" cy="352" r="6" fill="{ORANGE}" stroke-width="4"/>
  <!-- orejas -->
  <circle cx="86" cy="145" r="28" fill="{CREAM}"/>
  <circle cx="86" cy="145" r="10" fill="{ORANGE}" stroke-width="5"/>
  <circle cx="334" cy="145" r="28" fill="{CREAM}"/>
  <circle cx="334" cy="145" r="10" fill="{ORANGE}" stroke-width="5"/>
  <!-- cabeza -->
  <rect x="94" y="70" width="232" height="146" rx="66" fill="{CREAM}"/>
  <rect x="120" y="96" width="180" height="94" rx="44" fill="{PAPER}" stroke-width="7"/>
  <g>{eyes_svg(spec["eyes"])}</g>
  {spec["mouth"]}
</g>
{arm(left[0], left[1], accent=ORANGE)}
{arm(right[0], right[1], accent=ORANGE)}
</svg>
'''


def concept_b():
    """Concepto B: Chamibot compacto, cabeza grande, una antena y ruedas pequeñas."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="Chamibot concepto B, compacto">
<title>Chamibot — concepto B</title>
<ellipse cx="210" cy="452" rx="138" ry="16" fill="{INK}" opacity="0.10"/>
<g stroke="{INK}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round">
  <path d="M210 82 L210 42" fill="none"/><circle cx="210" cy="30" r="16" fill="{ORANGE}"/>
  <circle cx="122" cy="402" r="52" fill="{CREAM}"/><circle cx="122" cy="402" r="24" fill="{ORANGE}"/><circle cx="122" cy="402" r="8" fill="{INK}" stroke="none"/>
  <circle cx="298" cy="402" r="52" fill="{CREAM}"/><circle cx="298" cy="402" r="24" fill="{ORANGE}"/><circle cx="298" cy="402" r="8" fill="{INK}" stroke="none"/>
  <rect x="140" y="288" width="140" height="92" rx="42" fill="{CREAM}"/>
  <rect x="170" y="308" width="80" height="42" rx="21" fill="{INK}" stroke-width="6"/>
  <text x="210" y="337" text-anchor="middle" font-family="Arial Black, Arial, sans-serif" font-size="25" font-weight="900" fill="{CREAM}" stroke="none">+58</text>
  <circle cx="70" cy="170" r="34" fill="{ORANGE}"/><circle cx="70" cy="170" r="14" fill="{CREAM}" stroke-width="6"/>
  <circle cx="350" cy="170" r="34" fill="{ORANGE}"/><circle cx="350" cy="170" r="14" fill="{CREAM}" stroke-width="6"/>
  <rect x="64" y="64" width="292" height="228" rx="104" fill="{CREAM}"/>
  <rect x="98" y="104" width="224" height="148" rx="72" fill="{PAPER}" stroke-width="8"/>
  <circle cx="164" cy="172" r="42" fill="{PAPER}" stroke-width="9"/><circle cx="164" cy="172" r="21" fill="{ORANGE}" stroke-width="8"/><circle cx="172" cy="162" r="6" fill="{INK}" stroke="none"/>
  <circle cx="256" cy="172" r="42" fill="{PAPER}" stroke-width="9"/><circle cx="256" cy="172" r="21" fill="{ORANGE}" stroke-width="8"/><circle cx="264" cy="162" r="6" fill="{INK}" stroke="none"/>
  <path d="M182 222 Q210 244 238 222" fill="none" stroke-width="9"/>
  <path d="M148 292 Q192 330 160 384" fill="none" stroke-width="10"/>
  <path d="M272 292 Q228 330 260 384" fill="none" stroke-width="10"/>
  <circle cx="160" cy="384" r="17" fill="{CREAM}" stroke-width="8"/>
  <circle cx="260" cy="384" r="17" fill="{CREAM}" stroke-width="8"/>
</g>
</svg>
'''


def concept_c():
    """Concepto C: Chamibot cápsula, pantalla facial y chispa naranja."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="Chamibot concepto C, cápsula">
<title>Chamibot — concepto C</title>
<ellipse cx="210" cy="456" rx="118" ry="14" fill="{INK}" opacity="0.10"/>
<g stroke="{INK}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round">
  <path d="M246 66 L282 26" fill="none"/><path d="M282 26 l16 -2 l-7 15" fill="{ORANGE}"/>
  <path d="M174 70 L152 38" fill="none"/><circle cx="148" cy="32" r="11" fill="{ORANGE}"/>
  <circle cx="128" cy="398" r="50" fill="{CREAM}"/><circle cx="128" cy="398" r="23" fill="{RED}"/><circle cx="128" cy="398" r="8" fill="{INK}" stroke="none"/>
  <circle cx="292" cy="398" r="50" fill="{CREAM}"/><circle cx="292" cy="398" r="23" fill="{RED}"/><circle cx="292" cy="398" r="8" fill="{INK}" stroke="none"/>
  <rect x="126" y="212" width="168" height="202" rx="84" fill="{CREAM}"/>
  <rect x="150" y="252" width="120" height="82" rx="28" fill="{PAPER}" stroke-width="7"/>
  <circle cx="186" cy="286" r="17" fill="{ORANGE}" stroke-width="7"/><circle cx="186" cy="286" r="5" fill="{INK}" stroke="none"/>
  <circle cx="234" cy="286" r="17" fill="{ORANGE}" stroke-width="7"/><circle cx="234" cy="286" r="5" fill="{INK}" stroke="none"/>
  <path d="M184 306 Q210 324 236 306" fill="none" stroke-width="7"/>
  <text x="210" y="384" text-anchor="middle" font-family="Arial Black, Arial, sans-serif" font-size="30" font-weight="900" fill="{INK}" stroke="none">+58</text>
  <rect x="94" y="86" width="232" height="152" rx="62" fill="{CREAM}"/>
  <rect x="116" y="110" width="188" height="102" rx="46" fill="{INK}" stroke-width="7"/>
  <circle cx="166" cy="158" r="22" fill="{PAPER}" stroke-width="7"/><circle cx="166" cy="158" r="9" fill="{ORANGE}" stroke-width="5"/>
  <circle cx="254" cy="158" r="22" fill="{PAPER}" stroke-width="7"/><circle cx="254" cy="158" r="9" fill="{ORANGE}" stroke-width="5"/>
  <path d="M190 188 Q210 200 230 188" fill="none" stroke="{ORANGE}" stroke-width="7"/>
  <path d="M124 246 Q82 286 84 348" fill="none" stroke-width="10"/>
  <circle cx="84" cy="348" r="16" fill="{CREAM}" stroke-width="8"/>
  <path d="M296 246 Q342 240 364 196" fill="none" stroke-width="10"/>
  <circle cx="364" cy="196" r="16" fill="{CREAM}" stroke-width="8"/>
  <path d="M364 196 L388 168 M364 196 L392 200" fill="none" stroke-width="9"/>
</g>
</svg>
'''


def main():
    for pose in POSE_ARMS:
        (OUT / f"chamibot-{pose}.svg").write_text(concept_a(pose), encoding="utf-8")
    (OUT / "chamibot.svg").write_text(concept_a("saluda"), encoding="utf-8")
    (OUT / "chamibot-concepto-a.svg").write_text(concept_a("neutral"), encoding="utf-8")
    (OUT / "chamibot-concepto-b.svg").write_text(concept_b(), encoding="utf-8")
    (OUT / "chamibot-concepto-c.svg").write_text(concept_c(), encoding="utf-8")

    # Hoja de vista previa (para revisión visual y PNG)
    cards = []
    for pose in POSE_ARMS:
        cards.append(f'<figure><img src="chamibot-{pose}.svg" alt="Chamibot {pose}"><figcaption>{pose}</figcaption></figure>')
    html = f'''<!doctype html><html lang="es"><head><meta charset="utf-8">
<style>
@font-face{{font-family:"Archivo";src:url("../../../../../web/assets/fonts/archivo-latin-normal.woff2") format("woff2");font-weight:100 900;font-display:swap}}
@font-face{{font-family:"IBM Plex Mono";src:url("../../../../../web/assets/fonts/ibm-plex-mono-latin-normal.woff2") format("woff2");font-weight:100 700}}
@font-face{{font-family:"Fraunces";src:url("../../../../../web/assets/fonts/fraunces-latin-normal.woff2") format("woff2");font-weight:100 900;font-style:normal}}
*{{box-sizing:border-box}}body{{margin:0;background:{INK};color:{CREAM};font-family:"Archivo",sans-serif;padding:44px 48px}}
h1{{font-family:"Fraunces",serif;font-size:54px;font-weight:600;margin:0 0 6px;letter-spacing:-.02em}}h1 em{{color:{ORANGE}}}
p.lead{{font-family:"IBM Plex Mono",monospace;font-size:16px;letter-spacing:.08em;text-transform:uppercase;color:#c8bba9;margin:0 0 30px}}
.concepts{{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-bottom:34px}}
.concept{{background:{CREAM};border-radius:28px;padding:18px 20px 14px;color:{INK};text-align:center;position:relative}}
.concept img{{height:300px;width:auto;display:block;margin:0 auto}}
.concept h2{{margin:4px 0 4px;font-size:24px;letter-spacing:-.02em}}
.concept p{{margin:0;font-size:15px;line-height:1.35;color:#4a4038}}
.badge{{position:absolute;top:14px;left:14px;background:{ORANGE};color:{INK};font-family:"IBM Plex Mono",monospace;font-size:14px;font-weight:700;padding:6px 10px;border-radius:99px}}
.poses{{display:grid;grid-template-columns:repeat(6,1fr);gap:14px}}
figure{{margin:0;background:#221e1b;border-radius:22px;padding:22px 8px 12px;text-align:center}}
figure img{{height:190px;width:auto;display:block;margin:0 auto 8px}}
figcaption{{font-family:"IBM Plex Mono",monospace;font-size:14px;color:#d9cbb8}}
</style></head><body>
<h1>Chamibot <em>— mascota original de +58Studio</em></h1>
<p class="lead">Concepto A recomendado para el piloto · paleta crema / carbón / naranja / rojo · línea 10 px</p>
<div class="concepts">
  <div class="concept"><span class="badge">A · recomendado</span><img src="chamibot-concepto-a.svg" alt="Chamibot clásico"><h2>Chamibot clásico</h2><p>Robot de línea con ruedas, antenas y pinzas. Hereda la simpatía del referente y suma el +58 en el pecho.</p></div>
  <div class="concept"><span class="badge">B</span><img src="chamibot-concepto-b.svg" alt="Chamibot compacto"><h2>Chamibot compacto</h2><p>Cabeza grande, una sola antena y cuerpo corto. Más bebé y expresivo; ideal para stickers y reacciones.</p></div>
  <div class="concept"><span class="badge">C</span><img src="chamibot-concepto-c.svg" alt="Chamibot cápsula"><h2>Chamibot cápsula</h2><p>Cuerpo cápsula y pantalla facial oscura. Más tecnológico y sobrio; menos cercano.</p></div>
</div>
<div class="poses">{''.join(cards)}</div>
</body></html>'''
    (OUT / "preview.html").write_text(html, encoding="utf-8")
    print("Chamibot SVG generados en", OUT)


if __name__ == "__main__":
    main()
