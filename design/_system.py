"""Builds the foundation pages of the showcase in design/kit/ from design/system/tokens.css and docs/architecture.md.
Every colour, size and contrast on a page is read or computed from the tokens. It also rewrites the measured figures in the comments
of tokens.css and stops when a pair with a limit fails. Run from the repository root: python3 design/_system.py"""
import glob, html, re
T = 'design/system/tokens.css'
src = open(T).read()
esc = lambda s: html.escape(s, quote=False)
prim_t, sem = src.split('/* ---------- SEMANTIC'); light_t, dark_t = sem.split('[data-theme="dark"]{')
PRIM = [(n, v, (c or '').strip()) for n, v, c in re.findall(r'^  --([\w-]+):([^;]+);(?:  /\* (.*?) \*/)?$', prim_t, re.M)]
P = {n: v for n, v, _ in PRIM}
# a line this script cannot read is not passed over: one declaration on a line, two spaces before its comment
written = lambda t: re.findall(r'(?:^|[;{])\s*--([\w-]+)\s*:', re.sub(r'/\*.*?\*/', '', t, flags=re.S), re.M)
lost = [n for n in written(prim_t) if n not in P]; assert not lost, f'tokens.css: not read {lost}. Write it as "  --name:value;  /* origin */", with two spaces before the comment'
DARK = dict(re.findall(r'--([\w-]+):var\(--([\w-]+)\);', dark_t))
ROLES, group = [], ''
for l in light_t.split('\n'):
    g = re.match(r'  /\* ([A-Z]{3,}.*?) \*/$', l)
    if g: group = g[1]
    m = re.match(r'  --([\w-]+):var\(--([\w-]+)\);  /\* (.*) \*/$', l)
    if m: assert m[1] in DARK, f'--{m[1]}: a role without a pair in the dark theme'; ROLES.append([m[1], m[2], DARK[m[1]], m[3], group.split('.')[0]])
LV = {r[0]: (r[1], r[2]) for r in ROLES}
assert set(LV) == set(DARK), f'a role without a pair: {set(LV) ^ set(DARK)}'
lost = [n for t, known in ((light_t, LV), (dark_t, DARK)) for n in written(t) if n not in known]; assert not lost, f'tokens.css: a role not read {lost}. Write it as "  --role:var(--colour);  /* its work */" in the light theme and "--role:var(--colour);" in the dark one'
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
for r in ROLES: assert r[0] in MEAS or r[0] == 'line-focus-gap' or not r[0].startswith(('text-', 'line-')), f'--{r[0]}: its comment has to say on which grounds it stands: "On page, surface: light 0, dark 0, limit 4.5."'
# what the browser passes over in silence: a file nobody loads, a name nobody defined, a colour past its role
CSS = {f: re.sub(r'/\*.*?\*/', '', open(f).read(), flags=re.S) for f in glob.glob('design/system/**/*.css', recursive=True)}
used = {'design/system/' + x for x in re.findall(r'url\("([^"]+)"\)', CSS['design/system/index.css'])}
assert used == set(CSS) - {'design/system/index.css'}, f'index.css and the folder differ: {used ^ (set(CSS) - {"design/system/index.css"})}'
NAMED = r'(?<![\w-])(?:aliceblue|antiquewhite|aqua|aquamarine|azure|beige|bisque|black|blanchedalmond|blue|blueviolet|brown|burlywood|cadetblue|chartreuse|chocolate|coral|cornflowerblue|cornsilk|crimson|cyan|darkblue|darkcyan|darkgoldenrod|darkgray|darkgreen|darkgrey|darkkhaki|darkmagenta|darkolivegreen|darkorange|darkorchid|darkred|darksalmon|darkseagreen|darkslateblue|darkslategray|darkslategrey|darkturquoise|darkviolet|deeppink|deepskyblue|dimgray|dimgrey|dodgerblue|firebrick|floralwhite|forestgreen|fuchsia|gainsboro|ghostwhite|gold|goldenrod|gray|green|greenyellow|grey|honeydew|hotpink|indianred|indigo|ivory|khaki|lavender|lavenderblush|lawngreen|lemonchiffon|lightblue|lightcoral|lightcyan|lightgoldenrodyellow|lightgray|lightgreen|lightgrey|lightpink|lightsalmon|lightseagreen|lightskyblue|lightslategray|lightslategrey|lightsteelblue|lightyellow|lime|limegreen|linen|magenta|maroon|mediumaquamarine|mediumblue|mediumorchid|mediumpurple|mediumseagreen|mediumslateblue|mediumspringgreen|mediumturquoise|mediumvioletred|midnightblue|mintcream|mistyrose|moccasin|navajowhite|navy|oldlace|olive|olivedrab|orange|orangered|orchid|palegoldenrod|palegreen|paleturquoise|palevioletred|papayawhip|peachpuff|peru|pink|plum|powderblue|purple|rebeccapurple|red|rosybrown|royalblue|saddlebrown|salmon|sandybrown|seagreen|seashell|sienna|silver|skyblue|slateblue|slategray|slategrey|snow|springgreen|steelblue|tan|teal|thistle|tomato|turquoise|violet|wheat|white|whitesmoke|yellow|yellowgreen)(?![\w-])'
KNOWN = {x for t in CSS.values() for x in re.findall(r'--([\w-]+)\s*:', t)}
PAST = {'hero.css': {'--color-string', '--color-soft'}, 'dialog.css': {'--color-veil'}}   # the primitives that stand in one place on purpose
for f, t in CSS.items():
    lost = set(re.findall(r'var\(--([\w-]+)', t)) - KNOWN; assert not lost, f'{f}: no such token {lost}'
    if '/components/' in f or '/patterns/' in f:
        raw = (set(re.findall(r'--color-[\w-]+|#[0-9a-fA-F]{3,8}\b|\b(?:rgb|hsl|hwb|lab|lch|oklab|oklch|color)a?\([^)]*\)', t)) | {x for v in re.findall(r':([^:;{}]+)(?=[;}])', t) for x in re.findall(NAMED, v, re.I)}) - PAST.get(f.split('/')[-1], set()); assert not raw, f'{f}: a colour past its role {raw}'
