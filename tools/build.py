#!/usr/bin/env python3
"""Builds one landing page per ad, plus the list of all pages (index.html).
Run from the repo root:  python3 tools/build.py
Words and colors: ads/<path>.json. Words every page shares: ads/_shared.json. Layout and quiz: tools/page.template.html.
Never edit the .html pages in the root by hand. This script writes over them."""
import glob, html, json, os, re

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
SITE = 'https://startafamilylegacy.com/'
UPDATED = '2026-12-29'
ORG = {'@type': 'Organization', 'name': 'Family Legacy On Demand', 'url': 'https://familylegacyondemand.com/', 'logo': SITE + 'assets/app-512.png'}
SHARED = json.load(open('ads/_shared.json', encoding='utf-8'))
TEMPLATE = open('tools/page.template.html', encoding='utf-8').read()
e = html.escape
js = lambda o: json.dumps(o, ensure_ascii=False).replace('</', '<\\/')
plain = lambda s: re.sub(r'<[^>]+>', '', s)
items = lambda x: ''.join(f'<li>{i}</li>' for i in x)

def section(s):
    top = f'<h2>{s["heading"]}</h2>\n  <p class="lead">{s["lead"]}</p>'
    if s['type'] == 'answer':
        (a, b), (c, d) = s['yes'], s['no']
        body = f'<div class="who">\n    <div><h3>{a}</h3><ul>{items(b)}</ul></div>\n    <div class="no"><h3>{c}</h3><ul>{items(d)}</ul></div>\n  </div>'
    elif s['type'] == 'steps':
        body = '<ol class="steps">' + ''.join(f'<li><b>{a}</b>{b}</li>' for a, b in s['items']) + '</ol>'
    elif s['type'] == 'bars':
        body = '<div class="bars">\n' + ''.join(f'    <div{" class=" + chr(34) + "tiny" + chr(34) if w < 10 else ""}><p><span>{a}</span><b>{b}</b></p><i style="width:{w}%"></i></div>\n' for a, b, w in s['rows']) + '  </div>'
        if s.get('note'): body += f'\n  <p class="note">{s["note"]}</p>'
    else: raise SystemExit(f'Unknown section type {s["type"]}')
    return f'<section{" class=" + chr(34) + "scale" + chr(34) if s["type"] != "answer" else ""}><div class="w">\n  {top}\n  {body}\n</div></section>'

def said(s):
    """The answer in plain words, for search engines and AI answers. It is the same text people see."""
    extra = ' ' + ' '.join(f'{a}: {b}' for a, b in s['items']) if s['type'] == 'steps' else ' ' + plain(s['note']) if s.get('note') else ''
    return [s['heading'], plain(s['lead']) + extra]

def build(a):
    url, art, f = SITE + a['path'], a['tag'], a['fix']
    faq = a['faq'] + [x for x in SHARED['faq'] if x[0] not in a.get('common_skip', [])]
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebPage', '@id': url, 'url': url, 'name': a['title'], 'description': a['description'], 'dateModified': UPDATED, 'inLanguage': 'en-US', 'publisher': ORG,
         'primaryImageOfPage': f'{SITE}assets/ads/{art}-og.jpg', 'about': a['about']},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': x}} for q, x in [said(s) for s in a['sections'] if s['heading'].endswith('?')] + faq]}]}
    fix = '\n  '.join(f'<p>{p}</p>' for p in f.get('text', SHARED['fix']))
    body = '\n'.join(section(s) for s in a['sections']) + f'''
<section class="fix"><div class="g">
  <img src="/assets/ads/{art}-after.webp" srcset="/assets/ads/{art}-after-sm.webp 800w, /assets/ads/{art}-after.webp 1200w" sizes="(max-width:899px) 100vw, 55vw" alt="{e(f['alt'])}" width="1200" height="896" loading="lazy">
  <div class="w t"><h2>{f['heading']}</h2>
  {fix}
  <a class="btn" href="#quiz">{a['button']}</a></div>
</div></section>'''
    r = {'TITLE': e(a['title']), 'DESC': e(a['description']), 'OG': e(a.get('share_title', a['headline'])), 'SLUG': a['path'], 'ART': art, 'ALT': e(a['alt']), 'H1': a['headline'], 'SUB': a['sub'],
         'BILLH': a['bill_heading'], 'BILLP': SHARED['bill_line'], 'BILLBTN': SHARED['bill_button'], 'CTA': a['button'], 'BODY': body, 'SOURCES': a['sources'], 'LD': js(ld),
         'FAQ': '\n'.join(f'<details{" open" if i == 0 else ""}><summary>{e(q)}</summary><p>{e(x)}</p></details>' for i, (q, x) in enumerate(faq)),
         'VARS': ';'.join(f'--{k}:{v}' for k, v in a['colors'].items()), 'AD': js({'slug': art, 'name': a['name'], 'said': a['said']})}
    t = TEMPLATE
    for k, v in r.items(): t = t.replace('{{' + k + '}}', v)
    left = re.findall(r'\{\{[A-Z0-9]+\}\}', t)
    if left: raise SystemExit(f'{a["path"]}: nothing given for {left}')
    for x in ('', '-sm', '-after', '-after-sm'):
        if not os.path.exists(f'assets/ads/{art}{x}.webp'): raise SystemExit(f'{a["path"]}: missing assets/ads/{art}{x}.webp')
    open(a['path'] + '.html', 'w', encoding='utf-8').write(t)

ads = sorted((json.load(open(p, encoding='utf-8')) for p in glob.glob('ads/*.json') if not p.endswith('_shared.json')), key=lambda a: a['order'])
for a in ads: build(a)
cards = '\n'.join(f'<li><a href="/{a["path"]}"><img src="/assets/ads/{a["tag"]}-sm.webp" width="800" height="597" alt="" loading="lazy"><b>{a["name"]}</b><span>{a["headline"]}</span><small>startafamilylegacy.com/{a["path"]}</small></a></li>' for a in ads)
open('index.html', 'w', encoding='utf-8').write(open('tools/index.template.html', encoding='utf-8').read().replace('{{CARDS}}', cards).replace('{{COUNT}}', str(len(ads))))
print(f'{len(ads)} pages built')
