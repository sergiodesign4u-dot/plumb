"""Builds design/concept/concept.html. Colours are read from design/system/tokens.css, the light ones, contrasts are computed.
Run from the repository root: python3 design/_stand.py"""
import html, re
css = open('design/system/tokens.css').read().split('colour of the dark theme')[0]
C = {n: (v, c.strip()) for n, v, c in re.findall(r'--color-([\w-]+):(#[0-9a-f]{6});\s*/\*(.*?)\*/', css)}
def lum(h):
    f = lambda x: x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4
    r, g, b = (f(int(h[i:i + 2], 16) / 255) for i in (1, 3, 5)); return .2126 * r + .7152 * g + .0722 * b
def ratio(a, b):
    x, y = sorted((lum(C[a][0]), lum(C[b][0]))); return (y + .05) / (x + .05)
def md(s): return re.sub(r'\*(.+?)\*', r'<em>\1</em>', re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', re.sub(r'\[(.+?)\]\((.+?)\)', r'<a href="\2">\1</a>', re.sub(r'`(.+?)`', r'<code>\1</code>', html.escape(s, quote=False)))))
def table(f, head):
    t = open(f).read(); t = t[t.index(head):].split('\n'); i = next(k for k, l in enumerate(t) if l.startswith('|')); rows = []
    while i < len(t) and t[i].startswith('|'): rows.append([md(c.strip()) for c in t[i].strip('|').split(' | ')]); i += 1
    return '<div class="scroll"><table><thead><tr>' + ''.join(f'<th>{c.strip(" |")}</th>' for c in rows[0]) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{c.strip(" |")}</td>' for c in r) + '</tr>' for r in rows[2:]) + '</tbody></table></div>'
D = 'design/concept/docs/'
PAIRS = [('ink', 'tape'), ('ink', 'paper'), ('ink', 'concrete'), ('ink', 'string'), ('soft', 'paper'), ('soft', 'concrete'), ('paper', 'ink'), ('tape', 'ink'), ('on-ink', 'ink')]
assert all(ratio(*p) >= 4.5 for p in PAIRS), 'a pair is below WCAG AA'
STATES = [('number-card', 'Fresh'), ('number-card-overdue', 'Later than expected'), ('number-card-definition-changed', 'Definition changed'), ('number-card-source-down', 'Source is down'), ('number-card-empty', 'Empty'), ('number-card-loading', 'Loading')]
SEC = [('live', 'The language, live', '<p>Real pages in frames. Scroll them and press the buttons. <a href="states.html">All states on one page</a>.</p><div class="live">' + ''.join(f'<figure><figcaption><a href="../{f}.html">{n}</a></figcaption><iframe src="../{f}.html" title="{n}" loading="lazy"></iframe></figure>' for f, n in STATES) + '</div>'),
 ('attributes', 'Attributes', '<p>Every visual decision answers to one of these or to the owner\'s taste.</p>' + table(D + 'concept.md', '## Attributes') + '<h3>Owner\'s taste</h3><p>Refused: three directions held by type alone, as boring. Approved: the tape. The owner named no products, so none are listed.</p>'),
 ('palette', 'Palette', '<div class="sw">' + ''.join(f'<div><i class="c-{n}"></i><b>{n}</b><code>{v}</code><span>{html.escape(c)}</span></div>' for n, (v, c) in C.items()) + '</div><h3>Contrast</h3><div class="scroll"><table><thead><tr><th>Text on ground</th><th>Sample</th><th>Ratio, AA needs 4.5</th></tr></thead><tbody>' + ''.join(f'<tr><td>{a} on {b}</td><td><span class="s c-{b} t-{a}">18,432 accounts</span></td><td>{ratio(a, b):.1f}</td></tr>' for a, b in PAIRS) + '</tbody></table></div>'),
 ('type', 'Type and form', '<p class="disp">18,432</p><p>Big Shoulders Display, 800 and 900. The value, headings, marks on the tape.</p><p class="txt">Distinct accounts with at least one session in the last 7 days, counted on the account, not the user.</p><p>Work Sans, 400 to 600. Everything that is read, the definition first.</p><p>One radius, 6px. One shadow, under the card. Inside the card, blocks run edge to edge.</p>'),
 ('tape', 'The tape', '<p>A ruler of time. The black part is the age of the number. It measures and never grades, and the same times always stand beside it in words.</p>' + '<ul><li><strong>Fresh:</strong> 70 minutes across.</li><li><strong>Later than expected:</strong> 7 hours across, the black runs into the explanation.</li><li><strong>Source is down:</strong> hatching instead of a scale.</li><li><strong>Empty:</strong> a white tape with the time of the query.</li><li><strong>Loading:</strong> the black part moves.</li></ul>'),
 ('contrast', 'The second screen', '<p>The same language in a dense table, node 4.1.</p><iframe class="wide" src="../metric-registry.html" title="Metric registry" loading="lazy"></iframe><p><a href="../metric-registry.html">Open the registry</a></p>'),
 ('references', 'References', '<p>The pictures behind the choice: <a href="references.html">all references on one page</a>.</p>' + table(D + 'references.md', '| Source')),
 ('changes', 'Was to became', '<p>Three places where the screens and the concept disagreed, settled by the owner: <a href="divergences.html">the pairs</a>.</p><div class="was">' + ''.join(f'<figure><figcaption>{n}</figcaption><img src="screens/{f}.jpg" alt="{n}" loading="lazy"></figure>' for f, n in [('card-was', 'Card, wireframe, 360'), ('card-became', 'Card, colour, 360'), ('changed-was', 'Definition changed, wireframe, 360'), ('changed-became', 'Definition changed, colour, 360'), ('registry-was', 'Registry, wireframe, 360'), ('registry-became', 'Registry, colour, 360')]) + '</div><h3>Critique</h3>' + table(D + 'critique.md', '| #'))]
page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Concept - Plumb</title>
<meta name="description" content="The visual language of Plumb: measuring tools, a tape that shows the age of a number, and the look of every state.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@800;900&family=Work+Sans:wght@400;500;600&display=swap">
<link rel="stylesheet" href="../../_nav.css">
<link rel="stylesheet" href="../../research/_page.css">
<style>
  iframe{{ border:1px solid var(--rule); width:100%; height:740px; display:block; }}
  .live,.was{{ display:grid; grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),360px)); gap:24px 16px; align-items:start; }}
  figure{{ margin:0; min-width:0; }} figcaption{{ font-family:var(--sans); font-size:14px; margin-bottom:6px; }}
  .was img{{ display:block; width:100%; height:auto; border:1px solid var(--rule); }}
  .scroll{{ overflow-x:auto; margin-bottom:20px; }} .scroll table{{ min-width:640px; }}
  .sw{{ display:grid; grid-template-columns:repeat(auto-fill,minmax(180px,1fr)); gap:18px; margin-bottom:24px; }}
  .sw i{{ display:block; height:84px; border:1px solid var(--rule); margin-bottom:8px; }} .sw b,.sw code,.sw span{{ display:block; font-size:14px; }}
  .s{{ padding:4px 10px; font-family:"Work Sans",sans-serif; white-space:nowrap; }}
  .disp{{ font:900 clamp(5.5rem,24vw,9rem)/.9 "Big Shoulders Display",sans-serif; }} .txt{{ font:500 1.5rem/1.35 "Work Sans",sans-serif; }}
  {" ".join(f".c-{n}{{background:{v}}} .t-{n}{{color:{v}}}" for n, (v, c) in C.items())}