# movement: a component reads its numbers from tokens.css and names what it changes; only the product page has the show
CHEAP = {'transform', 'opacity', 'background-color', 'color'}   # motion.md, "Price of a frame"
low = lambda t: re.sub(r'\s*([:;{},])\s*', r'\1', re.sub(r'\s+', ' ', re.sub(r'/\*.*?\*/', '', t, flags=re.S).lower()))   # one way of writing, whatever the hand did
TIME = r'(?<![\w.#-])(?:\d+\.?\d*|\.\d+)m?s\b'
MOVES = [x for x in P if x.startswith(('dur-', 'ease-', 'move-'))]
less = re.findall(r'@media ?\(prefers-reduced-motion:reduce\)\{:root\{([^}]*)\}\}', low(open(T).read()))
assert len(less) == 1, 'tokens.css: the block for less motion is gone. Without it nothing obeys, motion.md'
_t = low(open(T).read()); _at = re.search(r'@media ?\(prefers-reduced-motion:reduce\)', _t).start(); assert not re.search(r'--(?:dur|move)-[\w-]+:', re.sub(r'^@media ?\(prefers-reduced-motion:reduce\)\{:root\{[^}]*\}\}', '', _t[_at:])), 'tokens.css: the block for less motion stands before the ordinary values, so they win over it. It stands after them'
less = dict(x.split(':') for x in less[0].strip(';').split(';'))
want = {f'--{n}': '0s' if n == 'dur-wait' else '1ms' if n.startswith('dur-') else '0px' for n in MOVES if not n.startswith('ease-')}
assert less == want, f'tokens.css, less motion: {set(want.items()) ^ set(less.items())}. Every duration and distance has its value there: 1ms, a repeat 0s, a distance 0px'
for f, raw in CSS.items():
    t = low(raw); own = f.endswith('/tokens.css')
    assert own or not re.search(r'(?<![\w-])--(?:dur|ease|move)-[\w-]+:', t), f'{f}: gives a token of movement another value. Only tokens.css does'
    assert own or 'prefers-reduced-motion' not in t, f'{f}: asks about less motion itself. The tokens answer it for everybody, motion.md'
    if not own:
        odd = [x for x in re.findall(TIME, re.sub(r'url\([^)]*\)|"[^"]*"|\'[^\']*\'', '', t)) if float(x.rstrip('ms'))] + re.findall(r'cubic-bezier|steps\(|calc\([^;}]*--dur-', t) + [x for x in re.findall(r'(?:transition|animation)[\w-]*:([^;}]+)', t) if re.search(r'(?<![\w-])(?:ease|ease-in|ease-out|ease-in-out|linear|all)(?![\w-])', x)]
        assert not odd, f'{f}: a movement past the tokens {odd}. Durations and curves come from tokens.css, properties are named one by one'
        far = [x for x in re.findall(r'--from:([^;}]+)', t) if x not in ('0', '0px') and not re.fullmatch(r'var\(--move-\w+\)|calc\(-1 ?\* ?var\(--move-\w+\)\)', x.strip())]; assert not far, f'{f}: --from {far}. A distance is --move-sm or --move-md'
    ends = [x for v in re.findall(r'(?<![\w-])animation:([^;}]+)', t) for x in re.split(r',(?![^(]*\))', v) if 'infinite' in x and 'var(--dur-wait)' not in x] + re.findall(r'animation-iteration-count:[^;}]*infinite', t); assert not ends, f'{f}: a repeat without an end {ends}. It takes --dur-wait, written in the same animation, because only that one is 0s for less motion'
    odd = re.findall(r'will-change|scroll-behavior|@view-transition|view-transition-name', t); assert not odd, f'{f}: {odd}. motion.md says why it is not used'
    assert f.endswith('/index.css') or '@import' not in t, f'{f}: an @import. Only index.css has them'
    dear = {x.strip().split()[0] for d in re.findall(r'(?<![\w-])transition(?:-property)?:([^;}]+)', t) for x in re.sub(r'\([^)]*\)', '', d).split(',')} | {x for k in re.findall(r'@keyframes (?:"[^"]*"|[\w-]+) ?\{((?:[^{}]*\{[^{}]*\})*)\}', t) for x in re.findall(r'(?:^|[{;])([\w-]+):', re.sub(r'[^{}]*\{', '{', k))}
    assert dear <= CHEAP | {'none'}, f'{f}: moves {dear - CHEAP}. Only transform, opacity and the colours of a control move, motion.md'
    assert len(re.findall(r'@keyframes', t)) == len(re.findall(r'@keyframes (?:"[^"]*"|[\w-]+) ?\{(?:[^{}]*\{[^{}]*\})*\}', t)), f'{f}: @keyframes this script cannot read'
LOADS = {'_panel.js', '_nav.js', '_ctx.js'}; SHOWS = {'system/scripts/public-motion-first.js', 'system/scripts/public-motion.js', *('system/vendor/gsap/' + x for x in ('gsap.min.js', 'ScrollTrigger.min.js', 'SplitText.min.js'))}
for f in glob.glob('design/*.html'):
    t = open(f).read(); assert not re.search(r'@keyframes|\b(?:transition|animation)(?:-\w+)*\s*:', t, re.I), f'{f}: movement in the file of a screen. It lives in the component, architecture.md'
    if f in ('design/overview.html', 'design/index.html'): continue   # the hub and its redirect
    got = set(re.findall(r'<script[^>]*\bsrc="([^"]+)"', t)); may = LOADS | ({'system/scripts/value-length.js'} if re.match('design/(number-card|source-layer|send|define-metric|product-page|cookie-notice)', f) else set()) | ({'_people.js'} if re.match('design/(workspace|sign-in|plan-and-seats)', f) else set()) | ({'_metrics.js'} if re.match('design/(number-card|source-layer|send|define-metric|metric-registry)', f) else set()) | (SHOWS if f.startswith(('design/product-page', 'design/cookie-notice')) else set()); assert got == may, f'{f}: {got ^ may}. The show belongs to the product page only, motion.md'
for f in ('design/_ctx.js', 'design/_people.js', 'design/_metrics.js'): assert not re.search(r'\bgsap\b|\.animate\(|\.style\.(?:transition|animation)|behavior:\s*.smooth', open(f).read(), re.I), f'{f}: moves something. A movement lives in the component, motion.md'
for f, x in (('public-motion.js', "matchMedia().add('(prefers-reduced-motion: no-preference)'"), ('public-motion-first.js', "matchMedia('(prefers-reduced-motion: reduce)').matches) return")): assert x in open('design/system/scripts/' + f).read(), f'{f}: does not ask about less motion any more'
for n in MOVES: assert any(f'var(--{n})' in t for t in CSS.values()), f'--{n}: no component reads it'
# a look belongs to the file of its component: another file may place it and nothing more, architecture.md, "What a component reads"
def flat(t):   # the rules of a file one by one, the ones inside @media and @container too, without the steps of a movement
    out, st, buf = [], [], ''
    for c in t:
        if c == '{': st.append(buf.strip()); buf = ''
        elif c == '}':
            s = st.pop()
            if not s.startswith('@') and not any(x.startswith('@keyframes') for x in st): out.append((s, buf.strip()))
            buf = ''
        elif c == ';' and not st: buf = ''
        else: buf += c
    return out
commas = lambda s: [x.strip() for x in re.split(r',(?![^()]*\))', s)]
steps = lambda s: re.split(r'[\s>+~]+(?![^()]*\))', re.sub(r':(?:not|has)\((?:[^()]|\([^()]*\))*\)', '', s).strip())   # .a>.b:not(.c) is .a and .b
base = lambda c: re.split('__|--', c)[0]
OWN = {}
for f, t in CSS.items():
    if '/components/' in f:
        for s, _ in flat(t):
            for x in commas(s):
                if len(steps(x)) == 1:
                    for c in re.findall(r'\.([a-z][\w-]*)', steps(x)[0]): OWN.setdefault(base(c), set()).add(f)
PLACES = r'margin(?:-\w+)*|padding(?:-\w+)*|(?:max-|min-)?width|grid(?:-\w+)*|flex|align-self|justify-self|order|position|clip-path|display|--sheet'
TAGS = {('header.css', '.header a'): 'the wordmark and the way to the search', ('header.css', '.header__nav a'): 'the two items of the menu', ('header.css', '.header__menu a'): 'the account corner',
    ('side-list.css', '.side-list a'): 'the items of the list', ('side-list.css', '.side-list--line a'): 'the same, in a line', ('list-row.css', '.list__name a'): 'the name of a metric opens its card', ('list-row.css', '.list-row .list__name a'): 'the same, when the row is pointed at',
    ('section.css', '.band--ink p a'): 'a link in the text on black', ('section.css', '.band__links a'): 'a row of links', ('footer.css', '.footer__columns a'): 'the links of a column', ('state.css', '.state a'): 'the step beside a state', ('breadcrumb.css', '.crumb a'): 'its ring stands over the neighbour',
    ('link.css', 'a'): 'the file of the link itself', ('radio.css', '.radio input'): 'the circle is drawn here', ('attribution.css', '.attribution :last-child'): 'the contact, so a long address breaks', ('banner.css', '.steps []'): 'the step that runs now'}   # the living rules that dress a tag without a class: file and selector without its states, and what the tag is. None of them reaches a .btn, a .field or a .select
def bare(x):   # the part a selector ends with has no class: does it reach a control that has a file of its own?
    last = re.sub(r'\[[^\]]*\]', '[]', re.sub(r':(?:not|has)\((?:[^()]|\([^()]*\))*\)', '', x)); last = re.split(r'[\s>+~]+(?![^()]*\))', last.strip())[-1]
    return not re.search(r'\.[a-z]', last) and bool(re.search(r'(?<![\w:-])(?:a|button|input|select|textarea)(?![\w-])|^(?:\*|\[|:(?!:|is\(|where\())', last))
