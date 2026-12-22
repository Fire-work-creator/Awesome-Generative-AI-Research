"""Regenerate the README figures from the local catalog, without network calls."""
from pathlib import Path
from html import escape
from collections import Counter
import json, re

root = Path(__file__).resolve().parents[1]
out = root / 'figures'
out.mkdir(exist_ok=True)
data = json.loads((root/'docs/catalog.js').read_text(encoding='utf8').split('=',1)[1].strip().rstrip(';'))
papers,events = ([r for r in data if r['kind']==kind] for kind in ['文献','会议活动'])
ink,muted,green,blue,line = '#10383b','#456268','#008473','#5062ac','#d6e5e2'

def rect(x,y,w,h,c,r=6):
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')

def label(x,y,s,size=21,c=ink,weight=500,anchor='start'):
    svg.append(f'<text x="{x}" y="{y}" fill="{c}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(s))}</text>')

def begin(n,title,h,dark=False):
    svg.clear()
    svg.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{h}" viewBox="0 0 900 {h}" font-family="Arial, Microsoft YaHei, PingFang SC, sans-serif"><title>{title}</title>')
    rect(0,0,900,h,'#092f35' if dark else '#f3f8f6',18)
    label(32,49,title,27,'white' if dark else ink,700)
    label(866,47,'GENAI  /  '+str(n).zfill(2),17,'#9ce9cd' if dark else muted,700,'end')

def save(name):
    (out/(name+'.svg')).write_text('\n'.join(svg+['</svg>'])+'\n',encoding='utf8')

def legend():
    for x,s,c in [(34,'文献',green),(146,'会议活动',blue)]:
        rect(x,72,18,18,c,4)
        label(x+28,88,s,19)

svg=[]
def years(rows):
    return Counter('≤2022' if r['year']<='2022' else r['year'] for r in rows if r.get('year'))
a,b=years(papers),years(events)
begin(2,'年度收录分布',424)
legend()
labels=sorted(a.keys()|b.keys(),key=lambda x:x.replace('≤',''))
for i,k in enumerate(labels):
    x=40+(i+.5)*820/len(labels)
    for j,(count,color) in enumerate([(a[k],green),(b[k],blue)]):
        y=352-count*216/max(*a.values(),*b.values())
        rect(x-43+45*j,y,40,352-y,color,4)
        label(x-23+45*j,y-10,count,20,color,700,'middle')
    label(x,391,k,21,ink,600,'middle')
rect(35,352,830,2,line)
save('years')

patterns=[('医学与临床','医学|medical|clinical|临床'),('扩散模型','diffusion|扩散|DDPM|DDIM'),('多模态与跨模态','多模态|跨模态|multi.?modal|cross.?modal|vision.language'),('MRI','MRI|磁共振'),('三维生成与分析','三维|3D|volumetric'),('视频','video|视频'),('报告生成','报告生成|report generation'),('流匹配','流匹配|flow matching')]
matches=[]
for name,pattern in patterns:
    hits=[r for r in papers if re.search(pattern,' '.join(r.get(k,'') for k in ['title','topic','description']),re.I)]
    matches.append((len(hits),name,sum('code' in r for r in hits)))
begin(3,'文献方向与项目入口',512)
label(32,89,'关键词组',19,muted)
label(238,89,'命中文献',19,green)
label(840,89,'其中有项目入口',19,blue,600,'end')
for i,(n,name,code) in enumerate(sorted(matches,reverse=True)):
    y=128+i*48
    label(32,y+5,name)
    rect(235,y-11,350,16,line)
    rect(235,y-11,350*n/max(matches)[0],16,green)
    label(657,y+5,n,22,ink,700,'end')
    label(838,y+5,code,22,blue,700,'end')
print(matches)
save('topics')

begin(4,'十个会议系列的收录对照',562)
legend()
def counts(rows):
    return Counter(m[0].upper() for r in rows if (m:=re.search(r'\b(?:AAAI|ICLR|MICCAI|CVPR|ECCV|ISBI|NeurIPS|ACM MM|ICCV|IJCAI)\b',r.get('source',''),re.I)))
