"""Build seven print-friendly SVG figures with Python's standard library."""
from collections import Counter
from html import escape
import json
from pathlib import Path
import re
import math
import random

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'figures'
WEB = ROOT / 'docs/figures'
BLUE, RED, DARK, RIM, INK = '#AAC4DD', '#D8A3A3', '#3A6FB0', '#344355', '#000000'
GRID = '#CCD2D9'
records = json.loads((ROOT/'docs/catalog.js').read_text(encoding='utf8').split('=',1)[1].strip().rstrip(';'))
papers, events = ([p for p in records if p['kind'] == kind] for kind in ['文献','会议活动'])
by_id = {p['id']:p for p in records}


class Figure:
    def __init__(self, name, title, height, width=1000):
        self.name = name
        self.svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
                    f'viewBox="0 0 {width} {height}" font-family="Arial, PingFang SC, Microsoft YaHei, sans-serif" '
                    f'fill="{INK}" role="img" aria-labelledby="title">',
                    f'<title id="title">{escape(title)}</title>',
                    '<rect width="100%" height="100%" fill="#FFFFFF"/>']

    def label(self, x, y, s, size=26, anchor='start', bold=False):
        self.svg.append(f'<text x="{x:g}" y="{y:g}" text-anchor="{anchor}" font-size="{size}" '
                        f'paint-order="stroke" stroke="white" stroke-width="4" font-weight="{700 if bold else 400}">{escape(str(s))}</text>')

    def line(self, x1, y1, x2, y2, c=RIM, w=2, dashed=False):
        dash = ' stroke-dasharray="6 6"' if dashed else ''
        self.svg.append(f'<path d="M{x1:g} {y1:g}L{x2:g} {y2:g}" stroke="{c}" stroke-width="{w}"{dash}/>')

    def bar(self, x, y, w, h, color):
        if min(w,h) > 0:
            self.svg.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" '
                            f'fill="{color}" stroke="{RIM}" stroke-width="1.5"/>')

    def dot(self,x,y,r,c):
        self.svg.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{RIM}" stroke-width="2"/>')

    def arrow(self,x,y,end):
        self.line(x,y,end-2,y)
        self.svg.append(f'<path d="M{end-12} {y-6}l12 6-12 6Z" fill="{RIM}"/>')

    def legend(self, x, label, color):
        self.bar(x,21,26,22,color)
        self.label(x+38,42,label,27)

    def write(self, web_only=False):
        for dest in ([WEB] if web_only else [OUT, WEB]):
            dest.mkdir(exist_ok=True)
            (dest/f'{self.name}.svg').write_text('\n'.join(self.svg+['</svg>','']),encoding='utf8')