def plain(x): return ' '.join(re.sub(r'\[[^\]]*\]|::?[\w-]+(?:\([^()]*\))?', '', p) or p for p in re.split(r'[\s>+~]+(?![^()]*\))', re.sub(r'\[[^\]]*\]', '[]', re.sub(r':(?:not|has)\((?:[^()]|\([^()]*\))*\)', '', x)).strip()))
MAY = {('connection.css', 'animation'), ('hero.css', 'opacity')}; met = set(); dressed = set()   # the bars stand still in a drawing that waits for nothing; the show hides what it brings in
for f, t in CSS.items():
    if '/components/' not in f and '/patterns/' not in f: continue
    for s, d in flat(t):
        assert ';' not in s and '&' not in s, f'{f}: a rule inside a rule, "{s[-60:]}". The checks below cannot read it: write the whole selector'
        for x in commas(s):
            if bare(x):
                odd = {p.split(':')[0].strip() for p in d.split(';') if p.strip() and not re.fullmatch(PLACES, p.split(':')[0].strip())}; k = (f.split('/')[-1], plain(x)); dressed |= {k} & set(TAGS) if odd else set()
                assert not odd or k in TAGS, f'{f}: "{x}" gives a tag its look: {sorted(odd)}. The tag may be a button, a field or a link with a file of its own. A variant is a named modifier in that file, and a living exception goes into TAGS with its reason'
            if len(steps(x)) < 2 or not [c for c in re.findall(r'\.([a-z][\w-]*)', steps(x)[-1]) if f not in OWN.get(base(c), {f})]: continue
            odd = {p.split(':')[0].strip() for p in d.split(';') if p.strip() and not re.fullmatch(PLACES, p.split(':')[0].strip())}
            met |= {(f.split('/')[-1], p) for p in odd} & MAY; odd -= {p for g, p in MAY if g == f.split('/')[-1]}
            assert not odd, f'{f}: "{x}" gives another component its look: {sorted(odd)}. A variant is a named modifier in the file of that component'
assert met == MAY and dressed == set(TAGS), f'an exception that nothing needs any more: {(MAY - met) | (set(TAGS) - dressed)}'
# a size of text, a space, a corner: a name from tokens.css, not a number
SIZED = r'(?:^|[;{\s])(font|font-size|(?:margin|padding)(?:-\w+)*|(?:row-|column-)?gap|border-radius):([^;}]+)'
NUMBERS = {'attribution.css': {'-10px', '10px'}, 'breadcrumb.css': {'-.375rem', '.5rem', '.875rem'}, 'document.css': {'48px', '80px'}, 'form.css': {'2rem', '4.5rem'}, 'hero.css': {'56px', '140px'}, 'connection.css': {'-56px'}}   # optical corrections and three fluid gaps that were here before the check, 2026-12-29
for f, t in CSS.items():
    if '/components/' not in f and '/patterns/' not in f: continue
    got = {n for _, v in re.findall(SIZED, t) for n in re.findall(r'(?<![\w.-])-?(?:\d+\.?\d*|\.\d+)(?:px|rem|pt)\b', v) if float(re.sub('[a-z]+', '', n))}; may = NUMBERS.get(f.split('/')[-1], set())
    assert got == may, f'{f}: a size past tokens.css {sorted(got - may)}' if got - may else f'{f}: an exception in NUMBERS that nothing needs any more {sorted(may - got)}'
# red deletes and does nothing else
for f, t in CSS.items(): assert f.endswith(('/tokens.css', '/button.css')) or not re.search(r'--(?:bg|text|line)-delete\b|--color-(?:danger|rose)\b', t), f'{f}: red. It deletes and does nothing else, CLAUDE.md'
for s, d in flat(CSS['design/system/components/button.css']): assert '-delete' not in d or all('.btn--danger' in x for x in commas(s)), f'button.css: "{s}" is red. Only a button that deletes is'
# orange says that a definition changed and does nothing else
ORANGE = {'mark.css', 'state.css', 'tape.css', 'slips.css', 'hero.css'}; met = {f.split('/')[-1] for f, t in CSS.items() if re.search(r'--(?:[a-z]+-)*changed\b|--color-string\b', t) and not f.endswith('/tokens.css')}
assert met == ORANGE, f'orange in {sorted(met - ORANGE)}: it marks a changed definition only, CLAUDE.md' if met - ORANGE else f'ORANGE names a file that has none: {sorted(ORANGE - met)}'
for f in glob.glob('design/*.html') + glob.glob('design/kit/src/*.html') + glob.glob('design/kit/docs/*.md') + glob.glob('ia/**/*.md', recursive=True) + ['README.md', 'CLAUDE.md', 'DESIGN.md']: assert '\u2014' not in open(f).read(), f'{f}: a long dash. A comma, a full stop or a short dash with spaces'
# nothing here is for a search engine: these are drawings of the product
for f in glob.glob('design/*.html') + glob.glob('design/kit/*.html') + glob.glob('research/interview/*.html'): assert '<meta name="robots" content="noindex">' in open(f).read(), f'{f}: lost its noindex'
# width: two points, named in tokens.css; thresholds of containers, listed in responsive.md; nothing in the file of a screen
RESP = open('design/kit/docs/responsive.md').read(); resp = dict(re.findall(r'^## (.+?)\n(.*?)(?=^## |\Z)', RESP, re.M | re.S))
BP = {v for n, v in P.items() if n.startswith('bp-')}; assert len(BP) <= 2, 'a third point is a decision of the owner'
asked = lambda kind, t: {x for q in re.findall(rf'@{kind}([^{{]*)\{{', t) if 'reduced-motion' not in q for x in re.findall(r'[\d.]+(?:rem|px|em)|var\([^)]*\)', q)}
MEDIA = r'\((?:min-width:|max-width:|width[<>]=?)[\d.]+rem\)|\([\d.]+rem<=?width<=?[\d.]+rem\)|\(prefers-reduced-motion:reduce\)|\(forced-colors:active\)|print'   # the only questions to the window
for f, t in CSS.items():
    odd = [q for q in re.findall(r'@media([^{]*)\{', t) if not re.fullmatch(MEDIA, re.sub(r'\s', '', q))]; assert not odd, f'{f}: @media asks {odd}. Only the two points, less motion, high contrast and print'
for f, t in CSS.items(): odd = asked('media', t) - BP; assert not odd, f'{f}: @media with {odd}. Only the points of tokens.css, written out'
assert set().union(*(asked('media', t) for t in CSS.values())) == BP, 'a point in tokens.css that no @media uses'
js = re.sub(r'/\*.*?\*/', '', open('design/_ctx.js').read(), flags=re.S)
odd = [x for x in re.findall(r'matchMedia\(([^;]*?)\)[.;,]', js) if not any(x == f"'(min-width:{b})'" for b in BP)] + re.findall(r'innerWidth|outerWidth|screen\.width|orientation', js); assert not odd, f'design/_ctx.js asks about the width with {odd}. Only matchMedia(\'(min-width:...)\') with a point'
TH = set(re.findall(r'^\| ([\d.]+rem) \|', resp['Container thresholds'], re.M)); have = set().union(*(asked('container', t) for t in CSS.values()))
assert TH == have, f'thresholds of containers: the code and responsive.md differ in {TH ^ have}'
for f in glob.glob('design/*.html'):
    if f in ('design/index.html', 'design/overview.html'): continue
    t = re.search(r'<!doctype.*', open(f).read(), re.S)[0]; assert not re.search(r'@media|@container|@import|<style|<[^>]*\sstyle\s*=', t, re.I), f'{f}: a screen has no styles of its own'
    links = re.findall(r'<link\b[^>]*>', t, re.I); assert links == ['<link rel="stylesheet" href="system/index.css">', '<link rel="stylesheet" href="_nav.css">'], f'{f}: a stylesheet past the system {links}'
for n in P:
    if n.startswith(('container', 'grid')): assert any(f'var(--{n})' in t for t in CSS.values()), f'--{n}: nobody reads it'
for n in re.findall(r'`(--[\w-]+)` \| ([\d.]+(?:rem|ch))', RESP): assert P[n[0][2:]] == n[1], f'responsive.md says {n}, tokens.css {P[n[0][2:]]}'
D = open('DESIGN.md').read()   # the measured pairs, kept in DESIGN.md between two marks
dm = '| Role | On | Light | Dark | Limit |\n| --- | --- | --- | --- | --- |\n' + ''.join(f'| `--{n}` | {g.replace("bg-", "")} | {a:.1f} | {b:.1f} | {lim:g} |\n' for n, (rows, lim) in MEAS.items() if lim for g, a, b in rows)
D = re.sub(r'(<!-- contrast -->\n).*?(<!-- /contrast -->)', lambda x: x[1] + dm + x[2], D, flags=re.S); open('DESIGN.md', 'w').write(D)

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
        if l.startswith('### '): out.append(f'<h3>{md1(l[4:])}</h3>')
        elif l.strip(): out.append(f'<p>{md1(l)}</p>')
        i += 1
    return ''.join(out)
