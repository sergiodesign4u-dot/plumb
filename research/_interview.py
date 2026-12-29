#!/usr/bin/env python3
"""Interview kit. Run from the root: python3 research/_interview.py
Run it after design/_build.py too: a card that changed reaches the participant only through here.
1. research/interview/*.html: the cards for a participant, copies of design/ without the panel of the prototype.
2. research/interview.html: the page of research/docs/interview.md.
It stops when an answer the script waits for is not on the card, or when a page is left over from an older name."""
import glob, html, re

OUT = 'research/interview/'
START = ['number-card-overdue.html', 'number-card-definition-changed.html']
# The address of a page is seen by the participant, so it says nothing about the state. The first part stays: design/_ctx.js knows a page by it.
def name(f): return f.replace('-overdue', '-1').replace('-definition-changed', '-2')
# One story on both cards, for the kit only: July 30, people are counted; August 3, the owner changes it to accounts; August 6, the same link again.
NEW = 'Distinct accounts with at least one session in the last 7 days, counted on the account, not the user.'
OLD = 'Distinct users with at least one session in the last 7 days.'
LINK = 'plumb.app/m/8f2c41?v=6&amp;t=2026-07-30T14:24'
STORY = {'-overdue': [(NEW, OLD), ('Defined on August 3.', 'Defined on June 9.'), (r'\?v=\d+&amp;t=[\d:T-]+', '?v=6&amp;t=2026-07-30T14:25')],
         '-definition-changed': [('18,432', '12,906'), ('2:05', '10:05'), ('2:25', '10:25'), (r'(10:\d5) PM', r'\1 AM'), (r'\?v=\d+&amp;t=[\d:T-]+', '?v=7&amp;t=2026-08-06T10:25')]}
# what the script waits for in the answers, docs/interview.md: words, then drawings and controls that have no words of their own
SAYS = {'number-card-1.html': ['Weekly active customers', '18,432', OLD, 'Data as of 9:05 AM, 5 hours ago', 'Later than expected', 'Owner: Dana Reyes', 'Defined on June 9.', 'analytics@northwind.com'],
        'number-card-2.html': ['12,906', 'Data as of 10:05 AM', 'The definition changed after this link was made', 'Dana Reyes changed it on August 3', 'counted on the account, not the user', 'Definition before August 3', OLD, 'analytics@northwind.com'],
        'send-1.html': ['Copy link', 'Link copied'], 'send-2.html': ['Copy link', 'Link copied']}
SHOWS = {'number-card-1.html': ['<span class="tape" data-state="late" data-run="9:05" data-now="2:25"', 'data-kind="late"', 'href="send-1.html"', 'href="source-layer-1.html"'],
         'number-card-2.html': ['<span class="tape" data-run="10:05" data-now="10:25"', 'data-kind="changed"', '<mark class="mark">accounts</mark>', '<mark class="mark">users</mark>', 'href="send-2.html"', 'href="source-layer-2.html"'],
         'send-1.html': ['id="copied"', 'href="#copied">Copy link'], 'send-2.html': ['id="copied"', 'href="#copied">Copy link']}

# 1. the cards, with every page of the card family they lead to
todo, done = list(START), set()
while todo:
    f = todo.pop()
    if f in done: continue
    done.add(f)
    t = open('design/' + f).read()
    def cut(pat, new=''):
        global t
        t, n = re.subn(pat, new, t, flags=re.S); assert n, f'{f}: nothing to change for {pat}'
    cut(r'<link rel="stylesheet" href="_nav\.css">\n'); cut(r'<script src="_panel\.js"></script>\n'); cut(r'<script src="_nav\.js"></script>\n')
    cut(r'<span class="footer__links">.*?</span>')
    cut(r'\s*<nav class="crumb"[^>]*hidden>.*?</nav>') if 'class="crumb"' in t else None
    t = re.sub(r'\s*<p class="actions" data-wf-when="analyst" hidden>.*?</p>', '', t, flags=re.S)
    t = re.sub(r'<a href="mailto:[^"]*">(.*?)</a>', r'<a href="#main">\1</a>', t)   # the address is invented: no letter may leave
    t = t.replace('\n<script src="_metrics.js"></script>', '')   # a participant sees one metric
    t = t.replace('href="system/', 'href="../../design/system/').replace('src="system/', 'src="../../design/system/').replace('src="_ctx.js"', 'src="../../design/_ctx.js"')
    for h in re.findall(r'href="([^"#]+\.html)"', t):
        assert re.match(r'(number-card|source-layer|send)', h), f'{f}: leads out of the card to {h}'
        todo.append(h)
    for a, b in next(v for k, v in STORY.items() if k in f):
        if a.startswith(r'\?v=') and not f.startswith('send'): continue
        cut(a if '\\' in a else re.escape(a), b)
    t = re.sub(r'href="((?:number-card|source-layer|send)[^"]*)"', lambda m: f'href="{name(m[1])}"', t)
    cut('Weekly active accounts', 'Weekly active customers')   # the real name says "accounts" and would answer for the definition
    plain = re.sub(r'<[^>]+>', '', t)
    for x in SAYS.get(name(f), []): assert x in plain, f'{f}: the script waits for "{x}" and the card does not say it. Repair docs/interview.md and SAYS together'
    for x in SHOWS.get(name(f), []): assert x in t, f'{f}: the script waits for {x} and the card does not have it. Repair docs/interview.md and SHOWS together'
    open(OUT + name(f), 'w').write(t)

