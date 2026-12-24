"""Builds design/overview.html, the door to stage 07, and the registry inside design/_nav.js.
Screens and states come from wireframes/_nav.js, "in colour" means the file exists in design/. Run: python3 design/_hub.py"""
import html, json, os, re, subprocess
wf = json.loads(subprocess.run(['node', '-e', 'global.window={};const s=require("fs").readFileSync("wireframes/_nav.js","utf8");eval(s.slice(0,s.indexOf("window.WF_GLOBALS")));console.log(JSON.stringify(window.WF_NAV))'], capture_output=True, text=True, check=True).stdout)
SAMPLE = {'3.2', '4.4', '6.1', '6.5', '7.1'}   # approved by the owner 2026-12-24, with the empty registry
done = lambda f: bool(f) and os.path.exists('design/' + f)
groups = {}
for s in wf:
    if s.get('kind') == 'component': continue
    groups.setdefault(s['cluster'].split('. ')[1], []).append(dict(label=s['label'], node=s['node'], file=s['file'], done=done(s['file']), later=s['scope'] != 'MVP',
        states=[dict(label=x['label'], file=x['file'], done=done(x['file'])) for x in s['states'] if x['file']]))
reg = [dict(group=g, screens=v) for g, v in groups.items()]
p = 'design/_nav.js'; js = open(p).read()
a, b = js.index('/* registry:start */'), js.index('/* registry:end */')
open(p, 'w').write(js[:a] + '/* registry:start */\nwindow.DESIGN_NAV = ' + json.dumps(reg, ensure_ascii=False, indent=1) + ';\n' + js[b:])

every = [s for g in reg for s in g['screens']]; col = [s for s in every if s['done']]
pages = sum(1 + sum(x['done'] for x in s['states']) for s in col)
e = html.escape
def card(s):
    k = sum(x['done'] for x in s['states'])
    if s['done']: c, st, meta = 'is-colour', 'Ready', f'{1 + k} of {1 + len(s["states"])} pages'
    else: c, st, meta = 'is-grey', 'Next' if s['node'] in SAMPLE else 'After the MVP' if s['later'] else 'Grey', 'opens the wireframe'
    chips = ''.join(f'<a class="o-chip{"" if x["done"] else " is-grey"}" href="{x["file"] if x["done"] else "../wireframes/" + x["file"]}">{e(x["label"])}</a>' for x in s['states'])
    return (f'<li class="o-card {c}"><p class="o-top"><span>{s["node"]}</span><span>{st}</span></p><h3><a href="{s["file"] if s["done"] else "../wireframes/" + s["file"]}">{e(s["label"])}</a></h3><p class="o-meta">{meta}</p>'
            + (f'<div class="o-chips">{chips}</div>' if chips else '') + '</li>')
sid = lambda g: re.sub(r'[^a-z]+', '-', g.lower()).strip('-')
def group(g):
    n = sum(s['done'] for s in g['screens'])
    return f'<section id="{sid(g["group"])}"><div class="sec-head"><h2>{e(g["group"])}</h2><span class="sec-num">{n} of {len(g["screens"])}</span></div><ul class="o-cards">{"".join(map(card, g["screens"]))}</ul></section>'
sections = json.dumps([dict(id=sid(g['group']), label=g['group']) for g in reg] + [dict(id='kit', label='Kit and tokens')])
page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>UI + Visual, all screens - Plumb</title>
<meta name="robots" content="noindex">
<link rel="stylesheet" href="../_nav.css">
<link rel="stylesheet" href="../research/_page.css">
<style>
/* the hub only: a page of the project, not of the product. Yellow is the tape of the product and means "in colour" */
.main{{flex:1}}.sec-head .sec-num{{margin-left:auto}}
.o-cards{{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,260px),1fr));gap:12px;max-width:none;margin:0;padding:0;list-style:none}}
.o-card{{position:relative;margin:0;padding:14px 16px 16px;border:1px solid var(--ink);border-radius:6px;font-family:var(--sans)}}
.o-card.is-colour{{background:#ffc917}}.o-card.is-grey{{border:1px dashed var(--muted)}}
.o-card h3{{margin:10px 0 2px;font-size:18px;line-height:1.25}}.o-card h3 a{{color:var(--ink);text-decoration:none}}
.o-card h3 a::after{{content:"";position:absolute;inset:0;border-radius:6px}}.o-card:hover h3 a{{text-decoration:underline}}
.o-card h3 a:focus-visible{{outline:0}}.o-card h3 a:focus-visible::after{{outline:3px solid var(--ink);outline-offset:2px}}
.o-top{{display:flex;justify-content:space-between;margin:0;font-size:13px}}.o-meta{{margin:0;font-size:13px}}.is-grey .o-top,.is-grey .o-meta{{color:var(--muted)}}
.o-chips{{position:relative;display:flex;flex-wrap:wrap;gap:6px;margin-top:14px}}
.o-chip{{padding:4px 10px;border:1px solid var(--ink);border-radius:99px;background:#fff;color:var(--ink);font-size:12.5px;line-height:1.4;text-decoration:none}}.o-chip:hover{{background:var(--ink);color:#fff}}
.o-chip.is-grey{{border:1px dashed var(--muted);background:none;color:var(--muted)}}.is-colour .o-chip.is-grey{{border-color:var(--ink);color:var(--ink)}}.o-chip.is-grey:hover{{background:#fff;color:var(--ink)}}
</style>
</head>
<body>
<div class="shell">
  <details class="nav-shell" id="navshell" open><summary>Contents</summary><aside id="sidebar"></aside></details>
  <main class="main">
  <header class="masthead"><p class="kicker">Plumb &middot; Stage 07 &middot; UI + Visual</p><h1>All screens</h1>
  <p class="standfirst lede">A yellow card is ready and opens the product in colour, with the list of screens beside it. A dashed one is still grey and opens its wireframe.</p>
  <div class="dateline"><span>{len(col)} of {len(every)} screens ready</span><span>{pages} pages with their states</span><span>In progress</span></div></header>
{chr(10).join(map(group, reg))}
<section id="kit"><div class="sec-head"><h2>Kit and tokens</h2></div><ul class="o-cards"><li class="o-card is-colour"><p class="o-top"><span>Kit</span><span>Ready</span></p><h3><a href="kit/kit.html">Kit of components</a></h3><p class="o-meta">43 components with their states, four blocks of the product page, every colour, size and space</p></li></ul></section>
  </main>
</div>
<script>
  (function(){{ var mq = window.matchMedia('(min-width:900px)'), el = document.getElementById('navshell');
    var sync = function(){{ el.open = mq.matches; }}; sync(); mq.addEventListener('change', sync); }})();
  window.NAV_BASE = '../';
  window.NAV_SECTIONS = {sections};
</script>
<script src="../_nav.js"></script>
</body>
</html>
'''
open('design/overview.html', 'w').write(page)
print(f'overview.html: {len(col)} of {len(every)} screens in colour, {pages} pages')