def page(f, title, lead, secs, head=''):
    b = ''.join(f'<section class="kit-sheet" id="{i}"><h2>{h}</h2>{t}</section>\n' for i, h, t in secs)
    b = b.replace('<pre class="kit-pre">', '<pre class="kit-pre" tabindex="0">')   # a long line is scrolled from the keyboard too
    nav = ','.join(f'["{i}","{h}"]' for i, h, _ in secs)
    open(f'design/kit/{f}.html', 'w').write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} - Plumb system</title>
<meta name="robots" content="noindex">
<link rel="stylesheet" href="../system/index.css">
<link rel="stylesheet" href="_page.css">
{head}<script src="_theme.js"></script>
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
def frame(f, cap, dark=False, h=0, to=''): return f'<figure><figcaption>{cap}</figcaption><iframe src="../{f}.html" title="{cap}, {f}" loading="lazy"' + (' data-dark' if dark else '') + (f' data-to="{to}"' if to else '') + (f' style="height:{h}px"' if h else '') + '></iframe></figure>'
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
    elif n.startswith('lift-'): inner, g = f'<i style="background:var(--bg-surface);box-shadow:var(--{n})"></i>', 'bg-page'
    else: inner = f'<i style="background:var(--{n})"></i>'
    ink = '--text-on-inverse' if n == 'bg-inverse' else '--text-disabled' if n == 'bg-disabled' else '--text-primary'
    return f'<span class="kit-role" data-theme="{k}" style="background:var(--{g});color:var({ink})">{inner}</span>'
rows, last = '', ''
for r in ROLES:
    if r[4] != last: last = r[4]; rows += f'<tr class="kit-group-row"><td colspan="6">{last.capitalize()}</td></tr>'
    ms, lim = MEAS.get(r[0], ([], 0))
    rows += f'<tr><td><code>--{r[0]}</code><br><small>{esc(r[3])}</small></td><td>{sample(r, "light")}<small>{r[1][6:]}</small></td><td>{sample(r, "dark")}<small>{r[2][6:]}</small></td><td>' + ('<br>'.join('on ' + x[0].replace('bg-', '') for x in ms) or ('not colour' if r[0].startswith('lift-') else 'by the text on it')) + '</td><td class="kit-num">' + ('<br>'.join(f'{x[1]:.1f} / {x[2]:.1f}' for x in ms) or '') + '</td><td>' + (f'{lim:g}, passes' if lim else 'none' if ms else '') + '</td></tr>'
SCREENS = [('number-card', 'Number card'), ('number-card-definition-changed', 'Definition changed'), ('metric-registry', 'Registry'), ('define-metric-delete', 'Deleting a metric'), ('product-page', 'Product page')]
sw = lambda ns: '<div class="kit-sw">' + ''.join(f'<div><i style="background:var(--{n})"></i><b>{n[6:]}</b><code>{v}</code><small>{esc(c)}</small></div>' for n, v, c in ns) + '</div>'
cols = [x for x in PRIM if x[0].startswith('color-')]; i = next(k for k, x in enumerate(cols) if x[0] == 'color-night')
page('color', 'Colour', f'{len(cols)} colours, {len(ROLES)} roles. A colour is a paint, a role is a job. The dark theme changes the roles and leaves the colours alone.', [
 ('dark', 'Both themes', '<p>Real screens, light and dark. The dark theme was accepted by the owner on 2026-12-24. The product does not have it in the MVP, decided by the owner on 2026-12-25: here a script turns it on.</p><p>The ground under a number becomes a dark yellow. The tape stays bright. The main button turns white. Orange still means only a changed definition.</p>' + ''.join(f'<h3>{n}</h3>' + pair(frame(f, 'Light'), frame(f, 'Dark', True)) for f, n in SCREENS)),
 ('roles', 'Roles', '<p>The sample stands on the ground it is measured on. Contrast is written light / dark.</p><div class="kit-scroll" tabindex="0"><table class="kit-roles"><thead><tr><th scope="col">Role</th><th scope="col">Light</th><th scope="col">Dark</th><th scope="col">Measured</th><th scope="col">Contrast</th><th scope="col">Limit</th></tr></thead><tbody>' + rows + '</tbody></table></div>'),
 ('palette', 'Colours', '<h3>In the product since stage 06 and 07</h3>' + sw(cols[:i]) + '<h3>New, for the dark theme only</h3>' + sw(cols[i:]))])

# typography
TXT = {'value': '18,432', 'figure': '18,432', 'figure-card': '18,432', 'head': 'Metrics 12', 'absent': 'No value can be shown', 'title': 'Where this number came from', 'def': 'Distinct accounts with at least one session in the last 7 days, counted on the account, not the user.', 'name': 'Weekly active accounts', 'lede': 'Weekly active accounts', 'body': 'Owner: Dana Reyes, Analytics. Defined on August 3.', 'small': 'Expected hourly. Queried at 2:25 PM',
 'initials-large': 'DR', 'tile': 'Distinct accounts', 'wordmark': 'Plumb', 'tape': '2:25', 'initials': 'DR', 'state': 'Data as of 2:05 PM, 20 minutes ago', 'strong': 'Is this a BI tool?', 'initials-small': 'DR'}
W = dict(value=(900, .86), figure=(900, .9), head=(900, .9), absent=(900, .95), title=(900, 1), name=(800, 1.05), tile=(800, 1.2), wordmark=(900, 1), tape=(800, 1), initials=(800, 1)); W['initials-large'] = W['initials-small'] = (800, 1); W['def'] = (500, 1.32); W['lede'] = W['state'] = W['strong'] = (600, 1.3)
def px(v, w):
    """The size at a window of w pixels. A fluid one is clamp(least, a part of the text + a part of the width, most): without the first part it would not grow with the text of the browser."""
    if not v.startswith('clamp'): return round(float(v[:-3]) * 16, 1)
    m = re.fullmatch(r'clamp\(([\d.]+)rem,([\d.]+)rem \+ ([\d.]+)(?:vw|cqi),([\d.]+)rem\)', v); assert m, f'a fluid size has to be clamp(0rem,0rem + 0vw,0rem): {v}'
    lo, a, b, hi = map(float, m.groups()); return round(min(max(lo * 16, a * 16 + b * w / 100), hi * 16), 1)
sizes = sorted(((n[5:], v, c) for n, v, c in PRIM if n.startswith('size-')), key=lambda x: (-px(x[1], 360), -px(x[1], 1280)))
def ty(n, v, c):
    w, lh = W.get(n, (400, 1.5)); disp = w >= 800; p, d = px(v, 360), px(v, 1280)
    drop = ';padding-bottom:.14em' if n in ('value', 'figure', 'figure-card') else ''  # the comma hangs below the line
    return f'<div class="kit-type"><span style="font:{w} var(--size-{n})/{lh} var(--font-{"display" if disp else "text"}){drop}">{TXT.get(n, 'Weekly active accounts')}</span><small><b>--size-{n}</b> &middot; {p:g}px' + (f' on a phone, {d:g}px at 1280' if p != d else '') + f' &middot; {w} &middot; line {lh:g}' + (f' &middot; {esc(c)}' if c else '') + '</small></div>'
