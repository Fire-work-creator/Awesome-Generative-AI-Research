"""Build the site's decorative flow field and the GitHub masthead."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'docs/assets'
ASSETS.mkdir(exist_ok=True)

def svg(width, height, body, fit="xMidYMid meet"):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" preserveAspectRatio="{fit}">\n{body}\n</svg>\n')

def field():
    # Blend cubic curves to draw two continuous families of streamlines.
    gradient = '''<defs>
    <linearGradient id="flow">
      <stop stop-color="#4765ff"/><stop offset=".2" stop-color="#1c93f9"/>
      <stop offset=".42" stop-color="#68ccf6"/><stop offset=".6" stop-color="#69a5ff"/>
      <stop offset=".81" stop-color="#6355f5"/><stop offset="1" stop-color="#9965f5"/>
    </linearGradient>
    </defs>'''
    bundles = [
        ([-40,82, 135,-55, 295,305, 565,240, 920,160, 941,96, 1185,175, 1380,248, 1525,-10, 1640,28],
         [-40,232, 152,338, 316,44, 565,179, 885,350, 1055,256, 1185,208, 1375,145, 1460,74, 1640,242], 54, .66),
        ([-40,175, 174,81, 290,312, 595,248, 840,197, 992,95, 1192,172, 1398,251, 1530,282, 1640,160],
         [-40,20, 200,299, 320,97, 595,205, 823,291, 1008,319, 1192,167, 1378,12, 1541,12, 1640,91], 31, .36),
    ]
    out = [gradient, '<g fill="none" stroke="url(#flow)" stroke-width="1.25">']
    for start,end,n,opacity in bundles:
        out.append(f'<g opacity="{opacity}">')
        for i in range(n):
            t=i/(n-1)
            xy = [f'{a+(b-a)*t:.1f}' for a,b in zip(start,end)]
            d='M'+' '.join(xy[:2])+'C'+' '.join(xy[2:])
            out.append(f'<path d="{d}"/>')
        out.append('</g>')
    return '\n'.join(out+['</g>'])

mark = '''<g fill="none" stroke="#1264ec" stroke-width="2.5">
<ellipse cx="18" cy="18" rx="7" ry="16" transform="rotate(40 18 18)"/>
<ellipse cx="18" cy="18" rx="7" ry="16" transform="rotate(-40 18 18)"/>
<ellipse cx="18" cy="18" rx="16" ry="7"/></g>'''
(ASSETS/'mark.svg').write_text(svg(36,36,mark))
(ASSETS/'flow.svg').write_text(svg(1600,300,field(),'none'))
cover = svg(1200,320,f'''<title>GenAI Atlas · 生成式 AI 研究图谱</title>
<rect width="1200" height="320" fill="#fff"/>
<g transform="translate(0 104) scale(.75 .715)">{field()}</g>
<g transform="translate(579 26) scale(1.16)">{mark}</g>
<g text-anchor="middle" fill="#101116" font-family="Arial, PingFang SC, Microsoft YaHei, sans-serif">
<text x="600" y="141" font-weight="700" font-size="76" letter-spacing="-3">GenAI Atlas</text>
<text x="600" y="190" font-size="30" font-weight="600">生成式 AI 研究图谱</text>
</g>''')
(ROOT/'cover.svg').write_text(cover)
(ROOT/'docs/atlas.svg').write_text(cover)

# Four line studies for the reading paths, independent of the charts.
def illustration(i, body, color):
    g = f'<g fill="none" stroke="{color}" stroke-linecap="round" stroke-linejoin="round">{body}</g>'
    (ASSETS/f'route-{i}.svg').write_text(svg(160,110,g))
def path(d,w=1.6):
    return f'<path stroke-width="{w}" d="{d}"/>'
def circle(x,y,r,fill="none"):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/>'

half = path('M79 12 C62 -3 33 28 35 61 C35 84 60 111 79 99 Z',2.2)
half += path('M73 21 C64 13 49 40 61 43 S72 52 61 57 S48 63 56 74 M48 42 Q39 58 49 67 M47 75 Q55 92 69 93 M66 84 Q56 75 66 69 M73 33 Q64 31 72 41 M77 55 Q64 59 73 77',2)
illustration(0, half + '<g transform="translate(160 0) scale(-1 1)">'+half+'</g>','#297de3')
body = ''
for i in range(3):
    x=19+27*i
    body += f'<g transform="translate({x} {10+12*i})"><rect width="66" height="66" rx="8" fill="#eff5ff" stroke-width="2"/>'
    body += path('M12 17h22 M12 25h40 M12 48h24 M12 55h32',2) + '</g>'
body += path('M80 70h12l6 -8 6 16 7 -26 7 18h13',2.5)
illustration(1,body,'#6461cc')
body = ''
for n in range(15):
    body += path(f'M12 {14+n*5.9:.2f} C58 {3+n*2} 74 {153-n*10} 148 {44+n*1.6:.2f}',1.4)
illustration(2,body,'#127dba')
body = ''
for i in range(5):
    body += f'<rect x="{10+14*i}" y="{34-5*i}" width="81" height="60" rx="9" stroke-width="2" fill="#f4f1ff"/>'
body += path('M99 31v26l22 -13Z',2.6)
illustration(3,body,'#8654c6')
