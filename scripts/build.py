"""Build a local, dependency-free catalog from the six-sheet survey workbook."""
from pathlib import Path
import json, re, sys, zipfile, posixpath, html
import xml.etree.ElementTree as ET
from urllib.parse import urlsplit

root = Path(__file__).resolve().parents[1]

def sheets(path):
    with zipfile.ZipFile(path) as z:
        def xml(name):
            tree = ET.fromstring(z.read(name))
            for el in tree.iter():
                el.tag = el.tag.split('}')[-1]
            return tree
        def value(cell):
            return ''.join(t.text or '' for t in cell.iter('t'))
        ss = [value(x) for x in xml('xl/sharedStrings.xml')] if 'xl/sharedStrings.xml' in z.namelist() else []
        rel = {x.get('Id'):x.get('Target') for x in xml('xl/_rels/workbook.xml.rels')}
        for sheet in xml('xl/workbook.xml').find('sheets'):
            rid = next(v for k,v in sheet.items() if k.endswith('}id'))
            target = posixpath.normpath(posixpath.join('xl',rel[rid])).lstrip('/')
            rows = []
            for row in xml(target).find('sheetData'):
                cells = ['']*13
                for c in row.findall('c'):
                    match = re.fullmatch('([A-M])[0-9]+',c.get('r'))
                    if not match: continue
                    v = c.findtext('v') or ''
                    if c.get('t')=='s': v=ss[int(v)]
                    elif c.get('t')=='inlineStr': v=value(c)
                    cells[ord(match[1])-65] = v.strip()
                if any(cells): rows.append(cells)
            yield sheet.get('name'),rows

def clean(s):
    s=re.sub(r'\S+@\S+|https?://\S+|[A-Za-z]:[\\/].*','',s)
    return ' '.join(s.split()).strip('；，、 ')

def urls(s):
    result=[]
    for u in re.findall(r"""https?://[a-zA-Z0-9_~.:/?#@!$&'()*+,=%;-]+""",s):
        u=u.rstrip('.,;')
        if u.count(')')>u.count('('):u=u.rstrip(')')
        parts=urlsplit(u)
        if '.' in parts.netloc and '@' not in parts.netloc and not re.search(r'(?i)token=|signature=|x-amz-|sharepoint|pan.baidu|drive.google|docs.google|localhost|127\.0\.',u):
            result.append(u)
    return list(dict.fromkeys(result))

def add(key,kind,title,source,description='',who='',link='',year='',topic='',dataset='',code='',access='',refs=()):
    if not title or key in records: raise ValueError(f'空题名或重复编号 {key}')
    info=dict(id=key,kind=kind,title=clean(title),source=clean(source),description=clean(description),
              who=clean(who),url=urls(link),year=year,topic=clean(topic),dataset=clean(dataset),
              code=urls(code),access=urls(access),refs=list(dict.fromkeys(refs)))
    records[key]={k:v for k,v in info.items() if v}

book=dict(sheets(sys.argv[1]))
records={}
events={1,2,3,10,14,15,16,17,18,21,70,920,921,*range(553,896)}
for r in book['文献与专题'][2:]:
    num=int(r[0])
    kind=r[12] or ('会议活动' if num in events else '文献' if num<=927 else '')
    if kind not in ('文献','会议活动'):raise ValueError(f'请在 M 列指定 {num} 的类型')
    year=re.search(r'20\d\d',r[6]+' '+r[5])
    add(str(num),kind,r[1],r[5],r[2],r[4],r[3],year[0] if year else '',r[7],r[8],r[11],r[9])

    if r[10]:
        records[str(num)]['codeStatus'] = clean(r[10])

def refs(s):
    return [k for k in re.findall(r'#(\d+)',s) if k in records]

for r in book['研究者名录'][1:]:
    add(r[0],'研究者',r[1],r[2],r[4],r[3],r[8],access=r[9],refs=refs(r[5]))