page('typography', 'Typography', f'Two fonts, both served from the project. Big Shoulders Display carries numbers and headings, Work Sans everything that is read.', [
 ('scale', 'The scale', '<p>From the largest to the smallest, in words from the product.</p>' + ''.join(ty(*x) for x in sizes)),
 ('weights', 'Fonts and weights', table(['Font', 'Weight', 'Work'], [('Big Shoulders Display', '900', 'Value, headings, wordmark'), ('Big Shoulders Display', '800', 'Name in a row, time on the tape, initials'), ('Work Sans', '600', 'Buttons, labels, main line of a state'), ('Work Sans', '500', 'The definition, sentence of a tile'), ('Work Sans', '400', 'Everything else'), ('The system monospace', '400', 'Only the query and an address that is copied')])),
 ('measure', 'Lines', table(['What', 'Value', 'Where'], [('Line height, display', '.86 to 1.05', 'Value, headings, names'), ('Line height, reading', '1.3 to 1.5', 'Definition 1.32, text 1.5'), ('Length of a line', 'up to 75 letters, <code>--container-text</code>', 'Text of a section, a hint, a banner'), ('Length of a line', '<code>--container-lede</code>', 'Sentence under a heading')]) + '<p style="max-width:var(--container-text)">The person presenting a number usually did not compute it and often cannot see how it was built. When somebody asks about it in the meeting, they have no way to check.</p><p><small>The paragraph above is as wide as a line may be.</small></p>'),
 ('lists', 'A list inside a text', '<p>Class <code>bullets</code>. The page has the text, so a list needs nothing but its marks and a step between lines.</p><div class="kit-stage kit-stage--plain"><ul class="bullets"><li>Unlimited metrics</li><li>Unlimited readers</li><li>SSO over OIDC and SAML</li><li>One workspace</li></ul></div>')])

# geometry
sp = [int(n[6:]) for n in P if re.fullmatch(r'space-\d+', n)]; assert all(P[f'space-{x}'] == f'{x / 16:g}rem'.replace('0.', '.') for x in sp), 'the name of a space is its size in pixels at ordinary text'
step = lambda x: f'<div class="kit-step"><b>{x}</b><span><i style="width:{x * 2}px"></i></span></div>'
val = lambda n: f'<code>--{n}</code><small>{P[n]}</small>'
page('geometry', 'Geometry', 'Spaces, controls, corners and the frame of a page. A theme changes none of them.', [
 ('spaces', 'Spaces', '<p>' + str(len(sp)) + ' steps, folded from 22 on 2026-12-24. The name is the size in pixels at ordinary text: <code>--space-16</code>. The value is in <code>rem</code>, so a space grows with the text of the browser. The rulers of the tape keep their own numbers.</p><div class="kit-steps">' + ''.join(step(x) for x in sp) + '</div><p><small>Bars are drawn at double size.</small></p>'),
 ('fluid', 'Spaces that follow the width', table(['Name', 'Value', 'Work'], [(f'<code>--{n}</code>', f'<code>{v}</code>', esc(c)) for n, v, c in PRIM if n.startswith('space-') and not n[6:].isdigit()])),
 ('controls', 'Controls', '<div class="kit-boxes">' + ''.join(f'<div><i style="height:{P[n]};border-radius:var(--radius-card)">{P[n]}</i>{val(n)}<small>{esc(c)}</small></div>' for n, v, c in PRIM if n.startswith('control')) + '</div>'),
 ('corners', 'Corners, borders, shadows', '<div class="kit-boxes">' + ''.join(f'<div><i style="border-radius:var(--{n})' + (';width:84px' if n == 'radius-round' else '') + f'"></i>{val(n)}</div>' for n in P if n.startswith('radius')) + '</div><div class="kit-boxes">' + ''.join(f'<div><i style="border:0;border-bottom:var(--{n}) solid var(--line-strong)"></i>{val(n)}</div>' for n in P if n.startswith('border')) + '</div><div class="kit-pair">' + ''.join(f'<div data-theme="light" style="padding:32px 32px 72px;background:var(--{g});color:var(--text-primary)"><div style="padding:24px;border-radius:var(--radius-card);background:var(--bg-surface);box-shadow:var(--{n})"><code>--{n}</code></div></div>' for n, g in (('shadow-card', 'bg-page-value'), ('shadow-plain', 'bg-page'))) + '</div>'),
 ('frame', 'The frame of a page', table(['Name', 'Value', 'Work'], [(f'<code>--{n}</code>', f'<code>{v}</code>', esc(c)) for n, v, c in PRIM if n.startswith(('container', 'grid'))]) + '<p>When they are used and what changes at which width: <a href="responsive.html">Responsive</a>.</p>'),
 ('motion', 'Movement', '<p>Durations, curves, distances and every moment that moves: <a href="motion.html">Motion</a>.</p>')])

# drawn signs
sg = lambda cls, n, t, inner='', st='': f'<div><span class="sign {cls}"' + (f' style="{st}"' if st else '') + f'>{inner}</span><b>{n}</b><small>{t}</small></div>'
page('signs', 'Drawn signs', 'Plumb has no icons. Its signs are drawn by the stylesheet, and each one always stands beside words that say the same.', [
 ('tape', 'The tape', '<div class="kit-signs">' + sg('tape" data-run="2:05" data-now="2:25', 'Data as of', 'The black part is the age') + sg('tape tape--small', 'In a row', '16px high, black at the end') + '</div><p>All its states: <a href="tape.html">Tape</a>.</p>'),
 ('line', 'The line of a connection', '<div class="kit-signs">' + sg('sign-line is-none', 'Not tested', 'Dashes. While testing they move') + sg('sign-line', 'Connected', 'Solid') + sg('sign-line is-off', 'Broken', 'The test failed, the source is down or the link is lost') + '</div>'),
 ('signs', 'Signs of controls', '<div class="kit-signs">' + sg('sign-plus', 'Opens', 'A question, 18px') + sg('sign-minus', 'Closes', 'The same question, open') + sg('sign-arrow', 'Choice from a list', 'Select, 16px') + sg('owner-mark', 'Owner', 'Initials, one look for every person', 'DR') + '</div>')])

# components: design/kit/src/<name>.html holds the words, everything countable is read from the code
STATES = {':hover': 'hover', ':active': 'active', ':focus-visible': 'focus'}
def apart(sel):
    """A list of selectors, cut at the commas that stand outside brackets."""
    out, deep = [''], 0
    for c in sel:
        deep += (c == '(') - (c == ')')
        if c == ',' and not deep: out.append('')
        else: out[-1] += c
    assert not deep, f'a bracket is not closed: {sel}'; return out
def drawn(css):
    """The rules of the states with [data-show] in place of the pseudo-class, so a sample can hold a state. Never written by hand."""
    out = []
    for sel, d in re.findall(r'([^{}]+)\{([^{}]*)\}', re.sub(r'/\*.*?\*/', '', css, flags=re.S)):
        parts = [x.strip() for x in apart(sel) if any(s in x for s in STATES)]
        for a, b in STATES.items(): parts = [x.replace(a, f'[data-show~={b}]') for x in parts]
        if parts: out.append(','.join(parts) + '{' + d + '}')
    return '\n'.join(out)
BASE = open('design/system/base.css').read()
def tech(name, css, cls):
    used = [n for n in dict.fromkeys(re.findall(r'var\(--([\w-]+)\)', css))]
    roles = [(f'<code>--{n}</code>', LV[n][0][6:], LV[n][1][6:]) for n in used if n in LV]
    raw = ', '.join(f'<code>--{n}</code>' for n in used if n not in LV)
    pat = cls if re.search(r'[<="]|data-', cls) else rf'class="(?:[^"]* )?{cls}(?: [^"]*)?"'
    where = [f for f in sorted(glob.glob('design/*.html')) if f not in ('design/index.html', 'design/overview.html') and re.search(pat, open(f).read())]
    assert where or name in NOT_YET, f'{name}: its class is found on no coloured page: add the class to CLS, or the component to NOT_YET when no page has it'
    assert not (where and name in NOT_YET), f'{name}: stands on {len(where)} coloured pages now: take it out of NOT_YET'
    li = ''.join(f'<li><a href="../{f[7:]}">{f[7:-5]}</a></li>' for f in where)
    return f'<h3>File</h3><p><code>design/system/components/{name}.css</code></p><h3>Roles it reads</h3>' + (table(['Role', 'Light', 'Dark'], roles) if roles else '<p>None. It takes the colour of the text around it.</p>') + (f'<p><small>Read directly: {raw}.</small></p>' if raw else '') + f'<h3>Where it stands</h3><details class="kit-where"><summary>{len(where)} coloured pages</summary><ul>{li}</ul></details>'
