"""Builds the colour copies of the number card (2.1), its source section (2.7), the send dialog (2.8)
and the metric registry (4.1) from the frozen wireframes. Run from the repository root: python3 design/_build.py
The copy owns the visual layer only. It adds data attributes for the theme and one element, <mark>."""
import glob, html, os, re

W, D = 'wireframes', 'design'
files = sorted(os.path.basename(f) for p in ('number-card', 'source-layer', 'send') for f in glob.glob(f'{W}/{p}*.html')) + ['metric-registry.html']
STATE = [('down', 'Source is down'), ('empty', 'The query ran and returned nothing'), ('loading', 'wf-skeleton'), ('overdue', '<b>Later than expected</b>')]
FOOT = ('<footer class="wf-footer wf-footer--minimal"><span>Plumb keeps no copy of the data. Every number is queried from its source when the card is opened.</span>'
        '<span class="wf-footer__links"><a href="product-page.html">What Plumb is</a><a href="privacy.html">Privacy</a><a href="terms.html">Terms</a></span></footer>')
APPFOOT = '<footer class="wf-footer wf-footer--app"><span>Plumb</span><span>2026</span></footer>'
HEAD = ('<header class="wf-header"><a href="metric-registry.html" class="wf-header__mark" aria-current="page">Plumb</a>'
        '<nav class="wf-header__nav"><a href="metric-registry.html" aria-current="page">Metrics</a><a href="sources.html">Sources</a></nav>'
        '<a href="metric-registry.html" class="wf-header__search-route" aria-current="page">Search</a>'
        '<details class="wf-header__account"><summary>Dana R.</summary><div class="wf-header__menu"><a href="sign-in.html">Sign out</a></div></details></header>')

def one(t, a, b):
    assert t.count(a) == 1, (a, t.count(a))
    return t.replace(a, b)

def build(name):
    src = open(f'{W}/{name}').read()
    m = re.sub(r'\n\s*<!--.*?-->', '', re.search(r'<main.*?</main>', src, re.S)[0], flags=re.S)
    m = re.sub(r'<!--.*?-->', '', m, flags=re.S)
    if name == 'metric-registry.html':
        m = one(m, '<div id="wf-header"></div>', HEAD)
        m = re.sub(r'<div id="wf-footer"[^>]*></div>', APPFOOT, m)
        def row(x):
            s = x[1]
            age = 'down' if 'down' in s else 'overdue' if 'Later' in s else 'asof'
            s = re.sub(r'(Definition changed August 3|Later than expected)', r'<mark>\1</mark>', s)
            return f'<td class="wf-list__state" data-age="{age}">{s}</td>'
        m = re.sub(r'<td class="wf-list__state">([^<]*)</td>', row, m)
        m = re.sub(r'<td class="wf-list__owner">((\w)\w* (\w)\w*)</td>', r'<td class="wf-list__owner" data-initials="\2\3">\1</td>', m)
        # a phone lays the rows out as blocks, which drops table semantics unless the roles are explicit
        for tag, role in (('table', 'table'), ('thead', 'rowgroup'), ('tbody', 'rowgroup'), ('tr', 'row'), ('th', 'columnheader'), ('td', 'cell')):
            m = re.sub(rf'<{tag}(?=[ >])', f'<{tag} role="{role}"', m)
        state = 'registry'
    else:
        m = re.sub(r'<div id="wf-footer"[^>]*></div>', FOOT, m)
        state = next((s for s, k in STATE if k in m), 'asof')
        run, now = {'asof': ('2:05', '2:25'), 'overdue': ('9:05', '2:25'), 'down': ('2:05 PM yesterday', ''), 'empty': ('', '2:25'), 'loading': ('', '')}[state]
        m = m.replace('<p class="wf-state">', f'<p class="wf-state" data-kind="time" data-run="{run}" data-now="{now}">', 1)
        m = re.sub(r'<p class="wf-state">(\s*<b>The definition changed)', r'<p class="wf-state" data-kind="changed">\1', m)
        m = re.sub(r'<p class="wf-state">(\s*<b>Later)', r'<p class="wf-state" data-kind="late">\1', m)
        m = m.replace('<p class="wf-att">Owner: Dana Reyes', '<p class="wf-att" data-initials="DR">Owner: Dana Reyes')
        if 'Definition before August 3' in m:
            m = m.replace('<p>Distinct accounts with at least one session in the last 7 days, counted on the account, not the user.</p>',
                          '<p>Distinct <mark>accounts</mark> with at least one session in the last 7 days<mark>, counted on the account, not the user</mark>.</p>', 1)
            m = one(m, '<p>Distinct users with', '<p>Distinct <mark>users</mark> with')
    def link(x):
        base = x[2].split('?')[0].split('#')[0]
        return x[0] if not base.endswith('.html') or base in files or '/' in base else f'{x[1]}="../{W}/{x[2]}"'
    m = re.sub(r'(href|action)="([^"]+)"', link, m)
    title = re.search(r'<title>.*?</title>', src)[0]
    ctx = re.search(r'<body[^>]*data-wf-ctx="(\w+)"', src)
    body = f'<body data-state="{state}"' + (f' data-wf-ctx="{ctx[1]}"' if ctx else '') + '>'
    open(f'{D}/{name}', 'w').write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{title}
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@800;900&family=Work+Sans:wght@400;500;600&display=swap">
<link rel="stylesheet" href="_theme.css">
</head>
{body}
{m}
<script src="_ctx.js"></script>
</body>
</html>
''')

def skeleton(t, strip):
    t = re.search(r'<main.*?</main>', t, re.S)[0]
    t = re.sub(r'<!--.*?-->', '', t, flags=re.S)
    t = re.sub(r'<div id="wf-(footer|header)"[^>]*></div>|<footer.*?</footer>|<header.*?</header>', '', t, flags=re.S)
    if strip: t = re.sub(r'</?mark>', '', t)
    t = re.sub(r' role="(table|rowgroup|row|columnheader|cell)"', '', t)
    t = re.sub(r' data-(kind|run|now|initials|age)="[^"]*"', '', t).replace(f'../{W}/', '')
    return re.sub(r'\s+', '', html.unescape(t))

for f in files: build(f)
bad = [f for f in files if skeleton(open(f'{W}/{f}').read(), 0) != skeleton(open(f'{D}/{f}').read(), 1)]
print(len(files), 'copies, structural differences from the wireframes:', bad or 'none')