</style>
</head>
<body>
<div class="shell">
  <details class="nav-shell" id="navshell" open><summary>Contents</summary><aside id="sidebar"></aside></details>
  <main class="main">
  <header class="masthead"><p class="kicker">Plumb &middot; Stage 06 &middot; Concept</p><h1>A tape measure for numbers</h1>
  <p class="standfirst lede">Plumb is a builder's tool by name. The look comes from there: tape yellow, black metal, concrete, string. The tape shows how old a number is and never says whether it is good.</p>
  <div class="dateline"><span>Assembled 2026-12-24</span><span>27 pages in colour</span><span>Source: <code>design/system/tokens.css</code> and <code>design/concept/docs/</code></span></div></header>
  <div class="pull"><span class="label">What this does not prove</span><p>No reader has seen it. That the tape reads as age, and that the orange does not read as an error, are assumptions.</p></div>
''' + ''.join(f'<section id="{i}"><div class="sec-head"><span class="sec-num">{k:02d}</span><h2>{h}</h2></div>{b}</section>\n' for k, (i, h, b) in enumerate(SEC, 1)) + '''  </main>
</div>
<script>
  (function(){ var mq = window.matchMedia('(min-width:900px)'), el = document.getElementById('navshell');
    var sync = function(){ el.open = mq.matches; }; sync(); mq.addEventListener('change', sync); })();
  window.NAV_BASE = '../../';
  window.NAV_SECTIONS = ''' + '[' + ','.join(f"{{id:'{i}',label:'{h}'}}" for i, h, b in SEC) + '];' + '''
</script>
<script src="../../_nav.js"></script>
</body>
</html>
'''
open('design/concept/concept.html', 'w').write(page); print('concept.html,', len(C), 'colours,', len(PAIRS), 'pairs pass AA')