def button_states():
    rows = [('Outlined', '', 'Run again'), ('Main', 'btn--main', 'Copy link'), ('On black', 'btn--inverse', 'Close'), ('Opens a deletion', 'btn--danger', 'Delete metric'), ('Confirms it', 'btn--danger-main', 'Delete metric')]
    b = lambda c, l, s='': f'<button type="button" class="{("btn " + c).strip()}"' + (f' data-show="{s}" tabindex="-1"' if s else '') + f'>{l}</button>'
    def box(k, h):
        r = ''.join(f'<tr{" class=is-ink" if c == "btn--inverse" else ""}><td>{n}</td><td>{b(c, l)}</td><td>{b(c, l, "hover")}</td><td>{b(c, l, "active")}</td><td>{b(c, l, "focus")}</td></tr>' for n, c, l in rows)
        return f'<div class="kit-theme-box" data-theme="{k}"><h3>{h}</h3><div class="kit-scroll" tabindex="0"><table><thead><tr>' + ''.join(f'<th scope="col">{x}</th>' for x in ('', 'Live', 'Pointed at', 'Pressed', 'Keyboard focus')) + f'</tr></thead><tbody>{r}<tr><td>Disabled, one look for all</td><td><button type="button" class="btn" disabled>Running</button></td><td colspan="3"><small>Does not react. The label says what is going on.</small></td></tr></tbody></table></div></div>'
    return box('light', 'Light') + box('dark', 'Dark') + table(['State', 'Reads', 'Where it differs'], [
        ('Pointed at', '<code>--bg-hover</code>, <code>--text-on-hover</code>', 'Main and on black: <code>--bg-action-hover</code>. Delete: the two looks trade places'),
        ('Pressed', '<code>--shadow-press</code>', 'The ground of "pointed at" and a ring of 3px inside the edge. Nothing moves'),
        ('Keyboard focus', '<code>--line-focus</code>, <code>--line-focus-gap</code>', 'On black: <code>--line-focus-on-inverse</code>. A mouse click shows no ring'),
        ('Disabled', '<code>--bg-disabled</code>, <code>--text-disabled</code>, <code>--line-disabled</code>', 'Dashed edge, words still readable. No transparency')])
def boxes(rows, cols, cls=''):
    """One table a theme. rows: name, ground, cells."""
    return ''.join(f'<div class="kit-theme-box{cls}" data-theme="{k}"><h3>{h}</h3><div class="kit-scroll" tabindex="0"><table><thead><tr>' + ''.join(f'<th scope="col">{x}</th>' for x in cols) + '</tr></thead><tbody>' + ''.join(f'<tr{f" class=is-{g}" if g else ""}><td>{n}</td>' + ''.join(f'<td>{x.replace("#k", k)}</td>' for x in cells) + '</tr>' for n, g, cells in rows) + '</tbody></table></div></div>' for k, h in (('light', 'Light'), ('dark', 'Dark')))
def lines(block): return [[y.strip() for y in x.split('|', 2)] for x in block.strip().split('\n')]
SHOW = lambda s: f' data-show="{s}" tabindex="-1"'
def live(m): return boxes([(n, g, [x.replace('{s}', '')] + [x.replace('{s}', SHOW(s)) for s in ('hover', 'focus')]) for n, g, x in lines(m[1])], ('', 'Live', 'Pointed at', 'Keyboard focus'))
def looks(m): return boxes([(n, g, [x]) for n, g, x in lines(m[1])], ('', 'Look'), ' kit-looks')
def radios():
    r = lambda i, l, ch, a='', b='': f'<div class="kit-w"><label class="radio"{a}><input type="radio" name="{i}-#k"{ch}{b}> {l}</label></div>'
    return boxes([(n, '', [r('live', l, ch)] + [r(f'{s}{n[:3]}', l, ch, f' data-show="{"hover active" if s == "active" else s}"' if s != 'focus' else '', SHOW(s) if s == 'focus' else ' tabindex="-1"') for s in ('hover', 'active', 'focus')]) for n, l, ch in (('Chosen', 'Snowflake', ' checked'), ('Not chosen', 'BigQuery', ''))], ('', 'Live', 'Pointed at', 'Pressed', 'Keyboard focus'))
# a component whose class is not the name of its file, and the two that stand on no coloured page yet
CLS = {'button': 'btn', 'select': r'<select', 'mark': r'<mark', 'wordmark': r'class="(?:wordmark|header__mark)"', 'link': r'<p[^>]*>[^<]*<a ', 'breadcrumb': 'crumb', 'listing': 'list', 'section': 'band', 'source-section': 'source-section'}
NOT_YET = set()
REG = re.findall(r"group: '(\w+)', pages: \[(.*?)\n  \]", open('design/kit/_nav.js').read(), re.S)
MADE = {f[:-5]: l.replace('&rsquo;', "'") for g, b in REG if g in ('Atoms', 'Molecules', 'Organisms') for f, l in re.findall(r"file: '(.*?)', label: '(.*?)'", b)}
def cases(m):
    """Variants of a wide component, one under another: name | class | when and where | sample."""
    return ''.join(f'<div class="kit-case"><h3>{a}</h3><p><small>{b}. {d}</small></p><div class="kit-box">{h}</div></div>' for a, b, d, h in ([y.strip() for y in x.split(' | ', 3)] for x in m[1].split('\n')))
def themes(m):
    it = [x.split(' | ', 1) for x in m[1].split('\n')]
    return ''.join(f'<div class="kit-theme-box" data-theme="{k}"><h3>{h}</h3>' + ''.join(f'<p class="kit-name"><small>{a}</small></p><div class="kit-box">{x.replace("#k", k)}</div>' for a, x in it) + '</div>' for k, h in (('light', 'Light'), ('dark', 'Dark')))
# a component that asks its container is drawn in one, otherwise the sample silently looks as in a wide place
ASKS = {c for t in CSS.values() for q in re.findall(r'@container[^{]*\{((?:[^{}]*\{[^{}]*\})*)', t) for sel in re.findall(r'([^{}]+)\{', q) for x in apart(sel) for c in re.findall(r'^\s*\.([\w-]+)', x)}
HOLDS = {c for t in CSS.values() for sel in re.findall(r'([^{}]+)\{[^{}]*container-type', t) for x in apart(sel) for c in re.findall(r'^\s*\.([\w-]+)', x)}
def held(title, body):
    seen = False
    for c in re.findall(r'class="([^"]*)"', body):
        lost = ASKS & set(c.split()); assert seen or not lost, f'sample "{title}": {lost} asks its container and has none above it. Put it into <div class="page page--wide"><main>, or into the sheet it stands in'
        seen = seen or bool(HOLDS & set(c.split()))
def frame(m):
    """A real window for what answers to the window: a page, a header, a dialog. width | height, 0 is as high as its content | theme | ground | title | markup."""
    w, hgt, th, st, title, body = [y.strip() for y in m[1].split(' | ', 5)]
    held(title, body)
    doc = f'<!doctype html><html lang="en" data-theme="{th}"><head><meta charset="utf-8"><title>{title}</title><base target="_self"><link rel="stylesheet" href="../system/index.css"><style>body{{min-height:0}}</style></head><body data-state="{st}">{body}</body></html>'
    return f'<div class="kit-frame" tabindex="0"><iframe title="{title}" width="{w}" height="{hgt if hgt != "0" else 400}"{" data-fixed" if hgt != "0" else ""} srcdoc="{html.escape(doc)}"></iframe></div>'
def limits(label):
    """The rules of use that name this component. Their only author is the table in architecture.md."""
    li = ''.join(f'<li>{md1(r[1])}</li>' for r in USE if label in r[4].split(', '))
    return f'<h3>Limits</h3><ul>{li}</ul><p><a href="architecture.html#rules-of-use">All rules of use</a>, with where each one comes from</p>\n' if li else ''
USE = [[c.strip() for c in l.strip('|').split('|')] for l in next(s for s in a if s.startswith('Rules of use')).split('\n') if re.match(r'\| \d+ \|', l)]
for r in USE:
    assert len(r) >= 5 and all(r), f'rule of use {r[0]}: an empty cell, "Taken from" included'
    odd = set(r[4].split(', ')) - set(MADE.values()); assert not odd, f'rule of use {r[0]}: no such component {odd}'