def years():
    def groups(rows):
        return Counter('≤2022' if p['year'] <= '2022' else p['year'] for p in rows if p.get('year'))
    a,b = groups(papers),groups(events)
    keys = sorted(a.keys()|b.keys(),key=lambda k:k.lstrip('≤'))
    f = Figure('years','年度收录分布',486)
    f.legend(285,'Papers',BLUE)
    f.legend(472,'Conference events',RED)
    step = max(10, ((max(*a.values(),*b.values())+49)//50)*10)
    for j in range(6):
        y = 414 - j*65
        if j:
            f.line(86,y,976,y,GRID,1.2,True)
        f.label(72,y+9,j*step,25,'end')
    dx = 890/len(keys)
    width = dx*.31
    for i,k in enumerate(keys):
        x = 86+(i+.5)*dx
        for shift,number,c in [(-1,a[k],BLUE),(1,b[k],RED)]:
            mid = x+shift*width*.57
            h = number*65/step
            f.bar(mid-width/2,414-h,width,h,c)
            f.label(mid,402-h,number,24,'middle',True)
        f.label(x,456,k,26,'middle',True)
    f.line(86,88,86,415)
    f.line(86,414,976,414)
    f.write()


def topics():
    patterns = [('医学与临床','医学|medical|clinical|临床'),('扩散模型','diffusion|扩散|DDPM|DDIM'),
                ('多模态与跨模态','多模态|跨模态|multi.?modal|cross.?modal|vision.language'),
                ('MRI','MRI|磁共振'),('三维生成与分析','三维|3D|volumetric'),('视频','video|视频'),
                ('报告生成','报告生成|report generation'),('流匹配','流匹配|flow matching')]
    rows = []
    for name,pattern in patterns:
        hits = [p for p in papers if re.search(pattern,' '.join(p.get(k,'') for k in ['title','topic','description']),re.I)]
        rows.append((len(hits),name,sum(bool(p.get('code')) for p in hits)))
    f = Figure('topics','各研究方向的文献与项目链接',568)
    f.dot(327,33,10,DARK)
    f.label(349,42,'有代码或项目链接',26)
    path(f,'M628 21l12 12-12 12-12-12Z',BLUE)
    f.label(653,42,'全部文献',26)
    step = max(10, ((max(rows)[0]+49)//50)*10)
    for j in range(6):
        x=310+j*126
        f.line(x,65,x,509,GRID,1.3,True)
        f.label(x,544,j*step,24,'middle')
    f.line(310,509,940,509)
    for i,(num,name,code) in enumerate(sorted(rows,reverse=True)):
        y=93+i*55
        x1,x2 = 310+code*126/step,310+num*126/step
        f.label(22,y+9,name,26,bold=True)
        f.line(x1,y,x2,y,'#7397BC',4)
        f.dot(x1,y,9,DARK)
        path(f,f'M{x2} {y-11}l11 11-11 11-11-11Z',BLUE)
        f.label(x1-17,y+9,code,25,'end')
        f.label(x2+19,y+9,num,25,bold=True)
    f.write()


def venues():
    def counts(rows):
        pattern = r'\b(?:AAAI|ICLR|MICCAI|CVPR|ECCV|ISBI|NeurIPS|ACM MM|ICCV|IJCAI)\b'
        return Counter(m[0].upper() for p in rows if (m:=re.search(pattern,p.get('source',''),re.I)))
    a,b = counts(papers),counts(events)
    f = Figure('venues','十个会议系列的文献与活动收录量',610)
    f.legend(164,'Papers',BLUE)
    f.legend(646,'Conference events',RED)
    unit = 335/max(*a.values(),*b.values())
    for i,(name,_) in enumerate((a+b).most_common()):
        y = 91+53*i
        left,right = unit*a[name],unit*b[name]
        f.bar(411-left,y-14,left,28,BLUE)
        f.bar(589,y-14,right,28,RED)
        f.label(398-left,y+9,a[name],25,'end')
        f.label(602+right,y+9,b[name],25)
        f.label(500,y+9,'NeurIPS' if name=='NEURIPS' else name,26,'middle',True)
    for x in [411,589]:
        f.line(x,62,x,594)
    f.write()


# Schematic elements are built from paths rather than fonts or raster images.
def path(f,d,fill='none',stroke=RIM,width=2):
    f.svg.append(f'<path d="{d}" stroke="{stroke}" stroke-width="{width}" fill="{fill}" '
                 'stroke-linecap="round" stroke-linejoin="round"/>')


def place(f,x,y,scale=1):
    f.svg.append(f'<g transform="translate({x} {y}) scale({scale})">')


def end(f):
    f.svg.append('</g>')


def frame(f,x,y,w,h,r=6,color='white',edge=RIM):
    f.svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" '
                 f'fill="{color}" stroke="{edge}" stroke-width="2.4"/>')


def resources():
    f = Figure('resources','文献的代码、项目与数据链接覆盖',420)
    counts = Counter((bool(p.get('code')),bool(p.get('access'))) for p in papers)
    sectors = [('项目与数据均有',DARK),('仅代码或项目',BLUE),('仅数据',RED),('均未收录','#E2E7EB')]
    # Angles encode counts. Keep gaps visually uniform at both radii.
    angle = -math.pi/2
    for i,(_,color) in enumerate(sectors):
        n=counts[i<2,i%2==0]
        stop=angle+math.tau*n/len(papers)
        def pt(r,t):
            return f'{500+r*math.cos(t):.2f} {210+r*math.sin(t):.2f}'
        if n:
            start1,stop1=angle+.014,stop-.014
            start2,stop2=angle+.022,stop-.022
            large=int(stop-angle>math.pi)
            path(f,f'M{pt(183,start1)} A183 183 0 {large} 1 {pt(183,stop1)} L{pt(113,stop2)} '
                   f'A113 113 0 {large} 0 {pt(113,start2)} Z',color,RIM,1.6)
        angle=stop
    f.label(500,220,len(papers),62,'middle',True)
    f.label(500,260,'篇文献',27,'middle')
    for i,(name,c) in enumerate(sectors):
        n=counts[i<2,i%2==0]
        # Labels share the sector colors via markers, never through text.
        x=739 if i<3 else 55
        y=[59,192,325,192][i]
        f.dot(x+9,y-9,10,c)
        f.label(x+32,y,name,24,bold=True)
        f.label(x+32,y+48,n,37,bold=True)
        f.label(x+116,y+47,f'{n/len(papers):.1%}',26)
    f.write()


def brain(f,x,y,c,scale=1):
    place(f,x,y,scale)
    for side in [1,-1]:
        f.svg.append(f'<g transform="scale({side} 1)">')
        path(f,'M0 -37 C-11 -45 -29 -26 -30 -11 Q-38 9 -26 26 Q-17 46 -1 39 Z',c)
        path(f,'M-6 -32 Q-22 -24 -17 -13 Q-13 -9 -20 -6 Q-27 -1 -22 8 M-24 -17 Q-24 -8 -18 -10 '
               'M-10 -24 Q-14 -18 -8 -14 M-28 2 Q-25 13 -19 14 Q-14 17 -18 24 '
               'M-6 33 Q-17 29 -12 16 M-12 25 Q-23 21 -24 15',stroke=RIM,width=1.6)
        path(f,'M-2 -9 Q-13 -17 -8 -6 L-5 4 L-12 11 Q-6 13 -2 9 Z','white',RIM,1.3)
        end(f)
    end(f)


def chest(f,x,y,c,scale=1):
    place(f,x,y,scale)
    frame(f,-42,-43,84,86,7,'#F5F8FC')
    path(f,'M0 -36V-14L-13 -4 M0 -14L13 -4',stroke=RIM,width=3)
    for side in [1,-1]:
        f.svg.append(f'<g transform="scale({side} 1)">')
        path(f,'M-6 -24 C-22 -33 -34 -4 -33 24 C-33 34 -19 24 -10 26 Q-3 26 -4 14 L-4 -13 Z',c,RIM,1.7)
        path(f,'M-35 -28L-19 -22L-7 -26',stroke=RIM,width=2.4)
        for v in range(4):
            path(f,f'M-9 {v*9-12} Q-24 {v*9-7} -29 {v*9-1}',stroke='white',width=2)
        end(f)
    path(f,'M1 6 Q8 -4 13 13 Q15 30 -6 22 L-6 13Z','#F9FBFD',RIM,1.4)
    end(f)


def report(f,x,y,c,scale=1):
    place(f,x,y,scale)
    path(f,'M-32 -43H13L32 -24V43H-32Z','white',RIM,2.5)
    path(f,'M13 -43V-24H32Z',c)
    path(f,'M-21 -27H-4 M-21 17H20 M-21 28H8',stroke=RIM,width=2.7)
    path(f,'M-21 -3H-12L-8 -10L-3 5L3 -17L8 -3H21',stroke=c,width=3.8)
    end(f)


def scene(f,x,y,offset,c):
    place(f,x,y)
    frame(f,-48,-38,96,76,7)
    path(f,'M-47 19L-21 -8L2 17L21 -3L47 19V31Q47 37 40 37H-40Q-47 37 -47 31Z',c)
    f.dot(offset,-18,8,RED)
    end(f)


def mini(f,i,x,y):
    place(f,x,y)
    if i==0:
        for a,c in [(-156,BLUE),(-89,'#DBE8F3')]:
            brain(f,a,0,c)
        f.svg.append('<ellipse cx="-18" cy="0" rx="30" ry="40" fill="none" stroke="#627C9C" stroke-dasharray="6 5" stroke-width="2.4"/>')
        f.label(-18,12,'?',35,'middle',True)
        f.arrow(33,0,87)
        brain(f,146,0,RED,1.1)
    if i==1:
        chest(f,-144,0,BLUE)
        chest(f,-44,0,RED)
        f.arrow(29,0,88)
        report(f,147,0,DARK)
    if i==2:
        rand=random.Random(27)
        for j in range(10):
            a=(j-4.5)*8
            b=36*math.sin(j*.46)
            path(f,f'M-95 {a} C-18 {a-21} 12 {b+22:.1f} 92 {a*.65:.1f}',stroke=DARK,width=1.6)
        for j in range(100):
            t=j*.14
            r=4+j*.37
            for cx,cy,c in [(-144+max(-41,min(41,rand.gauss(0,21))),max(-42,min(42,rand.gauss(0,21))),DARK),
                            (147+r*math.cos(t),r*math.sin(t),'#B64D50')]:
                f.svg.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="2.6" fill="{c}"/>')
        path(f,'M-8 -6L9 0L-8 6Z',RIM)
    if i==3:
        for j,center in enumerate([-142,0,142]):
            scene(f,center,0,-24+j*24,BLUE)
            if j<2:
                f.arrow(center+55,0,center+87)
    end(f)


def routes(mobile=False):
    f = Figure('routes-mobile' if mobile else 'routes','四条精读路线与论文编号',
               1130 if mobile else 566,500 if mobile else 1000)
    rows = [
        ('脑 MRI 补全',('回归基线',403),('DiffM4RI',79),('D2Diff',446)),
        ('纵向报告生成',('RIHA',83),('STRIVE',899),('RACE',900)),
        ('扩散与流匹配',('DDIM',409),('Flow Matching',413),('LIST',901)),
        ('可控图像与视频',('ControlNet',245),('FadeMem',915),('MoviEdit',922))]
    for i,(title,*steps) in enumerate(rows):
        x=250 if mobile else 246+(i%2)*508
        y=18+(i if mobile else i//2)*282
        f.label(x,y+25,f'({chr(97+i)})  {title}',28,'middle',True)
        mini(f,i,x,y+99)
        for j,(name,ref) in enumerate(steps):
            assert str(ref) in by_id
            cx=x+(j-1)*166
            if j<2:
                f.arrow(cx+15,y+171,cx+149)
            f.dot(cx,y+171,9,[BLUE,DARK,RED][j])
            f.label(cx,y+213,name,23,'middle',True)
            f.label(cx,y+243,f'#{ref}',23,'middle')
    f.write(web_only=mobile)
    if not mobile:
        routes(mobile=True)


def network():
    f = Figure('network','SPIGM 研讨会关联的研究者、其他活动及团队',420)
    people = [('P0010','L009','803','NVIDIA GenAIR','CVPR 2026'),
              ('P0066','L063','624','Meta FAIR','NeurIPS 2024')]
    for i,(person,team,event,lab,venue) in enumerate(people):
        assert all(person in by_id[key]['refs'] for key in ('567',team,event))
        sign = 2*i-1
        x=500+sign*235
        side=500+sign*390
        # Each curved edge refers to a recorded association, with no inferred links.
        for d in [f'M{x} 199 C{x} 71 {x} 67 {side} 67',
                  f'M{x} 199 C{side} 199 {side} 199 {side} 334',
                  f'M{x} 199 C{x-sign*95} 199 {500+sign*120} 101 {500+sign*49} 101']:
            path(f,d,stroke='#617893',width=3)
        # Conference / workshop: a small lecture board.
        for cx,cy,caption,number in [(side,67,venue,event)]+([] if i else [(500,101,'NeurIPS 2025','567')]):
            place(f,cx,cy)
            path(f,'M-25 -42H25L50 0L25 42H-25L-50 0Z','#DFEBF6',RIM,2.4)
            frame(f,-25,-19,50,31,3,'white')
            path(f,'M-12 25L0 12L12 25M-16 2L-6 -7L2 0L15 -12',stroke=DARK,width=3)
            end(f)
            if cx==500:
                f.label(cx,38,'SPIGM  #567',27,'middle',True)
                f.label(cx,178,caption,25,'middle')
            else:
                f.label(cx,144,caption,25,'middle',True)
                f.label(cx,174,'#'+number,24,'middle')
        # Researcher and associated lab.
        f.dot(x,199,42,BLUE)
        f.dot(x,186,13,'white')
        place(f,x,199)
        path(f,'M-24 21C-23 -6 23 -6 24 21Z','white')
        end(f)
        f.label(x-sign*8,282,by_id[person]['title'],25,'middle',True)
        place(f,side,328)
        frame(f,-40,-36,80,72,14,'#F1DADA')
        path(f,'M-27 -8L0 -24L27 -8ZM-26 21H26M-21 15H21 M-18 -2V14 M-6 -2V14 M6 -2V14 M18 -2V14',stroke=RIM,width=2.8)
        end(f)
        f.label(side,402,lab,25,'middle',True)
    f.write()


def experiment():
    f = Figure('experiment','三组实验依次加入历史影像和报告',432)
    # Cumulative inputs feed the same model through three separate conditions.
    for i,(group,goal) in enumerate([('A','无依据的变化描述'),('B','新增、消退与稳定'),('C','已消退异常的误报')]):
        x=166+334*i
        f.label(x,42,group,32,'middle',True)
        xs=[x+(j-i/2)*102 for j in range(i+1)]
        for j,cx in enumerate(xs):
            if j<2:
                chest(f,cx,107,[BLUE,RED][j],.92)
            else:
                report(f,cx,107,DARK,.92)
            f.label(cx,184,['当前胸片','历史胸片','既往报告'][j],23,'middle')
            path(f,f'M{cx} 199 C{cx} 231 {x} 204 {x} 239',stroke=RIM,width=2.5)
        path(f,f'M{x-6} 230l6 12 6-12Z',RIM)
        place(f,x,286)
        for j in range(3):
            v=16*j-16
            path(f,f'M{-31+v} -18L{v} -33L{31+v} -18V18L{v} 33L{-31+v} 18Z',
                 ['#E4ECF5',BLUE,DARK][j],RIM,1.8)
            path(f,f'M{-31+v} -18L{v} -3L{31+v} -18M{v} -3V33',stroke=RIM,width=1.6)
        end(f)
        f.line(x,328,x,360)
        path(f,f'M{x-6} 351l6 12 6-12Z',RIM)
        f.label(x,404,goal,26,'middle',True)
    f.write()


if __name__ == '__main__':
    for build in (years, topics, venues, resources, routes, network, experiment):
        build()
