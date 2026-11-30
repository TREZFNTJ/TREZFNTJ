"""Gera assets/umbra.svg sobre a paisagem do templo (foto embutida), com
terminal digitando, nome UMBRA com glitch, pétalas caindo e sol pulsando. 16 s."""
import base64, io, random
from PIL import Image
random.seed(5)
im = Image.open("assets/fundo-templo.png").convert("RGB").resize((1800, 600), Image.LANCZOS)
buf = io.BytesIO(); im.save(buf, "JPEG", quality=84, optimize=True, progressive=True)
foto = base64.b64encode(buf.getvalue()).decode()
T = "16s"
def an(attr, v, k, dur=T): return f'<animate attributeName="{attr}" values="{v}" keyTimes="{k}" dur="{dur}" repeatCount="indefinite"/>'
o = ['<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1200 400" width="1200" height="400">',
'''<defs>
<linearGradient id="sombra" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0d0508" stop-opacity=".92"/><stop offset=".38" stop-color="#0d0508" stop-opacity=".6"/><stop offset=".6" stop-color="#0d0508" stop-opacity="0"/></linearGradient>
<linearGradient id="chao" x1="0" y1="0" x2="0" y2="1"><stop offset=".6" stop-color="#0d0508" stop-opacity="0"/><stop offset="1" stop-color="#0d0508" stop-opacity=".75"/></linearGradient>
<radialGradient id="sol" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff1d6" stop-opacity=".9"/><stop offset="1" stop-color="#ff8a5c" stop-opacity="0"/></radialGradient>
<filter id="brilho"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1.2" fill="#000" opacity=".18"/></pattern>
<clipPath id="tela"><rect width="1200" height="400" rx="14"/></clipPath>''']
linhas = [("$ ssh ronin@templo --stealth", "#f3c9d4"), ("[ok] canal criptografado · rastro: nenhum", "#f3c9d4"),
          ("[..] carregando arsenal: 15 módulos", "#f3c9d4"), ("[ok] economia: 250.000 → 72.000 tokens (-68%)", "#f3c9d4"),
          ("[!!] a lâmina está pronta.", "#ff5c8a")]
for i in range(5):
    t0, t1 = .02 + i * .07, .08 + i * .07
    o.append(f'<clipPath id="d{i}"><rect x="40" y="{34 + i * 25}" height="25" width="0">{an("width", "0;0;470;470;0", f"0;{t0:.2f};{t1:.2f};.94;1")}</rect></clipPath>')
o.append("</defs><g clip-path=\"url(#tela)\">")
o.append(f'<image width="1200" height="400" preserveAspectRatio="xMidYMid slice" xlink:href="data:image/jpeg;base64,{foto}" href="data:image/jpeg;base64,{foto}">'
         '<animateTransform attributeName="transform" type="scale" values="1;1.04;1" dur="30s" repeatCount="indefinite"/></image>')
o.append(f'<circle cx="965" cy="141" r="60" fill="url(#sol)">{an("r", "50;72;50", "0;.5;1", "6s")}</circle>')
o.append('<rect width="1200" height="400" fill="url(#chao)"/><rect width="1200" height="400" fill="url(#sombra)"/>')
# pétalas
for _ in range(34):
    x = random.randint(200, 1300); d = random.uniform(6, 13); b = random.uniform(0, 10); s = random.uniform(.6, 1.3)
    o.append(f'<ellipse cx="0" cy="0" rx="{4*s:.1f}" ry="{2.4*s:.1f}" fill="#ff9ec0" opacity=".85">'
             f'<animateMotion path="M{x} -20 C{x-80} 120 {x-20} 260 {x-200} 420" dur="{d:.1f}s" begin="-{b:.1f}s" repeatCount="indefinite" rotate="auto"/></ellipse>')
o.append('<g font-family="Consolas, \'Courier New\', monospace" font-size="15">')
for i, (t, c) in enumerate(linhas):
    o.append(f'<text x="40" y="{52 + i * 25}" fill="{c}" clip-path="url(#d{i})">{t}</text>')
o.append(f'<rect x="40" y="{40 + 5 * 25}" width="9" height="16" fill="#ff5c8a">{an("opacity", "1;0;1", "0;.5;1", "1s")}</rect></g>')
o.append(f'<g font-family="Consolas, \'Courier New\', monospace" font-size="96" font-weight="700" letter-spacing="26" opacity="0">{an("opacity", "0;0;1;.15;1;.3;1;1;0", "0;.5;.53;.55;.57;.59;.61;.94;1")}'
 '<text x="44" y="300" fill="#ff2e63" opacity=".7">UMBRA<animate attributeName="x" values="44;36;51;44;44" keyTimes="0;.03;.06;.09;1" dur="2.2s" repeatCount="indefinite"/></text>'
 '<text x="36" y="300" fill="#08f7fe" opacity=".55">UMBRA<animate attributeName="x" values="36;44;29;36;36" keyTimes="0;.03;.06;.09;1" dur="2.2s" repeatCount="indefinite"/></text>'
 '<text x="40" y="300" fill="#fff4f7" filter="url(#brilho)">UMBRA</text></g>')
o.append(f'<text x="42" y="336" font-family="Consolas, monospace" font-size="17" fill="#ffb3c8" opacity="0">&gt; ninguém sabe quem roda as máquinas._{an("opacity", "0;0;1;1;0", "0;.62;.66;.94;1")}</text>')
o.append('<text x="40" y="384" font-family="Consolas, monospace" font-size="11" fill="#d98aa0">SYS://UNIVERSE · NODE 7 · ÚLTIMO SINAL: 30/11 10:56 BRT</text>')
o.append('<circle cx="1172" cy="380" r="4.5" fill="#ff2e63" filter="url(#brilho)"><animate attributeName="opacity" values="1;.15;1" dur="1.4s" repeatCount="indefinite"/></circle>')
o.append('<rect width="1200" height="400" fill="url(#scan)"/></g></svg>')
open("assets/umbra.svg", "w", encoding="utf-8").write("\n".join(o))
print("banner", len("\n".join(o)) // 1024, "KB")
# avatar: samurai, recorte quadrado 1024
a = Image.open("assets/samurai.png").convert("RGB").resize((1024, 1024), Image.LANCZOS)
a.save("assets/avatar.png", optimize=True); print("avatar ok")