assert [int(r[0]) for r in USE] == list(range(1, len(USE) + 1)), 'the numbers of the rules of use do not run in order'
_i = open('design/kit/docs/inventory.md').read(); WIDTH, MOVE = {}, {}
for r in re.findall(r'^\| (?:atoms|molecules|organisms) \| (.*) \|$', _i[_i.index('## Consolidation'):], re.M):
    c = r.split(' | '); assert len(c) == 4 and c[2].strip() and c[3].strip(), f'inventory.md, "Consolidation": {c[0]} has no "Behaviour at width" or no "Movement"'
    WIDTH[c[0].strip('*')] = c[2]; MOVE[c[0].strip('*')] = c[3]
def at_width(label):
    return '' if WIDTH[label].startswith('Does not adapt') else f'<h3>Behaviour at width</h3><p>{md1(WIDTH[label])}.</p><p><a href="responsive.html">All points and thresholds</a></p>\n'
def moving(label):
    return '' if MOVE[label].startswith('None') else f'<h3>Movement</h3><p>{md1(MOVE[label])}.</p><p><a href="motion.html">See it move</a></p>\n'
for f, label in MADE.items():
    css = open(f'design/system/components/{f}.css').read()
    s = open(f'design/kit/src/{f}.html').read()
    if f == 'button': s = s.replace('{{states}}', button_states())
    s = re.sub(r'\{\{live\n(.*?)\n\}\}', live, s, flags=re.S); s = re.sub(r'\{\{looks\n(.*?)\n\}\}', looks, s, flags=re.S)
    s = re.sub(r'\{\{cases\n(.*?)\n\}\}', cases, s, flags=re.S); s = re.sub(r'\{\{themes\n(.*?)\n\}\}', themes, s, flags=re.S)
    s = re.sub(r'\{\{frame (.*?)\}\}', frame, s)
    if '{{radio}}' in s: s = s.replace('{{radio}}', radios())
    s = s.replace('{{tech}}', tech(f, css, CLS.get(f, f))); assert '{{' not in s, f
    s = re.sub(r'(<!-- section rule .*?)(?=<!-- section )', lambda x: x[1] + limits(label), s, count=1, flags=re.S)
    s = re.sub(r'(<!-- section anatomy .*?)(?=<!-- section )', lambda x: x[1] + at_width(label), s, count=1, flags=re.S)
    s = re.sub(r'(<!-- section states .*?)(?=<!-- section )', lambda x: x[1] + moving(label), s, count=1, flags=re.S)
    lead, *secs = re.split(r'<!-- section ', s.replace('<!-- lead -->', ''))
    got = [x.split(' | ')[0] for x in secs]; assert got == ['anatomy', 'variants', 'use', 'rule', 'states', 'code'], f'design/kit/src/{f}.html has the sections {got}. A page of a component has six: anatomy, variants, use, rule, states, code'
    secs = [(x.split(' | ')[0], x.split(' | ')[1].split(' -->')[0], x.split(' -->', 1)[1].strip()) for x in secs]
    page(f, label, lead.strip(), secs, f'<style>/* states drawn from the css of the system */\n{drawn(BASE + open("design/system/components/link.css").read() + (css if f != "link" else "") + (open("design/system/components/field.css").read() if f == "select" else ""))}\n</style>\n')

# patterns: the table in architecture.md names the screens, the registry of the wireframes gives their pages, the colour is counted
WF = {}
for l in open('wireframes/_nav.js').read().split('{ cluster:')[1:]:
    m = re.search(r"label:'([^']*)', node:'([\d.]+)'", l); fs = re.findall(r"file:'([^']+)'", l)
    if fs: WF[m[2]] = (m[1], fs)
DONE = {f[7:] for f in glob.glob('design/*.html')}
PAT = {r[0]: r for r in ([c.strip() for c in l.strip('|').split('|')] for l in next(s for s in a if s.startswith('Patterns')).split('\n') if re.search(r'`[\w-]+\.css`', l) and l.startswith('|'))}
def screens(r):
    ns = re.findall(r'\d\.\d', r[4]); ns = [n for n in WF if n not in ns] if r[4].startswith('All but') else ns
    c = [n for n in ns if WF[n][1][0] in DONE]
    assert len(ns) >= 3 and len(c) == int(r[5]), f'architecture.md, table "Patterns", row "{r[0]}": {len(ns)} grey screens, {len(c)} in colour, the column "In colour" says {r[5]}'; return ns, c
node = lambda n: f'<a href="../../wireframes/{WF[n][1][0]}">{n} {WF[n][0]}</a>'
def screen(m):
    """A page of the product in a window: name | width | height | theme | title."""
    n, w, hgt, th, title = [x.strip() for x in m[1].split('|')]; assert n + '.html' in DONE, n
    return f'<div class="kit-frame" tabindex="0"><iframe src="../{n}.html" title="{title}" width="{w}" height="{hgt}" data-fixed{" data-dark" if th == "dark" else ""}></iframe></div>'
def borrowed(m):   # a sample that already stands on the page of a component
    f, title = [x.strip() for x in m[1].split('|')]
    return frame(next(x for x in re.finditer(r'\{\{frame (.*?)\}\}', open(f'design/kit/src/{f}.html').read()) if x[1].split(' | ')[4] == title))
def pattern_cards():
    look = {'Frame of a page': 'number-card | 360 | 420', 'Heading with a way back': 'define-metric | 360 | 420', 'Page with a side list': 'privacy | 1200 | 560'}
    out = ''
    for n, r in PAT.items():
        ns, c = screens(r)
        assert n in look, f'{n}: say in pattern_cards() which screen shows it'
        out += f'<div class="kit-case"><h3><a href="{r[1].strip("`")[:-4]}.html">{n}</a></h3><p><small>Built from: {r[3]}. On {len(ns)} grey screens, {len(c)} of them in colour.</small></p><div class="kit-frames kit-gap-top">' + screen(['', f'{look[n]} | light | {n}']) + '</div></div>'
    return out
for d, known in (('components', MADE), ('patterns', {f[:-5] for g, b in REG if g == 'Patterns' for f in re.findall(r"file: '(.*?)'", b)})):
    odd = {f.split('/')[-1][:-4] for f in glob.glob(f'design/system/{d}/*.css')} - set(known); assert not odd, f'design/system/{d}: {odd} without a page. Add it to design/kit/_nav.js and write design/kit/src/<name>.html'
PMADE = {f[:-5]: l for g, b in REG if g == 'Patterns' for f, l in re.findall(r"file: '(.*?)', label: '(.*?)'", b)}
assert {l for l in PMADE.values()} == {'Patterns', *PAT}, 'the registry and the table name different patterns'
for f, label in PMADE.items():
    s = open(f'design/kit/src/{f}.html').read()
    if label in PAT:
        r = PAT[label]; ns, c = screens(r); css = open(f'design/system/patterns/{f}.css').read()
        assert not re.search(r'--(?:bg|text|line|fill|color)-|#[0-9a-f]{3}', re.sub(r'/\*.*?\*/', '', css, flags=re.S)), f'{f}: a pattern has no colour'
        s = s.replace('{{where}}', f'<p>{len(ns)} screens of the grey product. In colour: {len(c)}.</p>' + table(['Screen', 'In colour'], [(node(n), f'<a href="../{WF[n][1][0]}">Open</a>' if n in c else 'Not yet') for n in ns]))
        s = s.replace('{{tech}}', f'<h3>File</h3><p><code>design/system/patterns/{f}.css</code></p><p><small>It reads no colour. Read directly: ' + ', '.join(f'<code>--{x}</code>' for x in dict.fromkeys(re.findall(r'var\(--([\w-]+)\)', css))) + '.</small></p>')
    s = s.replace('{{patterns}}', pattern_cards())
    s = re.sub(r'\{\{node ([\d.]+)\}\}', lambda m: node(m[1]), s); s = re.sub(r'\{\{screen (.*?)\}\}', screen, s); s = re.sub(r'\{\{from (.*?)\}\}', borrowed, s); s = re.sub(r'\{\{frame (.*?)\}\}', frame, s, flags=re.S)
    assert '{{' not in s, f
    lead, *secs = re.split(r'<!-- section ', s.replace('<!-- lead -->', ''))
    page(f, label, lead.strip(), [(x.split(' | ')[0], x.split(' | ')[1].split(' -->')[0], x.split(' -->', 1)[1].strip()) for x in secs])

