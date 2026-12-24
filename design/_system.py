"""Builds the foundation pages of the showcase in design/kit/ from design/system/tokens.css and docs/architecture.md.
Every colour, size and contrast on a page is read or computed from the tokens. It also rewrites the measured figures in the comments
of tokens.css and stops when a pair with a limit fails. Run from the repository root: python3 design/_system.py"""
import html, re
T = 'design/system/tokens.css'
src = open(T).read()
esc = lambda s: html.escape(s, quote=False)
prim_t, sem = src.split('/* ---------- SEMANTIC'); light_t, dark_t = sem.split('[data-theme="dark"]{')
PRIM = [(n, v, (c or '').strip()) for n, v, c in re.findall(r'^  --([\w-]+):([^;]+);(?:  /\* (.*?) \*/)?$', prim_t, re.M)]
P = {n: v for n, v, _ in PRIM}
DARK = dict(re.findall(r'--([\w-]+):var\(--([\w-]+)\);', dark_t))
ROLES, group = [], ''
for l in light_t.split('\n'):
    g = re.match(r'  /\* ([A-Z]{3,}.*?) \*/$', l)
    if g: group = g[1]
    m = re.match(r'  --([\w-]+):var\(--([\w-]+)\);  /\* (.*) \*/$', l)
    if m: ROLES.append([m[1], m[2], DARK[m[1]], m[3], group.split('.')[0]])
LV = {r[0]: (r[1], r[2]) for r in ROLES}
assert set(LV) == set(DARK), 'a role without a pair'
def lum(h):
    f = lambda x: x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4
    r, g, b = (f(int(h[i:i + 2], 16) / 255) for i in (1, 3, 5)); return .2126 * r + .7152 * g + .0722 * b
def ratio(a, b): x, y = sorted((lum(P[a]), lum(P[b]))); return (y + .05) / (x + .05)
MEAS = {}
for r in ROLES:
    m = re.search(r' On ([\w, -]+): light [\d./]+, dark [\d./]+, (limit ([\d.]+)|no limit)\.', r[3])
    if not m: continue
    gs = [('' if g.startswith('tape-') else 'bg-') + g for g in m[1].split(', ')]; lim = float(m[3] or 0)
    rows = [(g, ratio(r[1], LV[g][0]), ratio(r[2], LV[g][1])) for g in gs]; MEAS[r[0]] = (rows, lim)
    for g, a, b in rows: assert min(a, b) >= lim, f'{r[0]} on {g}: {a:.2f} light, {b:.2f} dark, limit {lim}'
    f = lambda i: '/'.join(f'{x[i]:.1f}' for x in rows)
    src = src.replace(r[3], r[3][:m.start()] + f' On {m[1]}: light {f(1)}, dark {f(2)}, {m[2]}.')
    r[3] = r[3][:m.start()]
open(T, 'w').write(src)

md1 = lambda s: re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', re.sub(r'`(.+?)`', r'<code>\1</code>', esc(s)))
def table(head, rows, cls=''): return f'<div class="kit-scroll" tabindex="0"><table class="{cls}"><thead><tr>' + ''.join(f'<th scope="col">{h}</th>' for h in head) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table></div>'
def md(t):
    out, L, i = [], t.split('\n'), 0
    while i < len(L):
        l = L[i]
        if l.startswith('|'):
            rows = []
            while i < len(L) and L[i].startswith('|'): rows.append([md1(c.strip()) for c in L[i].strip('|').split('|')]); i += 1
            out.append(table(rows[0], rows[2:])); continue
        m = re.match(r'(- |\d+\. )', l)
        if m:
            tag = 'ul' if l[0] == '-' else 'ol'; it = []
            while i < len(L) and re.match(r'(- |\d+\. )', L[i]): it.append('<li>' + md1(re.sub(r'^(- |\d+\. )', '', L[i])) + '</li>'); i += 1
            out.append(f'<{tag}>' + ''.join(it) + f'</{tag}>'); continue
        if l.strip(): out.append(f'<p>{md1(l)}</p>')
        i += 1
    return ''.join(out)
