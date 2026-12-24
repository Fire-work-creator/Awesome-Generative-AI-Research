"""Offline consistency checks for published data, SVGs, and local navigation."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import json
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / 'docs'
source = (DOCS/'catalog.js').read_text(encoding='utf8')
data = json.loads(source.removeprefix('const catalog=').strip().rstrip(';'))
index = {p['id']: p for p in data}
assert len(index)==len(data), 'Duplicate record IDs'
for p in data:
    assert p['title'].strip() and p['kind'] in ('文献','会议活动','研究者','团队'), p['id']
    assert set(p.get('refs',[])) <= index.keys(), p['id']
    for field in ('code','access','url'):
        assert all(re.match(r'^https?://[^/]+',u) for u in p.get(field,[])), p['id']
counts = Counter(p['kind'] for p in data)
paired = {p['id'] for p in data if p['kind']=='文献' and p.get('code') and p.get('access')}
groups = {'papers':'文献','events':'会议活动','people':'研究者','labs':'团队','resources':None}
for name,kind in groups.items():
    md = (ROOT/f'guides/{name}.md').read_text(encoding='utf8')
    ids = re.findall(r'^\|([PL]?\d+)\|',md,flags=re.M)
    expected = {p['id'] for p in data if p['kind']==kind} if kind else paired
    assert set(ids)==expected and len(ids)==len(expected), name

for f in [ROOT/'README.md',ROOT/'README.en.md',ROOT/'CONTRIBUTING.md',*sorted((ROOT/'guides').glob('*.md'))]:
    md = f.read_text(encoding='utf8')
    for target in re.findall(r'\]\(([^)\s]+)\)',md):
        if re.match(r'<?https?://',target):
            if 'fire-work-creator.github.io/' in target and '#record/' in target:
                assert target.split('#record/')[1] in index, target
            continue
        filename = target.split('#')[0]
        if filename:
            assert (f.parent/filename).is_file(), (f.name,filename)


class Assets(HTMLParser):
    def handle_starttag(self,tag,attrs):
        for k,v in attrs:
            if k in ('src','href') and v and not v.startswith(('https://','#')):
                assert (DOCS/v.split('?')[0]).is_file(),v


Assets().feed((DOCS/'index.html').read_text(encoding='utf8'))
assert (DOCS/'figures/routes-mobile.svg').is_file()
for name in ['README.md','README.en.md']:
    assert not re.search(r'^\s*\|.*\|', (ROOT/name).read_text(encoding='utf8'), re.M), name
for f in ROOT.glob('figures/*.svg'):
    svg = ET.parse(f).getroot()
    assert svg.get('fill')=='#000000' and svg.get('font-family').startswith('Arial,'), f
    for text in svg.iter('{http://www.w3.org/2000/svg}text'):
        assert text.get('fill','#000000')=='#000000' and int(text.get('font-size'))>=23,f
for name in ['years','venues','topics','resources','routes','network','experiment']:
    assert (ROOT/f'figures/{name}.svg').read_bytes()==(DOCS/f'figures/{name}.svg').read_bytes(),name
for f in [ROOT/'cover.svg',DOCS/'atlas.svg',*sorted((DOCS/'assets').glob('*.svg'))]:
    ET.parse(f)
print(dict(counts),'双链接文献',len(paired),'OK')
