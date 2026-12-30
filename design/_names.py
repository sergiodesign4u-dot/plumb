"""Old names of the kit to the classes of the system. The map with its reasons: design/kit/docs/inventory.md, "Map of renames".
Used by _build.py: a copy is checked against its wireframe first and translated here after that."""
import re

STATE = {'untimed': 'untimed', 'overdue': 'late', 'down': 'down', 'empty': 'empty', 'loading': 'loading'}
OLD = ('header__mark', 'header__search-route', 'choice__item', 'connection--plain', 'source-line--last', 'attribution--contact', 'document__body', 'list__empty', 'section')

def tape(c='tape', **data):
    return f'<span class="{c}"' + ''.join(f' data-{k}="{v}"' for k, v in data.items() if v is not None) + ' aria-hidden="true"></span>'

WAITS = '<span class="owner-mark owner-mark--small owner-mark--waits" aria-hidden="true"></span>'   # invited and not here yet: a circle without a name
def mark(who, size=''): return f'<span class="owner-mark{size}" aria-hidden="true">{who}</span>'

def cls(t, old, new):   # one class for another, inside class="..."
    def f(x):
        c = x[1].split()
        if old not in c: return x[0]
        i = c.index(old); c[i:i + 1] = new.split()
        return f' class="{" ".join(c)}"' if c else ''
    return re.sub(r' class="([^"]*)"', f, t)

def inside(t, start, tag, fn):   # apply fn to every element that opens with start, nesting counted
    out, at = '', 0
    for m in re.finditer(start, t):
        if m.start() < at: continue
        depth, end = 0, None
        for x in re.finditer(rf'<(/?){tag}\b', t[m.start():]):
            depth += -1 if x[1] else 1
            if not depth: end = t.index('>', m.start() + x.start()) + 1; break
        out += t[at:m.start()] + fn(t[m.start():end]); at = end
    return out + t[at:]