def page(f, title, lead, secs):
    b = ''.join(f'<section class="kit-sheet{" kit-ask" if i.startswith("decide") else ""}" id="{i}"><h2>{h}</h2>{t}</section>\n' for i, h, t in secs)
    nav = ','.join(f'["{i}","{h}"]' for i, h, _ in secs)
    open(f'design/kit/{f}.html', 'w').write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} - Plumb system</title>
<meta name="robots" content="noindex">
<link rel="stylesheet" href="../system/tokens.css">
<link rel="stylesheet" href="../system/base.css">
<link rel="stylesheet" href="_page.css">
<script src="_theme.js"></script>
</head>
<!-- Built by python3 design/_system.py. Do not edit by hand. -->
<body data-state="plain">
<nav id="kit-panel" aria-label="Pages of the system"></nav>
<main class="kit">
<header class="kit-top"><h1>{title}</h1><p>{lead}</p></header>
{b}</main>
<script>window.KIT_SECTIONS=[{nav}]</script>
<script src="_nav.js"></script>
</body>
</html>
''')
def frame(f, cap, css='', dark=False, h=0, to=''): return f'<figure><figcaption>{cap}</figcaption><iframe src="../{f}.html" title="{cap}, {f}" loading="lazy"' + (f' data-css="{css}"' if css else '') + (' data-dark' if dark else '') + (f' data-to="{to}"' if to else '') + (f' style="height:{h}px"' if h else '') + '></iframe></figure>'
pair = lambda *x: '<div class="kit-pair">' + ''.join(x) + '</div>'

# rules
a = open('design/kit/docs/architecture.md').read().split('\n## ')
page('architecture', 'Rules', esc(a[0].split('\n', 1)[1].strip()), [(re.sub(r'\W+', '-', s.split('\n')[0].lower()).strip('-'), esc(s.split('\n')[0]), md(s.split('\n', 1)[1])) for s in a[1:]])

# colour
def sample(r, k):
    n, g = r[0], (MEAS.get(r[0]) or ([('bg-surface',)], 0))[0][0][0]
    if n.startswith('bg-') and n not in MEAS: inner, g = '<span>Aa</span>', n
    elif n.startswith('text-'): inner = f'<span style="color:var(--{n})">Aa 18,432</span>'
    elif n.startswith('line-'): inner = f'<i class="is-line" style="border-color:var(--{n})"></i>'
    else: inner = f'<i style="background:var(--{n})"></i>'
    ink = '--text-on-inverse' if n == 'bg-inverse' else '--text-disabled' if n == 'bg-disabled' else '--text-primary'
    return f'<span class="kit-role" data-theme="{k}" style="background:var(--{g});color:var({ink})">{inner}</span>'
rows, last = '', ''
for r in ROLES:
    if r[4] != last: last = r[4]; rows += f'<tr class="kit-group-row"><td colspan="6">{last.capitalize()}</td></tr>'
    ms, lim = MEAS.get(r[0], ([], 0))
    rows += f'<tr><td><code>--{r[0]}</code><br><small>{esc(r[3])}</small></td><td>{sample(r, "light")}<small>{r[1][6:]}</small></td><td>{sample(r, "dark")}<small>{r[2][6:]}</small></td><td>' + ('<br>'.join('on ' + x[0].replace('bg-', '') for x in ms) or 'by the text on it') + '</td><td class="kit-num">' + ('<br>'.join(f'{x[1]:.1f} / {x[2]:.1f}' for x in ms) or '') + '</td><td>' + (f'{lim:g}, passes' if lim else 'none' if ms else '') + '</td></tr>'
SCREENS = [('number-card', 'Number card'), ('number-card-definition-changed', 'Definition changed'), ('metric-registry', 'Registry'), ('define-metric-delete', 'Deleting a metric'), ('product-page', 'Product page')]
sw = lambda ns: '<div class="kit-sw">' + ''.join(f'<div><i style="background:var(--{n})"></i><b>{n[6:]}</b><code>{v}</code><small>{esc(c)}</small></div>' for n, v, c in ns) + '</div>'
cols = [x for x in PRIM if x[0].startswith('color-')]; i = next(k for k, x in enumerate(cols) if x[0] == 'color-night')
page('color', 'Colour', f'{len(cols)} colours, {len(ROLES)} roles. A colour is a paint, a role is a job. The dark theme changes the roles and leaves the colours alone.', [
 ('decide-dark', 'Dark theme, to accept', '<p>Real screens, light and dark. The dark ones are a trial: the roles were put under the present kit by a script. The product itself does not have a dark theme yet.</p><p>The ground under a number becomes a dark yellow. The tape stays bright. The main button turns white. Orange still means only a changed definition.</p>' + ''.join(f'<h3>{n}</h3>' + pair(frame(f, 'Light'), frame(f, 'Dark', 'theme', True)) for f, n in SCREENS)),
 ('decide-edge', 'One thin edge, to accept', '<p>In the registry the black end of the small tape is the age of the number. On a dark sheet it disappears, so every small tape gets an edge of 1px, as the hatched one already has. In the light theme the change is hardly visible.</p><div class="kit-pair">' + ''.join(f'<div class="kit-role" data-theme="{t}" style="width:auto;height:auto;padding:24px;background:var(--bg-surface);color:var(--text-primary);display:block;place-items:normal"><b>{h}, now</b><span class="sign sign-small is-now" style="margin:12px 0 24px"></span><b>{h}, with the edge</b><span class="sign sign-small" style="margin-top:12px"></span></div>' for t, h in (('light', 'Light'), ('dark', 'Dark'))) + '</div>'),
 ('roles', 'Roles', '<p>The sample stands on the ground it is measured on. Contrast is written light / dark.</p><div class="kit-scroll" tabindex="0"><table class="kit-roles"><thead><tr><th scope="col">Role</th><th scope="col">Light</th><th scope="col">Dark</th><th scope="col">Measured</th><th scope="col">Contrast</th><th scope="col">Limit</th></tr></thead><tbody>' + rows + '</tbody></table></div>'),
 ('palette', 'Colours', '<h3>In the product since stage 06 and 07</h3>' + sw(cols[:i]) + '<h3>New, for the dark theme only</h3>' + sw(cols[i:]))])

# typography
TXT = {'value': '18,432', 'figure': '18,432', 'head': 'Metrics 12', 'absent': 'No value can be shown', 'title': 'Where this number came from', 'def': 'Distinct accounts with at least one session in the last 7 days, counted on the account, not the user.', 'name': 'Weekly active accounts', 'lede': 'Weekly active accounts', 'body': 'Owner: Dana Reyes, Analytics. Defined on August 3.', 'small': 'Expected hourly. Queried at 2:25 PM',
 'initials-large': 'DR', 'tile': 'Distinct accounts', 'owner': 'Dana Reyes', 'wordmark': 'Plumb', 'tape': '2:25', 'lost': 'plumb.app/m/8f2c41', 'drawing': 'Your source', 'initials': 'DR', 'state': 'Data as of 2:05 PM, 20 minutes ago', 'strong': 'Is this a BI tool?', 'initials-small': 'DR'}
W = dict(value=(900, .86), figure=(900, .9), head=(900, .9), absent=(900, .95), title=(900, 1), name=(800, 1.05), tile=(800, 1.2), owner=(800, 1), wordmark=(900, 1), tape=(800, 1), lost=(800, 1), drawing=(800, 1), initials=(800, 1)); W['initials-large'] = W['initials-small'] = (800, 1); W['def'] = (500, 1.32); W['lede'] = W['state'] = W['strong'] = (600, 1.3)
def px(v, w):
    m = re.match(r'clamp\(([\d.]+)rem,([\d.]+)(vw|cqi),([\d.]+)rem\)', v)
    return round(float(v[:-3]) * 16, 1) if not m else round(min(max(float(m[1]) * 16, float(m[2]) * w / 100), float(m[4]) * 16), 1)
sizes = sorted(((n[5:], v, c) for n, v, c in PRIM if n.startswith('size-')), key=lambda x: (-px(x[1], 360), -px(x[1], 1280)))
OUT = {'drawing': ('name', '24px becomes 28px'), 'owner': ('wordmark', '36px becomes 32px'), 'lost': ('def', 'a second fluid 20 to 28px becomes 20 to 26px')}
def ty(n, v, c):
    w, lh = W.get(n, (400, 1.5)); disp = w >= 800; p, d = px(v, 360), px(v, 1280)
    drop = ';padding-bottom:.14em' if n in ('value', 'figure') else ''  # the comma hangs below the line
    return f'<div class="kit-type"><span style="font:{w} var(--size-{n})/{lh} var(--font-{"display" if disp else "text"}){drop}">{TXT[n]}</span><small><b>--size-{n}</b> &middot; {p:g}px' + (f' on a phone, {d:g}px at 1280' if p != d else '') + f' &middot; {w} &middot; line {lh:g}' + (f' &middot; {esc(c)}' if c else '') + (f' &middot; <b>proposed: goes into --size-{OUT[n][0]}</b>' if n in OUT else '') + '</small></div>'
n0 = len(sizes)
page('typography', 'Typography', f'Two fonts, both served from the project. Big Shoulders Display carries numbers and headings, Work Sans everything that is read.', [
 ('decide-sizes', f'From {n0} sizes to {n0 - len(OUT)}, to accept', '<p>Three sizes are one step away from a neighbour and do the same work. Tried on 48 pages at 320, 360 and 1280px: nothing leaves the edge, no line wraps anew.</p>' + table(['Size', 'Goes into', 'Change', 'Where'], [('drawing', 'name', OUT['drawing'][1], 'Names over the drawing: product page, privacy'), ('owner', 'wordmark', OUT['owner'][1], 'Name of the owner on a tile: product page'), ('lost', 'def', OUT['lost'][1], 'The address in the drawing: 404')]) + ''.join(f'<h3>{t}</h3>' + pair(frame(f, 'Now', h=h, to=s), frame(f, 'Proposed', 'trial-text', h=h, to=s)) for t, f, s, h in (('Names over the drawing', 'product-page', '.transfer', 560), ('Name of the owner', 'product-page', '.tile__owner,.tile--ink', 420), ('Address of a lost link', 'error-404', 'main', 520)))),
 ('scale', 'The scale', '<p>From the largest to the smallest, in words from the product.</p>' + ''.join(ty(*x) for x in sizes)),
 ('weights', 'Fonts and weights', table(['Font', 'Weight', 'Work'], [('Big Shoulders Display', '900', 'Value, headings, wordmark'), ('Big Shoulders Display', '800', 'Name in a row, time on the tape, initials'), ('Work Sans', '600', 'Buttons, labels, main line of a state'), ('Work Sans', '500', 'The definition, sentence of a tile'), ('Work Sans', '400', 'Everything else'), ('The system monospace', '400', 'Only the query and an address that is copied')])),
 ('measure', 'Lines', table(['What', 'Value', 'Where'], [('Line height, display', '.86 to 1.05', 'Value, headings, names'), ('Line height, reading', '1.3 to 1.5', 'Definition 1.32, text 1.5'), ('Length of a line', '62 characters', 'Text of a section, a hint'), ('Length of a line', '46 characters', 'Sentence under a heading')]) + '<p style="max-width:62ch">The person presenting a number usually did not compute it and often cannot see how it was built. When somebody asks about it in the meeting, they have no way to check.</p><p><small>The paragraph above is 62 characters wide.</small></p>')])

# geometry
FOLD = {2: 4, 6: 8, 10: 12, 14: 12, 18: 16, 22: 24, 26: 24, 28: 24, 34: 32, 42: 40, 72: 64}
sp = [int(n[6:]) for n in P if re.fullmatch(r'space-\d+', n)]; keep = [x for x in sp if x not in FOLD]
step = lambda x, out: f'<div class="kit-step{" is-out" if out else ""}"><b>{x}</b><span><i style="width:{x * 2}px"></i>' + ('leaves the scale: a measure of the tape' if x == 42 else f'goes into {FOLD[x]}' if out else '') + '</span></div>'
val = lambda n: f'<code>--{n}</code><small>{P[n]}</small>'
page('geometry', 'Geometry', 'Spaces, controls, corners and the frame of a page. A theme changes none of them.', [
 ('decide-spaces', f'From {len(sp)} spaces to {len(keep)}, to accept', f'<p>The kit grew by eye, so 10, 12 and 14px do the same work. The proposal keeps {len(keep)} steps and moves every other space to its neighbour. The rulers of the tape keep their own numbers.</p><p>Tried on 48 pages at 320, 360 and 1280px: nothing leaves the edge, no button changes its height, no line wraps anew. A page grows by at most 22px. The registry gets 60px shorter on a computer, because its rows close up by 4px.</p><div class="kit-steps">' + ''.join(step(x, x in FOLD) for x in sp) + '</div><p><small>Bars are drawn at double size.</small></p>' + ''.join(f'<h3>{n}</h3>' + pair(frame(f, 'Now'), frame(f, 'Proposed', 'trial-spaces')) for f, n in (('number-card-definition-changed', 'Number card'), ('metric-registry', 'Registry'), ('define-metric-editing', 'Form')))),
 ('fluid', 'Spaces that follow the width', table(['Name', 'Value', 'Work'], [(f'<code>--{n}</code>', f'<code>{v}</code>', esc(c)) for n, v, c in PRIM if n.startswith('space-') and not n[6:].isdigit()])),
 ('controls', 'Controls', '<div class="kit-boxes">' + ''.join(f'<div><i style="height:{P[n]};border-radius:var(--radius-card)">{P[n]}</i>{val(n)}<small>{esc(c)}</small></div>' for n, v, c in PRIM if n.startswith('control')) + '</div>'),
 ('corners', 'Corners, borders, shadows', '<div class="kit-boxes">' + ''.join(f'<div><i style="border-radius:var(--{n})' + (';width:84px' if n == 'radius-round' else '') + f'"></i>{val(n)}</div>' for n in P if n.startswith('radius')) + '</div><div class="kit-boxes">' + ''.join(f'<div><i style="border:0;border-bottom:var(--{n}) solid var(--line-strong)"></i>{val(n)}</div>' for n in P if n.startswith('border')) + '</div><div class="kit-pair">' + ''.join(f'<div data-theme="light" style="padding:32px 32px 72px;background:var(--{g});color:var(--text-primary)"><div style="padding:24px;border-radius:var(--radius-card);background:var(--bg-surface);box-shadow:var(--{n})"><code>--{n}</code></div></div>' for n, g in (('shadow-card', 'bg-page-value'), ('shadow-plain', 'bg-page'))) + '</div>'),
 ('frame', 'The frame of a page', table(['What', 'Value', 'Where'], [('Card and form', '760px', 'Number card, dialog behind it'), ('Wide page', '1200px of content, at least 16px at the side', 'Registry, public pages: <code>--space-gutter</code>'), ('Page turns wide', '700px', 'Registry becomes a table, dialog leaves the bottom'), ('Two columns', '900px', 'Product page, documents'), ('Small phone', '520px', 'Buttons close up')]) + '<p>Stage 10 reviews these widths.</p>'),
 ('motion', 'Movement', '<p>Three endless movements: the skeleton of a value, the tape while a number loads, the line while a connection is tested. One change of colour takes .2s. All stop when a person asked their system for less motion. Stage 11 gives them names.</p>')])

# drawn signs
sg = lambda cls, n, t, inner='', st='': f'<div><span class="sign {cls}"' + (f' style="{st}"' if st else '') + f'>{inner}</span><b>{n}</b><small>{t}</small></div>'
page('signs', 'Drawn signs', 'Plumb has no icons. Its signs are drawn by the stylesheet, and each one always stands beside words that say the same.', [
 ('tape', 'The tape on a card', '<div class="kit-signs">' + sg('sign-tape', 'Data as of', 'The black part is the age, 70 minutes across') + sg('sign-tape is-late', 'Later than expected', '7 hours across') + sg('sign-tape is-down', 'Source is down', 'Hatch in place of a scale') + sg('sign-tape is-empty', 'Empty', 'A scale without yellow') + sg('sign-changed', 'Definition changed', 'Orange, and nowhere else', 'The definition changed after this link was made') + '</div>'),
 ('small', 'The tape in a row', '<div class="kit-signs">' + sg('sign-small', 'As of', '16px high, black at the end', st='--w:4.2%') + sg('sign-small', 'Later than expected', 'More black', st='--w:66.7%') + sg('sign-small is-down', 'Source is down', 'Hatch') + '</div>'),
 ('line', 'The line of a connection', '<div class="kit-signs">' + sg('sign-line is-none', 'Not tested', 'Dashes. While testing they move') + sg('sign-line', 'Connected', 'Solid') + sg('sign-line is-off', 'Broken', 'The test failed, the source is down or the link is lost') + '</div>'),
 ('signs', 'Signs of controls', '<div class="kit-signs">' + sg('sign-plus', 'Opens', 'A question, 18px') + sg('sign-minus', 'Closes', 'The same question, open') + sg('sign-arrow', 'Choice from a list', 'Select, 16px') + sg('sign-owner', 'Owner', 'Initials, one look for every person', 'DR') + '</div>')])

# hub
inv = open('design/kit/docs/inventory.md').read(); inv = inv[inv.index('## Consolidation'):]
COMP = re.findall(r'^\| (atoms|molecules|organisms) \| \*\*(.+?)\*\* \|', inv, re.M); assert len(COMP) == 50, len(COMP)
reg = [(g, re.findall(r"file: '(.*?)', label: '(.*?)', blurb: '(.*?)'", b)) for g, b in re.findall(r"group: '(\w+)', pages: \[(.*?)\n  \]", open('design/kit/_nav.js').read(), re.S)]
card = lambda f, l, b, cls='is-colour': f'<li class="o-card {cls}"><h3><a href="{f}">{l}</a></h3><p class="o-meta">{b}</p></li>'
css = re.search(r'<style>.*?</style>', open('design/overview.html').read(), re.S)[0]
sec = [('foundations', 'Foundations', '<p>What everything else is made of. Four decisions wait on three of these pages.</p><ul class="o-cards">' + ''.join(card(*x) for x in reg[0][1]) + '</ul>')]
for l in ('atoms', 'molecules', 'organisms'):
    c = [n for x, n in COMP if x == l]; sec.append((l, l.capitalize(), f'<p>0 of {len(c)} have their own file. Built at step 5.</p><p class="o-chips">' + ''.join(f'<span class="o-chip is-grey">{n}</span>' for n in c) + '</p>'))
sec.append(('checks', 'Checks', '<ul class="o-cards">' + ''.join(card(*x, 'is-plain') for x in reg[1][1]) + '</ul>'))
open('design/kit/overview.html', 'w').write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Tokens + Components - Plumb</title>
<meta name="robots" content="noindex">
<link rel="stylesheet" href="../../_nav.css">
<link rel="stylesheet" href="../../research/_page.css">
{css}
</head>
<!-- Built by python3 design/_system.py. Do not edit by hand. -->
<body>
<div class="shell">
  <details class="nav-shell" id="navshell" open><summary>Contents</summary><aside id="sidebar"></aside></details>
  <main class="main">
  <header class="masthead"><p class="kicker">Plumb &middot; Stage 08</p><h1>Tokens + Components</h1>
  <p class="standfirst lede">The kit of stage 07, split into a system: values with roles, two themes, one file for each of 50 components. The coloured screens move to it at step 8.</p></header>
''' + ''.join(f'<section id="{i}"><div class="sec-head"><h2>{h}</h2></div>{b}</section>\n' for i, h, b in sec) + '''</main>
</div>
<script>
  (function(){ var mq = window.matchMedia('(min-width:900px)'), el = document.getElementById('navshell');
    var sync = function(){ el.open = mq.matches; }; sync(); mq.addEventListener('change', sync); })();
  window.NAV_BASE = '../../'; window.NAV_SECTIONS = [''' + ','.join(f"{{id:'{i}',label:'{h}'}}" for i, h, _ in sec) + '''];
</script>
<script src="../../_nav.js"></script>
</body>
</html>
''')
print(f'{len(PRIM)} raw values, {len(ROLES)} roles in two themes, {sum(len(m[0]) for m in MEAS.values())} pairs measured twice, all above their limit')