# responsive: the words are responsive.md, the windows are live
def windows(*a): return '<div class="kit-frames">' + ''.join(f'<div><p class="kit-name"><small>{c}</small></p>{screen(["", f"{n} | {w} | {h} | light | {c}"])}</div>' for n, w, h, c in a) + '</div>'
def behaves(level):
    rows = [(f'<a href="{next(f for f, l in MADE.items() if l == n)}.html">{esc(n)}</a>', md1(WIDTH[n])) for n in LEVEL[level]]
    k = sum(not WIDTH[n].startswith('Does not adapt') for n in LEVEL[level]); return f'<h3>{level.capitalize()}: {len(rows)}, {k} adapt</h3>' + table(['Component', 'Behaviour at width'], rows)
LEVEL = {}
for l, n in re.findall(r'^\| (atoms|molecules|organisms) \| \*\*(.+?)\*\* \|', _i[_i.index('## Consolidation'):], re.M): LEVEL.setdefault(l, []).append(n)
R = lambda k: md(re.sub(r'(?m)^### ', '', resp[k]))
page('responsive', 'Responsive', 'One layout that breathes. Two points for the whole product, and everything else follows the room it is given.', [
 ('ways', 'Three ways', R('Three ways') + windows(('metric-registry', 360, 520, 'A phone, 360px'), ('metric-registry', 740, 520, 'A width nobody drew, 740px')) + windows(('metric-registry', 1280, 520, 'A computer, 1280px'))),
 ('points', 'Points', R('Points') + '<h3>The header and the dialog on both sides of 700px</h3>' + windows(('send', 690, 560, '690px'), ('send', 710, 560, '710px'))),
 ('containers', 'Containers', R('Container thresholds') + R('Width and grid')),
 ('type', 'Typography', R('Typography') + '<p><a href="typography.html">The whole scale</a></p>'),
 ('shell', 'Shell', R('Shell') + windows(('define-metric', 360, 420, 'Narrow: two lines, the second one stays')) + windows(('define-metric', 1280, 420, 'Wide: one line, it stays'))),
 ('components', 'Components', ''.join(behaves(l) for l in ('atoms', 'molecules', 'organisms'))),
 ('patterns', 'Patterns', table(['Pattern', 'Behaviour at width'], [('<a href="page-frame.html">Frame of a page</a>', 'Capped as wide as a card, or wide with the content capped at 75rem'), ('<a href="way-back.html">Heading with a way back</a>', 'Does not adapt: the path wraps'), ('<a href="side-page.html">Page with a side list</a>', 'The list is a column of 13.75rem from 56.25rem, one line above the content below that')]) + windows(('privacy', 360, 480, 'A document, 360px')) + windows(('privacy', 1280, 480, 'A document, 1280px'))),
 ('new', 'New behaviour', R('New behaviour') + '<p>Whether anything moves when the layout changes at a point: <a href="motion.html">Motion</a>.</p>'),
 ('audit', 'Every screen', R('Audit of the screens')),
 ('census', 'Census', R('Census') + '<h3>Widths where it used to break</h3>' + R('Widths where it used to break')),
 ('ban', 'What a screen may not do', R('What a screen may not do'))])

# motion: the words are motion.md, the samples are design/kit/src/motion.html and move by the tokens
MOT = dict(re.findall(r'^## (.+?)\n(.*?)(?=^## |\Z)', open('design/kit/docs/motion.md').read(), re.M | re.S))
for n, v in re.findall(r'`--((?:dur|ease|move)-\w+)` \| (\S+) \|', MOT['Durations'] + MOT['Curves'] + MOT['Distances']): assert P[n] == v, f'motion.md says --{n} {v}, tokens.css {P[n]}'
named = {n for n in P if n.startswith(('dur-', 'ease-', 'move-'))}; assert named == set(re.findall(r'^\| `--([\w-]+)`', MOT['Durations'] + MOT['Curves'] + MOT['Distances'], re.M)), 'motion.md and tokens.css name different tokens of movement'
s = open('design/kit/src/motion.html').read()
s = re.sub(r'\{\{md (.+?)\}\}', lambda m: md(MOT[m[1]]), s); assert '{{' not in s
lead, *secs = re.split(r'<!-- section ', s.replace('<!-- lead -->', ''))
page('motion', 'Motion', lead.strip(), [(x.split(' | ')[0], x.split(' | ')[1].split(' -->')[0], x.split(' -->', 1)[1].strip()) for x in secs], '<script src="_motion.js" defer></script>\n')

# guide
s = open('design/kit/src/why.html').read()
bl = open('design/kit/docs/backlog.md').read(); s = s.replace('{{backlog}}', md(bl[bl.index('| What'):]))
s = re.sub(r'\{\{screen (.*?)\}\}', screen, s); assert '{{' not in s
assert f'{len({n for n in WF if WF[n][1][0] in DONE})} screens of {len(WF)} are in colour' in s, 'design/kit/src/why.html counts the coloured screens wrong'
lead, *secs = re.split(r'<!-- section ', s.replace('<!-- lead -->', ''))
page('why', 'System guide', lead.strip(), [(x.split(' | ')[0], x.split(' | ')[1].split(' -->')[0], x.split(' -->', 1)[1].strip()) for x in secs])

# hub
inv = open('design/kit/docs/inventory.md').read(); inv = inv[inv.index('## Consolidation'):]
COMP = re.findall(r'^\| (atoms|molecules|organisms) \| \*\*(.+?)\*\* \|', inv, re.M); assert {n for _, n in COMP} == set(MADE.values()), f'the inventory, "Consolidation", and design/kit/_nav.js name different components: {sorted({n for _, n in COMP} ^ set(MADE.values()))}'
assert [str(sum(l == x for l, _ in COMP)) for x in ('atoms', 'molecules', 'organisms')] == re.findall(r'^\| (?:Atoms|Molecules|Organisms) \|.*\| (\d+) \|$', open('design/kit/docs/architecture.md').read(), re.M), 'the ladder in architecture.md counts wrong'
reg = [(g, re.findall(r"file: '(.*?)', label: '(.*?)', blurb: '(.*?)'", b)) for g, b in re.findall(r"group: '(\w+)', pages: \[(.*?)\n  \]", open('design/kit/_nav.js').read(), re.S)]
card = lambda f, l, b, cls='is-colour': f'<li class="o-card {cls}"><h3><a href="{f}">{l}</a></h3><p class="o-meta">{b}</p></li>'
css = re.search(r'<style>.*?</style>', open('design/overview.html').read(), re.S)[0]
sec = [('foundations', 'Foundations', '<p>What everything else is made of. Accepted by the owner on 2026-12-24.</p><ul class="o-cards">' + ''.join(card(*x) for x in reg[0][1]) + '</ul>')]
for l in ('atoms', 'molecules', 'organisms'):
    c = [n for x, n in COMP if x == l]; made = dict(reg).get(l.capitalize(), []); n0 = len(c); c = [n for n in c if n not in [x[1].replace('&rsquo;', "'") for x in made]]
    sec.append((l, l.capitalize(), f'<p>{len(made)} of {n0} have their own file and page.</p>' + ('<ul class="o-cards">' + ''.join(card(*x) for x in made) + '</ul>' if made else '') + '<p class="o-chips">' + ''.join(f'<span class="o-chip is-grey">{n}</span>' for n in c) + '</p>'))
sec.append(('patterns', 'Patterns', f'<p>{len(PAT)} compositions that stand on three screens or more.</p><ul class="o-cards">' + ''.join(card(*x) for x in dict(reg)['Patterns']) + '</ul>'))
sec.append(('checks', 'Checks', '<ul class="o-cards">' + ''.join(card(*x, 'is-plain') for x in dict(reg)['Checks']) + '</ul>'))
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
  <p class="standfirst lede">The kit of stage 07, split into a system: values with roles, two themes, one file for each of {len(COMP)} components. The coloured screens stand on it. Stage 09 adds patterns and rules of use.</p></header>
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