def to_system(t):
    state = re.search(r'<body data-state="(\w+)"', t)[1]
    t = t.replace('header__mark', 'wordmark').replace('header__search-route', 'header__route')

    # the drawings that were pseudo-elements are elements now
    def clock(x):
        run, now = (re.search(rf'data-{k}="([^"]*)"', x[1])[1] for k in ('run', 'now'))
        return re.sub(r' data-(kind|run|now)="[^"]*"', '', x[1]) + x[2] + tape(state=STATE.get(state), run=run, now=now)
    t = re.sub(r'(<p class="state"[^>]*data-kind="time"[^>]*>)(.*?</p>)', clock, t, flags=re.S)
    t = re.sub(r'<p class="attribution" data-initials="(\w+)">(.*?)</p>(\s*)(?:<p class="attribution attribution--contact">(.*?)</p>)?',
               lambda x: f'<div class="attribution">{mark(x[1])}<div><p>{x[2]}</p>' + (f'<p>{x[4]}</p>' if x[4] else '') + '</div></div>' + ('' if x[4] else x[3]), t, flags=re.S)
    t = re.sub(r'<span class="tile__state"(?: data-kind="(\w+)")?>', lambda x: '<span class="tile__state">' + tape('tape tape--small', state=x[1]), t)
    t = re.sub(r'<span class="tile__owner" data-initials="(\w+)">', lambda x: '<span class="tile__owner">' + mark(x[1], ' owner-mark--large'), t)

    # list
    t = re.sub(r'(<td role="cell" class="list__state") data-age="(\w+)">(.*?)</td>', lambda x: f'{x[1]}>{x[3]}' + tape('tape tape--small', state=STATE.get(x[2])) + '</td>', t, flags=re.S)
    t = re.sub(r'(<td role="cell" class="list__owner") data-initials="(\w+)">', lambda x: x[1] + '>' + mark(x[2], ' owner-mark--small'), t)
    t = re.sub(r'<tr role="row"( data-wf-when="\w+" hidden)?>(?=\s*<td)', r'<tr role="row" class="list-row"\1>', t)
    ghost = re.search(r'<tr role="row" class="list__ghost" aria-hidden="true">(.*?)</tr>\s*', t, re.S)
    if ghost:
        names = ''.join(f'<span>{n}</span>' for n in re.findall(r'<td[^>]*>(.*?)</td>', ghost[1]))
        t = t.replace(ghost[0], '')
        t = re.sub(r'<tr role="row" class="list__empty">(\s*<td role="cell" colspan="3">)(.*?)</td>',
                   lambda x: f'<tr role="row" class="list__blank">{x[1]}<p class="list__ghost" aria-hidden="true">{names}</p><div class="empty">{tape("tape tape--blank")}<p>{x[2]}</p></div></td>', t, flags=re.S)

    t = t.replace('<div class="empty empty--alone">', '<div class="empty empty--alone">' + tape('tape tape--blank'))   # nothing found: the same tape without a print

    # words
    t = inside(t, r'<p class="tile[ "]', 'p', lambda b: b.replace('<mark>', '<mark class="mark mark--plain">'))
    t = t.replace('<mark>Later', '<mark class="mark mark--late">Later').replace('<mark>', '<mark class="mark">')
    t = re.sub(r'class="definition--before"', 'class="definition definition--before"', t)
    t = inside(t, r'<div class="definition[ "]', 'div', lambda b: re.sub(r'<p>', '<p class="definition__text">', b))

    # controls
    t = cls(cls(t, 'choice__item', 'radio'), 'connection--plain', '')
    t = cls(t, 'source-line--last', '')
    t = re.sub(r'(<select class="field)', r'\1 select', t).replace('class="secret field--error"', 'class="secret secret--error"')

    # source section, dialog
    t = inside(t, r'<section class="source-section"', 'section', lambda b: b.replace('class="rows"', 'class="rows rows--ink"'))
    t = inside(t, r'<section class="dialog"', 'section', lambda b: b.replace('class="actions"', 'class="actions actions--dialog"').replace('class="muted"', 'class="dialog__note"').replace('<p>', '<p class="dialog__text">'))

    # forms
    if 'page--form' in t:
        t = t.replace('aria-describedby="save-note" disabled>Save', 'aria-describedby="save-note" aria-disabled="true">Save')   # Tab reaches Save, so its reason is heard; design/_ctx.js holds it still
        t = inside(t, r'<form class="form"', 'form', lambda b: re.sub(r'class="actions"', 'class="actions actions--sticky"', b))
        t = re.sub(r'((?:<(p|nav) class="crumb".*?</\2>\s*)+)(<h1>.*?</h1>)', lambda x: '<header class="page-heading page-heading--band">' + x[1].replace('class="crumb"', 'class="crumb crumb--flush"') + x[3] + '</header>', t, count=1, flags=re.S)
        t = re.sub(r'class="connection( connection--empty)?"', r'class="connection\1 connection--band"', t)

    # settings: the heading across, then the list and the sheets
    if '<div class="settings">' in t:
        t = re.sub(r'(<td role="cell" class="members__person") data-initials="(\w+)">', lambda x: x[1] + '>' + mark(x[2], ' owner-mark--small'), t)
        t = inside(t, r'<table role="table" class="members"', 'table', lambda b: re.sub(r'list-row(">\s*<td role="cell" colspan)', r'member-row member-row--why\1', b).replace('"list-row"', '"member-row"').replace('class="field select"', 'class="field field--small select"'))
        t = re.sub(r'"member-row"(>(?:(?!</tr>).)*</tr>\s*<tr role="row" class="member-row member-row--why")', r'"member-row member-row--refused"\1', t, flags=re.S)
        t = re.sub(r'"member-row"(>\s*<td role="cell" class="members__person">)([^<@]*@)', lambda x: '"member-row member-row--invited"' + x[1] + WAITS + x[2], t)
        t = re.sub(r' disabled (?=aria-describedby="(?:last-admin|no-seats)")', ' aria-disabled="true" ', t)   # the keyboard reaches it, so the reason is heard; design/_ctx.js holds it still
        t = re.sub(r'<p class="actions">(\s*)<label class="(?:caption|label)" for="seats">(.*?)</label>(\s*)<input class="field[^"]*"(.*?)<button class="btn"(.*?)</p>', r'<div class="form form--line form--short">\1<div class="field-row"><label class="label" for="seats">\2</label>\3<input class="field field--number"\4</div><button class="btn btn--large"\5</div>', t, flags=re.S)   # a short number and its button stand side by side
        crumb = re.search(r'<nav class="crumb".*?</nav>\s*', t, re.S)[0]; h1 = re.search(r'<h1>.*?</h1>\s*', t)[0]
        t = t.replace(crumb, '').replace(h1, '')
        t = inside(t, r'<div class="settings">', 'div', lambda b: b[:-6] + '</div></div>')
        t = re.sub(r'(<div class="settings">\s*)(<nav class="side-list.*?</nav>)', lambda x: x[1] + '<div class="side-page">' + x[2] + '<header class="page-heading page-heading--band">' + crumb.strip().replace('class="crumb"', 'class="crumb crumb--flush"') + h1.strip() + '</header>', t, flags=re.S)

    # documents
    def document(b):
        rail = re.search(r'<nav class="side-list".*?</nav>', b, re.S); rail = rail[0] if rail else ''   # 6.7 has no list; its text stands where it stands on the other documents
        b = (b.replace(rail, '') if rail else b).replace('<div class="document__body">', '<div class="side-page side-page--end">' + rail.replace('class="side-list"', 'class="side-list side-list--line"'))
        head = re.search(r'<header class="page-heading[^"]*">.*?</header>', b, re.S)[0]
        return b.replace(head, head.replace('class="page-heading', 'class="page-heading page-heading--band').replace('class="crumb"', 'class="crumb crumb--flush"').replace('class="caption"', 'class="page-heading__date"'))
    t = inside(t, r'<div class="document"', 'div', document)
    t = inside(t, r'<div class="holds"', 'div', lambda b: b.replace('class="caption"', 'class="caption caption--display"'))
    t = inside(t, r'<div class="panel[^"]*panel--gone', 'div', lambda b: re.sub(r'<p><strong>(.*?)</strong></p>', r'<p class="caption caption--display">\1</p>', b))

    # a split band holds its text in one column, unless a drawing or the questions stand there
    t = re.sub(r'<dt data-kind="(\w+)">(.*?)</dt>', lambda x: f'<dt>{tape("tape tape--small", state="changed" if x[1] == "changed" else STATE.get(x[1]))}{x[2]}</dt>', t)
    t = inside(t, r'<section class="section band band--split', 'section', lambda b: b if re.search('class="(?:transfer|crowd|slips|faq)', b) else re.sub(r'(</h2>)(.*)(</section>)', r'\1<div class="band__body">\2</div>\3', b, flags=re.S))

    t = inside(t, r'<table role="table" class="compare"', 'table', lambda b: b.replace(' class="list-row"', ''))   # a pair is not a row of a list

    # public pages
    t = t.replace('class="section prose"', 'class="prose side-page__main"').replace('class="section band', 'class="band').replace('class="section"', 'class="band"')
    t = t.replace('class="hero__claim"', 'class="page-heading hero__claim"')
    if '<section class="system"' in t: t = re.sub(r'class="footer footer--(\w+)"', r'class="footer footer--\1 footer--wide"', t)

    left = {c for m in re.findall(r'class="([^"]*)"', t) for c in m.split()} & set(OLD)
    assert not left, left
    return t
