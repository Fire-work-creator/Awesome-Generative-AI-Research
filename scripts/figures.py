"""Build seven print-friendly SVG figures with Python's standard library."""
from collections import Counter
from html import escape
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'figures'
WEB = ROOT / 'docs/figures'
BLUE, RED, DARK, RIM, INK = '#AAC4DD', '#D8A3A3', '#3A6FB0', '#344355', '#000000'
GRID = '#CCD2D9'
records = json.loads((ROOT/'docs/catalog.js').read_text(encoding='utf8').split('=',1)[1].strip().rstrip(';'))
papers, events = ([p for p in records if p['kind'] == kind] for kind in ['文献','会议活动'])
by_id = {p['id']:p for p in records}


class Figure:
    def __init__(self, name, title, height):
        self.name = name
        self.svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{height}" '
                    f'viewBox="0 0 1000 {height}" font-family="Arial, PingFang SC, Microsoft YaHei, sans-serif" '
                    f'fill="{INK}" role="img" aria-labelledby="title">',
                    f'<title id="title">{escape(title)}</title>',
                    '<rect width="100%" height="100%" fill="#FFFFFF"/>']

    def label(self, x, y, s, size=26, anchor='start', bold=False):
        self.svg.append(f'<text x="{x:g}" y="{y:g}" text-anchor="{anchor}" font-size="{size}" '
                        f'font-weight="{700 if bold else 400}">{escape(str(s))}</text>')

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

    def table(self, cols, bottom):
        self.line(18,10,982,10,INK,2.6)
        for x,label,align in cols:
            self.label(x,51,label,27,align,True)
        self.line(18,71,982,71)
        self.line(18,bottom,982,bottom,INK,2.6)

    def write(self, web=True):
        for dest in ([OUT, WEB] if web else [OUT]):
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
    f = Figure('topics','各研究方向的文献与项目链接',522)
    f.label(22,43,'研究方向',26,bold=True)
    f.legend(267,'全部文献',BLUE)
    f.legend(470,'其中有代码或项目链接',DARK)
    f.label(967,43,'项目 / 全部',24,'end',True)
    w = 535/max(rows)[0]
    for i,(num,name,code) in enumerate(sorted(rows,reverse=True)):
        y = 91+i*55
        f.label(22,y+9,name)
        f.bar(232,y-14,w*num,28,BLUE)
        f.bar(232,y-14,w*code,28,DARK)
        f.label(873,y+9,code,26,'end',True)
        f.label(890,y+9,'/',25,'middle')
        f.label(967,y+9,num,26,'end')
    f.line(232,66,232,500)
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


def resources():
    f = Figure('resources','文献的代码、项目与数据链接覆盖',340)
    f.table([(32,'资源类型','start'),(484,'文献分布','middle'),(795,'篇数','end'),(957,'占比','end')],325)
    counts = Counter((bool(p.get('code')),bool(p.get('access'))) for p in papers)
    groups = [('项目与数据均有',DARK),('仅代码或项目',BLUE),('仅数据',RED),('均未收录','#E2E7EB')]
    for i,(label,color) in enumerate(groups):
        n = counts[i<2,i%2==0]
        y = 107+i*61
        f.label(32,y+9,label)
        f.bar(267,y-14,n*430/max(counts.values()),28,color)
        f.label(795,y+9,n,27,'end',True)
        f.label(957,y+9,f'{n/len(papers):.1%}',27,'end')
    f.line(267,83,267,312)
    f.write()


def routes():
    f = Figure('routes','四条精读路线与论文编号',409)
    f.table([(28,'研究问题','start'),(327,'基础方法','middle'),(592,'方法对照','middle'),(855,'延伸阅读','middle')],394)
    rows = [
        ('脑 MRI 补全',('回归基线',403),('DiffM4RI',79),('D2Diff',446)),
        ('纵向报告生成',('RIHA',83),('STRIVE',899),('RACE',900)),
        ('扩散与流匹配',('DDIM',409),('Flow Matching',413),('LIST',901)),
        ('可控图像与视频',('ControlNet',245),('FadeMem',915),('MoviEdit',922))]
    for i,(name,*steps) in enumerate(rows):
        y = 113+79*i
        f.label(28,y+9,name,25,bold=True)
        for j,(title,ref) in enumerate(steps):
            assert str(ref) in by_id
            x = [327,592,855][j]
            f.label(x,y-2,title,25,'middle',True)
            f.label(x,y+25,f'#{ref}',23,'middle')
        for x in [440,704]:
            f.arrow(x,y,x+39)
    f.write(False)


def network():
    f = Figure('network','论文与会议、研究者及团队的关联示例',396)
    f.table([(30,'论文或活动','start'),(484,'相关研究者','middle'),(757,'研究团队','start')],381)
    rows = [('ISBI 2025',604,'P0049','L046','UNC · Liu Lab'),('MICCAI 2025',727,'P0046','L043','CUHK · AIM'),
            ('CVPR 2026',803,'P0010','L009','NVIDIA · GenAIR'),('ICLR 2027',925,'P1123','L089','KAIST · BISPL')]
    for i,(venue,number,person,lab,team) in enumerate(rows):
        assert person in by_id[str(number)]['refs'] and person in by_id[lab]['refs']
        y=113+i*75
        f.label(30,y+9,venue,25,bold=True)
        f.label(278,y+9,f'#{number}',24,'end')
        for x1,x2,c in [(303,367,BLUE),(606,727,RED)]:
            f.line(x1,y,x2,y)
            f.dot(x1,y,7,c)
            f.dot(x2,y,7,c)
        f.label(484,y+9,by_id[person]['title'],26,'middle')
        f.label(757,y+9,team,26,bold=True)
    f.write(False)


def experiment():
    f = Figure('experiment','纵向报告生成的三组输入与评价重点',301)
    f.table([(66,'组别','middle'),(210,'当前胸片','middle'),(386,'历史胸片','middle'),
             (562,'既往报告','middle'),(820,'评价重点','middle')],286)
    for i,goal in enumerate(['无依据的变化描述','新增、消退与稳定','已消退异常的误报']):
        y = 110+i*69
        f.label(66,y+10,'ABC'[i],29,'middle',True)
        for j,x in enumerate([210,386,562]):
            if j <= i:
                f.svg.append(f'<path d="M{x-14} {y}l10 11 20-23" stroke="{DARK}" stroke-width="6" fill="none"/>')
            else:
                f.line(x-12,y,x+12,y,INK,3)
        f.label(820,y+9,goal,26,'middle')
    f.write(False)


if __name__ == '__main__':
    for build in (years, topics, venues, resources, routes, network, experiment):
        build()
