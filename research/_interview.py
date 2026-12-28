#!/usr/bin/env python3
"""Interview kit. Run from the root: python3 research/_interview.py
1. research/interview/*.html: the cards for a participant, copies of design/ without the panel of the prototype.
2. research/interview.html: the page of research/docs/interview.md."""
import html, os, re

OUT = 'research/interview/'
START = ['number-card-overdue.html', 'number-card-definition-changed.html']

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
    t = t.replace('href="system/', 'href="../../design/system/').replace('src="system/', 'src="../../design/system/').replace('src="_ctx.js"', 'src="../../design/_ctx.js"')
    for h in re.findall(r'href="([^"#]+\.html)"', t):
        assert re.match(r'(number-card|source-layer|send)', h), f'{f}: leads out of the card to {h}'
        todo.append(h)
    open(OUT + f, 'w').write(t)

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
  <h1>Management meeting, 2:30 PM</h1>
  <div class="message">
    <p class="who">Alex, Marketing<time>2:24 PM</time></p>
    <p>Here is the number for your slide. Weekly active accounts: 18,432.</p>
    <a href="number-card-overdue.html">plumb.app/m/8f2c41</a>
  </div>
</main>
</body>
</html>
''')

# 2. the page
def line(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s); s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    return re.sub(r'\[([^\]]+)\]\(\.\./([^)]+)\)', r'<a href="\2">\1</a>', s)   # the md lies one folder deeper

src = open('research/docs/interview.md').read()
title, body = re.match(r'# (.+?)\n+(.*)', src, re.S).groups()
lead, *parts = re.split(r'(?m)^## ', body)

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
    <div class="dateline"><span>Nobody has been interviewed yet</span><span>Source: <code>research/docs/interview.md</code></span></div>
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