open(OUT + 'message.html', 'w').write('''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Message</title>
<meta name="robots" content="noindex">
<style>
  body{margin:0;background:#eceef1;color:#1b1d21;font:16px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Arial,sans-serif}
  main{max-width:560px;margin:0 auto;padding:24px 16px}
  h1{font-size:14px;font-weight:600;color:#50565f;margin:0 0 16px}
  p{margin:0 0 8px}
  .message{background:#fff;border-radius:12px;padding:14px 16px}
  .who{font-weight:600}.who time{font-weight:400;color:#5d636c;font-size:14px;margin-left:8px}
  a{color:#0b57c2;display:inline-block;padding:8px 0;overflow-wrap:anywhere}
</style>
</head>
<body>
<main>
  <h1>Management meeting, July 30, 2:30 PM</h1>
  <div class="message">
    <p class="who">Alex, Marketing<time>2:24 PM</time></p>
    <p>Here is the number for your slide. Weekly active customers: 18,432.</p>
    <a href="number-card-1.html">LINK</a>
  </div>
</main>
</body>
</html>
'''.replace('LINK', LINK))
lost = (set(SAYS) | set(SHOWS)) - {name(f) for f in done}; assert not lost, f'{lost}: the script waits for a page that is not built'
left = {f.split('/')[-1] for f in glob.glob(OUT + '*.html')} - {name(f) for f in done} - {'message.html'}
assert not left, f'{OUT}: {left} are not built any more. Delete them'

# 2. the page
def line(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s); s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    return re.sub(r'\[([^\]]+)\]\(\.\./([^)]+)\)', r'<a href="\2">\1</a>', s)   # the md lies one folder deeper

src = open('research/docs/interview.md').read()
title, body = re.match(r'# (.+?)\n+(.*)', src, re.S).groups()
lead, *parts = re.split(r'(?m)^## ', body)
lead, status = re.fullmatch(r'(.+?)\n\nStatus: (.+?)\.\s*', lead, re.S).groups()   # who has been interviewed is written in the md, not here

def blocks(text):
    out = []
    for b in re.split(r'\n{2,}', text.strip()):
        rows = b.split('\n')
        if b.startswith('### '): out.append(f'<h3>{line(b[4:])}</h3>')
        elif b.startswith('| '):
            cells = [[c.strip() for c in r.strip('| ').split(' | ')] for r in rows]; assert len({len(c) for c in cells if set(c[0]) != {"-"}}) == 1, b[:80]
            out.append('<div class="tw"><table><thead><tr>' + ''.join(f'<th>{line(c)}</th>' for c in cells[0]) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{line(c)}</td>' for c in r) + '</tr>' for r in cells[2:]) + '</tbody></table></div>')
        elif b.startswith('- '): out.append('<ul>' + ''.join(f'<li>{line(r[2:])}</li>' for r in rows) + '</ul>')
        elif b.startswith('> '): out.append('<div class="pull"><p>' + line(b[2:]) + '</p></div>')
        else: out.append(f'<p>{line(b)}</p>')
    return '\n'.join(out)

secs, nav = '', []
for i, p in enumerate(parts, 1):
    h, text = p.split('\n', 1); sid = re.sub(r'\W+', '-', h.lower()).strip('-'); nav.append((sid, h))
    secs += f'<section id="{sid}"><div class="sec-head"><span class="sec-num">{i:02}</span><h2>{line(h)}</h2></div>\n{blocks(text)}\n</section>\n'
old = open('research/jtbd.html').read()
icon = re.search(r'<link rel="icon"[^\n]+', old).group(0); fold = re.search(r"  \(function\(\)\{\n    var mq.*?\}\)\(\);\n", old, re.S).group(0)
open('research/interview.html', 'w').write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} - Plumb</title>
<meta name="description" content="Script, materials and rules of decision for five interviews with people who show numbers at work.">
{icon}
<link rel="stylesheet" href="../_nav.css">
<link rel="stylesheet" href="_page.css">
</head>
<body>
<div class="shell">
  <details class="nav-shell" id="navshell" open>
    <summary>Contents</summary>
    <aside id="sidebar"></aside>
  </details>
  <main class="main">
  <header class="masthead">
    <p class="kicker">Plumb &middot; User Research</p>
    <h1>{title}</h1>
    <p class="standfirst lede">{line(lead.strip())}</p>
    <div class="dateline"><span>{line(status[0].upper() + status[1:])}</span><span>Source: <code>research/docs/interview.md</code></span></div>
  </header>
{secs}  </main>
</div>
<script>
{fold}  window.NAV_BASE = '../';
  window.NAV_SECTIONS = [{', '.join('{id:%r,label:%r}' % n for n in nav)}];
</script>
<script src="../_nav.js"></script>
</body>
</html>
''')
print(f'interview.html: {len(parts)} sections; {len(done)} card pages and the message')