sessions={p['title'].casefold():k for k,p in records.items() if p['kind']=='会议活动' and len(p['title'])>25}
for r in book['人员来源'][1:]:
    for title,num in sessions.items():
        if r[3].casefold().endswith(title) and records[num].get('year','') in r[3]:
            r[3]+=' #'+num
    p=records[r[0]]
    for k in refs(r[3]):
        if k not in p.setdefault('refs',[]):p['refs'].append(k)
for r in book['重点研究者'][1:]:
    p=records[r[0]]
    p['focus']=True
    p['description']=p.get('description') or clean(r[4])
for r in book['2027研究者与团队'][1:]:
    p=records[r[9]]
    p['role']='2027 · '+clean(r[3])
    p['refs']=list(dict.fromkeys(p.get('refs',[])+([str(i) for i in range(922,928)] if r[2]=='I01–I06' else refs(r[8]))))
names={p['title']:p['id'] for p in records.values() if p['kind']=='研究者'}
for i,r in enumerate(book['实验室与团队'][1:],1):
    add(f'L{i:03}','团队',r[0],r[1],r[3],r[2],r[5],refs=[names[n] for n in r[2].splitlines() if n in names])
for key,p in records.items():
    if p['kind']=='研究者':
        for k in p.get('refs',[]):records[k].setdefault('refs',[]).append(key)
data=list(records.values())
payload=json.dumps(data,ensure_ascii=False,separators=(',',':'))
if re.search(r'[\w.-]{1,64}@[\w.-]+\.[a-z]+|[A-Z]:\\\\',payload):
    raise ValueError('发现邮箱或本地路径，请先审查')
(root/'docs/catalog.js').write_text('const catalog='+payload+';\n',encoding='utf8')
for kind,filename in [('文献','papers'),('会议活动','events'),('研究者','people'),('团队','labs')]:
    items=[p for p in data if p['kind']==kind]
    print(kind,len(items))
    lines=[f'# {kind} · {len(items)}','[返回路线图](../README.md)','', '| 编号 | 名称 | 来源或机构 | 资源 |','|---|---|---|---|']
    def esc(t):return html.escape(t).replace('|','&#124;').replace('[','&#91;').replace(']','&#93;')
    for p in items:
        title=esc(p['title'])
        if p.get('url'):title=f"[{title}](<{p['url'][0]}>)"
        links=' '.join(f"[{name}](<{p[k][0]}>)" for k,name in [('code','代码或项目'),('access','数据或团队')] if p.get(k))
        if p.get('codeStatus'):
            links = (links + ' · ' if links else '') + esc(p['codeStatus'])
        lines.append(f"|{p['id']}|{title}|{esc(p.get('source',''))}|{links}|")
    (root/'guides'/f'{filename}.md').write_text('\n'.join(lines)+'\n',encoding='utf8')

paired = [p for p in data if p['kind']=='文献' and p.get('code') and p.get('access')]
lines = ['# 同时收录代码或项目链接与数据链接的文献', '',
         '[返回首页](../README.md) · [复现清单](reproduce.md)', '',
         f'共 {len(paired)} 篇，按年份从新到旧排列。状态沿用调研表 K 列。项目页可能尚未发布代码，数据也可能需要申请。每类展示首个链接，完整链接见离线检索页。', '',
         '|编号|年份|文献|代码状态|资源|','|---|---|---|---|---|']
for p in sorted(paired,key=lambda p:p.get('year',''),reverse=True):
    title = esc(p['title'])
    if p.get('url'):
        title = f"[{title}](<{p['url'][0]}>)"
    lines.append(f"|{p['id']}|{p.get('year','')}|{title}|{esc(p.get('codeStatus','未填写'))}|[代码或项目](<{p['code'][0]}>) · [数据](<{p['access'][0]}>)|")
(root/'guides/resources.md').write_text('\n'.join(lines)+'\n',encoding='utf8')