a,b=counts(papers),counts(events)
total=a+b
for i,(k,v) in enumerate(total.most_common()):
    y=127+43*i
    label(32,y+6,'NeurIPS' if k=='NEURIPS' else k,21,ink,600)
    w=520/max(total.values())
    rect(163,y-13,w*a[k],21,green,3)
    rect(164+w*a[k],y-13,w*b[k],21,blue,3)
    label(763,y+5,a[k],21,green,700,'end')
    label(849,y+5,b[k],21,blue,700,'end')
print(total)
save('venues')

begin(6,'代码、项目与数据链接覆盖率',342,True)
colors=['#8debcc','#89c9ed','#ffc777','#55747a']
groups=['项目和数据均有链接','仅有代码或项目链接','仅有数据链接','两类链接均未收录']
x=36
for i,(has_code,has_data) in enumerate([(True,True),(True,False),(False,True),(False,False)]):
    n=sum(('code' in r)==has_code and ('access' in r)==has_data for r in papers)
    width=828*n/len(papers)
    rect(x,85,width-3,54,colors[i],5)
    label(x+width/2,120,n,22,'white' if i==3 else ink,700,'middle')
    x+=width
    col=38+i%2*425
    row=195+i//2*78
    rect(col,row-14,18,18,colors[i],4)
    label(col+33,row+2,groups[i],21,'white')
    label(col+363,row+2,f'{n/len(papers):.1%}',23,colors[i] if i!=3 else 'white',700,'end')
save('resources')

def diagram(num,title,headers,rows,name):
    begin(num,title,120+len(rows)*86)
    for x,h in zip([38,337,632],headers):label(x,91,h,19,muted,600)
    for i,row in enumerate(rows):
        for j,(s,t) in enumerate(row):
            x=27+295*j
            y=108+86*i
            rect(x,y,253,73,['#d9efe8','#e0e8fa','#f8ebd4'][j],10)
            label(x+14,y+30,s,21,ink,700)
            label(x+14,y+57,t,17,muted)
            if j!=2:label(x+262,y+44,'→',24,muted)
    save(name)

diagram(5,'从专题追踪研究团队',['会议与编号','相关研究者','团队与研究线索'],[
 [('ISBI 2025','#604　多中心影像协调'),('Mingxia Liu','UNC Chapel Hill'),('Mingxia Liu 研究组','跨中心 MRI 协调')],
 [('MICCAI 2025','#727　DGM4MICCAI'),('Yixuan Yuan','香港中文大学'),('AIM Group','医学分割与生成')],
 [('CVPR 2026','#803　扩散模型加速'),('Arash Vahdat','NVIDIA Research'),('GenAIR','少步生成与推理效率')],
 [('ICLR 2027','#925　图像重建与生成'),('Jong Chul Ye','KAIST'),('BISPL','表示学习与图像重建')]],'network')
diagram(1,'四条精读路线',['基础问题','对照方法','延伸阅读'],[
 [('MRI 序列补全','#403　回归基线'),('DiffM4RI','#79　潜空间补全'),('D2Diff','#446　双域扩散')],
 [('纵向报告生成','#83　图文对齐'),('STRIVE','#899　时序推理与核查'),('RACE','#900　证据可靠性')],
 [('扩散与流匹配','#409　DDIM'),('Flow Matching','#413　速度场学习'),('LIST','#901　自适应时间步')],
 [('可控图像与视频','#245　条件控制'),('FadeMem','#915　长视频记忆'),('MoviEdit','#922　多镜头编辑')]],'routes')
diagram(7,'纵向报告生成的三组对照',['逐步增加输入','观察模型输出','重点检查'],[
 [('A　当前胸片','仅观察本次检查'),('当前所见','病灶位置与异常类型'),('无依据的比较','是否凭空声称病情好转')],
 [('B　加入历史胸片','保持患者和时间顺序'),('变化方向','新增、消退或稳定'),('变化识别','是否遗漏了新病灶')],
 [('C　再加既往报告','当前报告仅用于评价'),('证据融合','影像与病史是否一致'),('历史信息照抄','是否保留已消退的异常')]],'experiment')

