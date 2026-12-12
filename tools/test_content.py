"""CI check: the generated site carries the content the client asked for.

Run after build/build.py. Fails if a required section, fact or page is missing,
or if a page lacks the basics (title, one h1, meta description).
"""
import os, re, sys
from html.parser import HTMLParser

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
PAGES = ['index.html', 'about.html', 'sky.html', 'air.html', 'fire.html', 'water.html', 'earth.html', 'contact.html', '404.html']


class Text(HTMLParser):
    def __init__(self):
        super().__init__(); self.h1 = 0; self.ids = set(); self.parts = []; self.title = ''; self._t = False; self.desc = None; self._skip = 0
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'h1': self.h1 += 1
        if tag == 'title': self._t = True
        if tag in ('script', 'style'): self._skip += 1
        if tag == 'meta' and a.get('name') == 'description': self.desc = a.get('content')
        if 'id' in a: self.ids.add(a['id'])
    def handle_endtag(self, tag):
        if tag == 'title': self._t = False
        if tag in ('script', 'style'): self._skip -= 1
    def handle_data(self, d):
        if self._t: self.title += d
        elif not self._skip: self.parts.append(d)


def load(name):
    p = Text(); p.feed(open(os.path.join(ROOT, name), encoding='utf-8').read())
    p.text = re.sub(r'\s+', ' ', ' '.join(p.parts)); return p


errors = []
pages = {}
for name in PAGES:
    if not os.path.exists(os.path.join(ROOT, name)):
        errors.append(f'missing page {name}'); continue
    p = pages[name] = load(name)
    if not p.title.strip(): errors.append(f'{name}: empty <title>')
    if p.h1 != 1: errors.append(f'{name}: expected one <h1>, found {p.h1}')
    if not p.desc: errors.append(f'{name}: missing meta description')

REQUIRED = {
    'index.html': {
        'text': ['Pancha Mahabhuta', 'Sky', 'Air', 'Fire', 'Water', 'Earth', 'Five specialised technical verticals',
                 'Mr. Raja Killada', '15', 'IIT Roorkee', 'Build. Protect.', 'Design', 'Supply', 'Erection', 'Commissioning'],
        'ids': ['concept', 'solutions', 'sectors', 'people', 'v-sky', 'v-air', 'v-fire', 'v-water', 'v-earth'],
    },
    'about.html': {
        'text': ['Mr. Raja Killada', 'Founder & Promoter', '16+', '15 industry professionals', '3 mentors from IIT Roorkee',
                 'Vision', 'Mission', 'U62099TS2026PTC225298'],
        'ids': ['company', 'founder', 'team', 'philosophy', 'particulars'],
    },
    'sky.html': {'text': ['Tubular daylighting', 'acoustics', 'Tensile membrane roofing'], 'ids': ['solutions']},
    'fire.html': {'text': ['microcapsules', 'Sticker-type', 'Cord-type', 'Paint-type', 'NBC 2016'], 'ids': ['autonomous', 'solutions']},
    'water.html': {'text': ['18 to 102 kW', 'COP', 'DN50 to DN300', 'Repair clamp'], 'ids': ['heating', 'repair', 'solutions']},
    'earth.html': {'text': ['EN 1433', 'E600', 'V = A × R × C', 'Groundwater recharge', 'PE manholes'], 'ids': ['system', 'channels', 'storage', 'solutions']},
}
for name, req in REQUIRED.items():
    p = pages.get(name)
    if not p: continue
    low = p.text.lower()
    for t in req['text']:
        if t.lower() not in low: errors.append(f'{name}: missing text "{t}"')
    for i in req['ids']:
        if i not in p.ids: errors.append(f'{name}: missing section #{i}')

# Every page links to About and all five element pages (via header/footer)
for name, p in pages.items():
    html = open(os.path.join(ROOT, name), encoding='utf-8').read()
    for target in ['about.html', 'sky.html', 'air.html', 'fire.html', 'water.html', 'earth.html']:
        if f'href="{target}' not in html: errors.append(f'{name}: no link to {target}')

print(f'Checked content on {len(pages)} pages')
if errors:
    print('\n'.join(errors)); sys.exit(1)
print('All content checks passed')
