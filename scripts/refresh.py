"""Rebuild generated artwork and marked README blocks from public data."""
from collections import Counter
from pathlib import Path
import json
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def fill(text, key, value):
    block = f'<!-- {key} -->\n{value}\n<!-- /{key} -->'
    result,n = re.subn(f'<!-- {key} -->.*?<!-- /{key} -->',lambda _:block,text,flags=re.S)
    if n != 1:
        raise ValueError(f'Expected one {key} block')
    return result


def readmes():
    source = (ROOT/'docs/catalog.js').read_text(encoding='utf8')
    data = json.loads(source.split('=',1)[1].strip().rstrip(';'))
    counts = Counter(p['kind'] for p in data)
    papers = [p for p in data if p['kind']=='文献']
    code = sum(bool(p.get('code')) for p in papers)
    datasets = sum(bool(p.get('access')) for p in papers)
    both = sum(bool(p.get('access') and p.get('code')) for p in papers)
    kinds = ['文献','会议活动','研究者','团队']
    filenames = ['papers','events','people','labs']
    for en,name in [(False,'README.md'),(True,'README.en.md')]:
        labels = ['Papers','Conference events','Researchers','Labs and teams'] if en else [*kinds[:3],'实验室与团队']
        links = [f'<a href="guides/{target}.md"><strong>{counts[k]:,}</strong> {label}</a>'
                 for label,target,k in zip(labels,filenames,kinds)]
        navigation = '<p align="center">' + '　 · 　'.join(links) + '</p>'
        line = (f'{code} papers have a code or project link, {datasets} link to data, and **{both} include both**.'
                if en else f'{code} 篇论文附有代码或项目链接，{datasets} 篇附有数据链接，**其中 {both} 篇两者都有**。')
        dest = ROOT/name
        body = fill(dest.read_text(encoding='utf8'),'counts',navigation)
        dest.write_text(fill(body,'resources',line),encoding='utf8')


if __name__ == '__main__':
    for script in ['brand.py','figures.py']:
        subprocess.run([sys.executable,str(ROOT/'scripts'/script)],check=True)
    readmes()
