"""Builds design/kit/kit.html, the showcase of the kit, and design/kit/shell.html, the markup of the frames.
Reads design/kit/kit.css and design/kit/docs/inventory.md. Run from the repository root: python3 design/_kit.py"""
import html, re
css = open('design/kit/kit.css').read()
roots = re.findall(r':root\{(.*?)\n\}', css, re.S)
def toks(b): return [(n, v.strip(), (c or '').strip()) for n, v, c in re.findall(r'(--[\w-]+):([^;]+);[ \t]*(?:/\*(.*?)\*/)?', b)]
old, new = toks(roots[0]), toks(roots[1])
_src = open('design/_build.py').read()
_ns = {}; exec(_src[_src.index('def art('):_src.index('def product(')], _ns); DRAW = _ns['DECOR']
esc = lambda s: html.escape(s, quote=False)
def btn(t, c='', tag='button', x=''): return f'<{tag} class="btn{" " + c if c else ""}"{" type=button" if tag == "button" else " href=#button"}{x}>{t}</{tag}>'
MAIL = '<a href="mailto:analytics@northwind.com">analytics@northwind.com</a>'
NOW = 'Distinct accounts with at least one session in the last 7 days, counted on the account, not the user.'

HEADER = '''<header class="header"><a href="#shell" class="header__mark">Plumb</a>
<nav class="header__nav" aria-label="Main"><a href="#shell" aria-current="page">Metrics</a><a href="#shell">Sources</a></nav>
<a href="#shell" class="header__search-route">Search</a>
<details class="header__account"><summary>Dana R.</summary><div class="header__menu"><a href="#shell">Sign out</a></div></details></header>'''
BAR = f'<header class="bar"><a class="wordmark" href="#shell">Plumb</a>{btn("Sign in", "btn--small", "a")}</header>'
col = lambda t, ls, o='': f'<details class="disclosure disclosure--column"{o}><summary>{t}</summary>' + ''.join(f'<a href="#shell">{l}</a>' for l in ls) + '</details>'
LINE = 'Plumb keeps no copy of the data. Every number is queried from its source when the card is opened.'
FULL = f'''<footer class="footer footer--full"><span>{LINE}</span><div class="footer__columns">
{col("Product", ["What Plumb is", "Pricing", "Documentation"], " open")}{col("Trust and legal", ["Trust and security", "Privacy", "Terms"], " open")}{col("Support", ["Support and contact"], " open")}</div><span>Plumb, 2026</span></footer>'''
APP = '<footer class="footer footer--app"><span>Plumb</span><span>2026</span></footer>'
MIN = f'<footer class="footer footer--minimal"><span>{LINE}</span><span class="footer__links"><a href="#shell">What Plumb is</a><a href="#shell">Privacy</a><a href="#shell">Terms</a></span></footer>'

seq = 0
def field(l, c, hint='', err=False, note=''):
    global seq; seq += 1; i = f'f{seq}'; c = c.replace('ID', i, 1)
    if hint: c = c.replace(' ', f' aria-describedby="{i}-h" ', 1)
    return f'<div class="field-row"><label class="label" for="{i}">{l}{f" <span>{note}</span>" if note else ""}</label>{c}' + (f'<p class="hint{" hint--error" if err else ""}" id="{i}-h">{hint}</p>' if hint else '') + '</div>'
inp = lambda v='', x='', c='': f'<input id="ID" class="field{c}" type="text" value="{v}"{x}>'
sel = lambda *o, x='': f'<select id="ID" class="field"{x}>' + ''.join(f'<option>{q}</option>' for q in o) + '</select>'
CAD = sel('Hourly', 'Every 15 minutes', 'Daily', 'Weekly')
choice = '<fieldset class="field-row"><legend class="label">Source</legend><div class="choice">' + ''.join(f'<label class="choice__item"><input type="radio" name="w"{" checked" if n == "Snowflake" else ""}>{n}</label>' for n in ('Snowflake', 'BigQuery', 'Postgres')) + '</div></fieldset>'
secret = f'<div class="field-row"><span class="label">Private key</span><div class="secret"><span>Set, not shown</span>{btn("Replace", "btn--small")}</div></div>'
SQL = 'select count(distinct account_id) from fact_session where ts &gt; dateadd(day, -7, current_date)'

STATES = {'asof': ('2:05', '2:25', 'Data as of 2:05 PM, 20 minutes ago', 'Expected hourly. Queried at 2:25 PM'),
          'overdue': ('9:05', '2:25', 'Data as of 9:05 AM, 5 hours ago', 'Expected hourly. Queried at 2:25 PM'),
          'down': ('2:05 PM yesterday', '', 'Source is down', 'Last successful run: 2:05 PM yesterday'),
          'empty': ('', '2:25', 'Queried at 2:25 PM', 'Expected hourly'),
          'loading': ('', '', 'Querying Snowflake', 'Expected hourly')}
def state(k):
    r, n, b, s = STATES[k]; return f'<p class="state" data-kind="time" data-run="{r}" data-now="{n}"><b>{b}</b><span>{s}</span></p>'
CH = '<p class="state" data-kind="changed"><b>The definition changed after this link was made</b><span>Dana Reyes changed it on August 3</span><span>The number above uses the new definition.</span></p>'
LATE = '<p class="state" data-kind="late"><b>Later than expected</b><span>The source answered, but its data has not been updated since 9:05 AM</span></p>'
att = f'<p class="attribution" data-initials="DR">Owner: Dana Reyes, Analytics. Defined on August 3.</p><p class="attribution attribution--contact">Questions: {MAIL}</p>'
src = f'<p class="source-line"><span>From Snowflake</span>{btn("Where this number came from", "btn--wide-phone", "a")}</p>'
card = lambda: f'<article class="card"><h3 class="card__name">Weekly active accounts</h3><p class="value">18,432</p>{state("asof")}<div class="definition"><p class="caption">Definition</p><p>{NOW}</p></div>{att}{src}<p class="actions">{btn("Send this number", "btn--wide", "a")}</p></article>'

def row(n, age, s, o, i): return f'<tr role="row"><td role="cell" class="list__name"><a href="#list-row">{n}</a></td><td role="cell" class="list__state" data-age="{age}">{s}</td><td role="cell" class="list__owner" data-initials="{i}">{o}</td></tr>'
def table(body, third='Owner'): return f'<table role="table" class="list"><thead role="rowgroup"><tr role="row"><th role="columnheader" scope="col">Name</th><th role="columnheader" scope="col">Last known state</th><th role="columnheader" scope="col">{third}</th></tr></thead><tbody role="rowgroup">{body}</tbody></table>'
ROWS = row('Activation rate', 'asof', 'As of 2:05 PM, 20 minutes ago', 'Dana Reyes', 'DR') + row('Average contract value', 'down', 'Source is down. Last successful run: 7:40 AM', 'Priya Raman', 'PR') + row('New accounts', 'overdue', 'As of 9:05 AM, 5 hours ago. <mark>Later than expected</mark>', 'Dana Reyes', 'DR') + row('Weekly active accounts', 'asof', 'As of 2:05 PM, 20 minutes ago. <mark>Definition changed August 3</mark>', 'Dana Reyes', 'DR')
SEARCH = '<input class="field" type="search" placeholder="Search names and definition text" aria-label="Search names and definition text">'
rows = '<dl class="rows">' + ''.join(f'<div class="row"><dt>{a}</dt><dd>{b}</dd></div>' for a, b in (('Source', 'Snowflake, ANALYTICS.PROD'), ('Last successful run', '2:05 PM today'), ('Expected update', 'Hourly'))) + '</dl>'
crumb = '<nav class="crumb" aria-label="Breadcrumb"><a href="#breadcrumb">Metrics</a> › <a href="#breadcrumb">Weekly active accounts</a> › Edit metric</nav>'
faq = lambda o='': f'<details class="disclosure"{o}><summary>Do people need an account to read a number?</summary><p>No. Anyone with the link can open the card. They do not need an account.</p></details>'
side = lambda: '<nav class="side-list" aria-label="Documents"><p class="caption">Legal and content</p><a href="#side-list">Documentation</a><a href="#side-list" aria-current="page">Privacy policy</a><a href="#side-list">Terms of service</a><a href="#side-list">Support and contact</a></nav>'
heading = lambda h, l: f'<div class="page-heading"><h3 class="k-h1">{h}</h3>{l}</div>'
BAN = {'': '<b>The query did not run.</b><p>Snowflake answered with an error. Your definition is unchanged and nothing was saved.</p>', ' banner--info': '<b>Snowflake is connected.</b><p>Plumb reached xy12345.us-east-1, signed in as plumb_reader and found ANALYTICS. You can save this source.</p>',
       ' banner--blocked': '<b>This source cannot be deleted.</b><p>4 metrics read from it. Delete them or move them to another source first.</p>'}
ban = lambda k: f'<div class="banner{k}">{BAN[k]}</div>'
steps = '<div class="banner banner--info"><b>Testing the connection</b><ol class="steps"><li aria-current="step">Reaching xy12345.us-east-1</li><li>Signing in as plumb_reader</li><li>Looking for ANALYTICS</li></ol><p>You can save the source after the test passes.</p></div>'
dlg = lambda t, b: f'<section class="dialog k-dialog" role="group" aria-label="{t}"><h2>{t}</h2>{b}</section>'
SEND = dlg('Send this number', '<p class="toast" role="status">Link copied</p><p class="dialog__link">plumb.app/m/8f2c41?v=7&amp;t=2026-08-12T14:25</p>' + f'<p class="muted">Anyone with the link can open the card.</p><p class="actions">{btn("Copy link", "btn--main btn--wide")}{btn("Share")}{btn("Close")}</p>')
DEL = dlg('Delete Weekly active accounts?', f'<p class="muted">Every link to this metric will stop working. Readers will see its name, its owner, your name and the date you deleted it. This cannot be undone.</p><p class="actions">{btn("Delete metric", "btn--danger-main btn--wide")}{btn("Cancel", "btn--wide")}</p>')

g = lambda s, c='': f'<div class="k-demo {c}">{s}</div>'          # paper, concrete, tape, ink
lab = lambda t, s: f'<div class="k-item"><span class="k-lab">{t}</span>{s}</div>'
st = lambda k, s: f'<div data-state="{k}">{s}</div>'
C = [
('Atoms', [
 ('Button', 'One main action per zone. Red only deletes, and nothing else in the product is red.',
  g(lab('Main', btn('Define a metric', 'btn--main')) + lab('Secondary', btn('Send this number')) + lab('Opens a deletion', btn('Delete metric', 'btn--danger')) + lab('Confirms a deletion', btn('Delete metric', 'btn--danger-main')) + lab('Disabled', btn('Save metric', 'btn--main', x=' disabled')) + lab('Running: the label changes', btn('Running', x=' disabled')) + lab('Deletion disabled', btn('Delete source', 'btn--danger', x=' disabled')), 'k-row')
  + g(lab('Small: a row, a bar, a secret, the definition block, the source section', btn('Remove', 'btn--small')) + lab('Medium: a card, a form, a dialog', btn('Test the connection')) + lab('Medium in the sticky row of a form: smaller on a phone', btn('Test the connection', 'btn--main btn--compact-phone')) + lab('Large: a list head, a hero, a system page, sign-in', btn('Continue with SSO', 'btn--main btn--large')), 'k-row') + g(lab('On ink', btn('Close', 'btn--inverse btn--small')), 'ink k-row') + g(lab('On yellow', btn('Define a metric', 'btn--main btn--large')) + lab('On yellow, secondary', btn('Sign in', 'btn--small')), 'tape k-row')),
 ('Red beside orange', 'The check asked for on 2026-12-24. There is no orange button: orange is the ground of a changed definition.',
  g(CH, 'flush') + g(btn('Run', '') + btn('Save metric', 'btn--main') + btn('Delete metric', 'btn--danger') + btn('Delete metric', 'btn--danger-main'), 'k-row')),
 ('Caption', '', g('<p class="caption">Definition before August 3</p>')),
 ('Disclosure', '', g(faq(' open') + faq())),
 ('One-line field', '', g(field('Name', inp('Weekly active accounts')) + field('Work email', inp('', ' placeholder="name@company.com"')) + field('Seats on this plan', '<input id="ID" class="field field--number" type="number" value="5" min="1">'), 'k-grid')),
 ('Many-line field', '', g(field('Definition', f'<textarea id="ID" class="field field--text" rows="4">{NOW}</textarea>', 'This is what the reader sees.'))),
 ('Select, radio', '', g(field('Expected update', CAD) + field('Role', sel('Admin', x=' disabled')) + choice)),
 ('Label, hint', '', g(field('Contact for questions', inp('analytics@northwind.com'), 'Anyone who opens the card sees this.', note='optional'))),
 ('Link, wordmark', '', g(f'<p>Questions: {MAIL}</p><p><a class="link" href="#link-wordmark">Trust and security</a></p>') + g('<a class="wordmark" href="#link-wordmark">Plumb</a>', 'tape')),
 ('Mark', 'Orange for changed words. Yellow for words that match a search.', g('<p>Distinct <mark>accounts</mark> with at least one session</p><p class="list__frag">Distinct accounts with at least one session in the last <mark>7 days</mark></p>')),
 ("Owner's mark", 'One look for every person.', g(att.replace('margin', ''), 'flush k-pad')),
 ('Tape, value, state line', 'The tape measures age and never grades. Each state also stands in words.',
  ''.join(g(st(k, f'<p class="value{v}">{t}</p>' + state(k) + e), 'flush') for k, v, t, e in (('asof', '', '18,432', ''), ('overdue', '', '18,432', LATE), ('asof', '', '18,432', CH), ('down', ' value--absent', 'No value can be shown', ''), ('empty', ' value--absent', 'The query ran and returned nothing', ''), ('loading', '', '<span class="skeleton" role="img" aria-label="Querying Snowflake, no value yet"></span>', '')))),
]),
('Molecules', [
 ('Action row', '', g(f'<div class="form k-flat"><p class="actions">{btn("Run")}{btn("Save metric", "btn--main")}{btn("Delete metric", "btn--danger actions__apart")}</p></div>', 'flush')),
 ('Attribution, source line', '', g(att + src, 'flush k-pad')),
 ('Banner', 'A problem is black, news is outlined, a refusal is concrete. None is red or orange.', g(''.join(ban(k) for k in BAN) + steps, 'k-stack')),
 ('Breadcrumb', '', g(crumb, 'concrete')),
 ('Comparison table', '', g('<table class="compare"><thead><tr><th scope="col">Without an account, free</th><th scope="col">Needs a seat</th></tr></thead><tbody>' + ''.join(f'<tr><td><span class="caption">Without an account, free</span>{a}</td><td><span class="caption">Needs a seat</span>{b}</td></tr>' for a, b in (('Open a number card from a link somebody sent', 'Connect a source'), ('See where the number came from', 'Own a metric'))) + '</tbody></table>')),
 ('Definition block', '', g(f'<div class="definition"><p class="caption">Definition</p><p>Distinct <mark>accounts</mark> with at least one session in the last 7 days<mark>, counted on the account, not the user</mark>.</p></div>', 'flush k-pad') + g('<div class="definition--before"><p class="caption">Definition before August 3</p><p>Distinct <mark>users</mark> with at least one session in the last 7 days.</p></div>')),
 ('Empty list message', 'An unprinted tape: nothing has been measured yet.', g('<div class="empty"><p>No metrics yet. Snowflake is connected. Define the first one: you need a name, a sentence saying what it means, and the query you already have.</p></div>', 'flush') + g('<div class="empty"><b>No metric matches “pipeline coverage”.</b><p>Search looks at names and at what each definition says.</p><a class="link" href="#empty-list-message">Clear the search</a></div>', 'flush')),
 ('Field row', 'Ordinary, a secret already set, an error.', g(field('Account identifier', inp('xy12345.us-east-1')) + secret + field('Query', f'<textarea id="ID" class="field field--text field--error" rows="3" aria-invalid="true">{SQL}</textarea>', 'Table FACT_SESSION was not found in ANALYTICS.PROD. Check the table name.', True, 'returns one value'))),
 ('Key and value rows', '', g(rows) + g(f'<section class="source-section"><h2>Where this number came from</h2>{rows}<p class="actions">{btn("Close", "btn--inverse btn--small")}</p></section>', 'flush')),
 ('List head', '', g(f'<div class="list-head"><h1 class="k-h">Metrics <span>12</span></h1><form onsubmit="return false">{SEARCH}</form><p>{btn("Define a metric", "btn--main btn--large btn--fit-desktop btn--wide")}</p></div>', 'flush') + g(f'<div class="list-head"><h1 class="k-h">Sources 2</h1><span></span><p>{btn("Connect a source", "btn--main btn--large btn--fit-desktop btn--wide")}</p></div>', 'flush')),
 ('List row', '', g(table(ROWS), 'flush')),
 ('Page heading', '', g(heading('What Plumb costs', '<p class="lede">You pay for each person who writes definitions. Reading a number is free.</p>'), 'tape') + g(heading('Privacy policy', '<p class="caption">Last updated August 12, 2026</p>'), 'concrete')),
 ('Panel', '', g('<aside class="panel"><h3>What you will need</h3><p>An account identifier, a user with read access, and a key or password.</p></aside>') + g('<div class="panel panel--paper"><p class="caption">The metric that was here</p><p><b>Weekly active accounts</b></p><p>Owner: Dana Reyes, Analytics.</p></div>', 'concrete')),
 ('Side list', '', g(side())),
 ('Toast', '', g('<p class="toast" role="status">Link copied</p>') + g('<p class="toast toast--strip" role="status">Weekly active accounts is saved. <a href="#toast">Open the card</a></p>', 'flush')),
]),
('Organisms', [
 ('Number card', '', g(st('asof', card()), 'tape')),
 ('Dialog', 'The same frame passes a link on and asks about a deletion.', g(SEND, 'veil') + g(DEL, 'veil')),
 ('Form', '', g(f'<form class="form" onsubmit="return false">{ban("")}<div class="k-gap"></div>{field("Name ", inp("Weekly active accounts"))}{field("Expected update ", CAD, "Readers see this beside the number.")}<p class="actions">{btn("Run again")}{btn("Save metric", "btn--main", x=" disabled")}{btn("Delete metric", "btn--danger actions__apart")}</p></form>', 'concrete')
  + g(f'<form class="form form--line" onsubmit="return false">{field("Work email ", inp("", chr(32) + "placeholder=" + chr(34) + "name@company.com" + chr(34)))}{field("Role ", sel("Analyst", "Admin"))}{btn("Send invitation", "btn--main btn--large")}</form>', 'concrete')),
 ('Listing', '', g(f'<div class="list-head"><h1 class="k-h">Metrics 0</h1><div>{SEARCH}</div><p>{btn("Define a metric", "btn--main btn--large btn--fit-desktop btn--wide")}</p></div>' + '<div class="empty k-list"><p>No metrics yet. Snowflake is connected. Define the first one: you need a name, a sentence saying what it means, and the query you already have.</p></div>', 'flush concrete')),
 ('System page', 'The link leads to an empty outline. Without a button for a reader, with one for an analyst.', g('<div class="k-frame"><iframe src="../error-404-signed-in.html" title="System page" loading="lazy"></iframe></div>', 'flush')),
 ('Hero', 'The claim beside a live card. The ground follows the card: yellow with a value, concrete without.', g('<div class="k-frame"><iframe src="../product-page.html" title="Hero of the product page" loading="lazy"></iframe></div>', 'flush')),
 ('Slips, tiles, transfer', 'Drawings of the product page. Each repeats the text beside it and is hidden from assistive technology.', g(DRAW['slips'], 'k-slips') + g(f'<div class="section"><div class="tiles"><p class="tile">{DRAW["words"]}The definition in plain words, so the number means one thing.</p><p class="tile tile--quiet">{DRAW["states"]}Its state, in words: the time the number belongs to, whether the source is down, and whether the definition changed after a link was made.</p><p class="tile tile--ink">{DRAW["owner"]}The owner and the date of the definition, so you know who to ask.</p><p class="tile">{DRAW["link"]}One permanent link per metric, which you can send instead of explaining the number again.</p></div></div>') + g(DRAW['transfer'], 'ink')),
 ('Connection', 'The line from the source to Plumb: not tested, being tested, connected, broken. The banner or the form says the same in words. When a metric is defined, the end of the line is a slot for the number the query returns.', g(''.join(DRAW[f'line {k} Snowflake'] for k in ('none', 'try', 'on', 'off')), 'tape flush') + g(''.join(DRAW[f'query {k}'] for k in ('none', 'try', 'on', 'off')), 'tape flush')),
 ('Form with a panel', 'The page form. The panel stands beside the fields where there is room and above them on a phone.', g('<div class="k-frame"><iframe src="../connect-source-error.html" title="Page form with an error" loading="lazy"></iframe></div>', 'flush') + g('<div class="k-frame"><iframe src="../define-metric-editing.html" title="Form of a saved metric" loading="lazy"></iframe></div>', 'flush')),
 ('Page section', '', g(f'<section class="section"><h2>Questions</h2>{faq(" open")}{faq()}</section>')),
]),
('Shell', [
 ('Analyst header', 'Two destinations, a route to search and the account.', g(HEADER, 'flush')),
 ('Public bar', '', g(BAR, 'flush')),
 ('Footer', 'Full for public pages, one line for an analyst, minimal for a reader.', g(FULL, 'flush') + g(APP, 'concrete') + g(MIN, 'tape')),
 ('Document shell', 'A public text page. The list of documents stands beside the sheet where there is room and is one line that scrolls on a phone.', g('<div class="k-frame"><iframe src="../privacy.html" title="Document shell" loading="lazy"></iframe></div>', 'flush')),
 ('Kept and not kept', 'A full sheet and an empty outline.', g('<div class="holds"><div><p class="caption">We keep</p><ul><li>Metric names and definitions, including the previous one, and the query behind each metric</li></ul></div><div><p class="caption">We do not keep</p><ul><li>Any copy of your data rows</li></ul></div></div>')),
 ('Settings shell', '', g('<div class="settings"><nav class="side-list" aria-label="Settings sections"><a href="#settings-shell" aria-current="page">People</a><a href="#settings-shell">Plan and seats</a></nav><section class="section"><h2>Seats</h2><p>3 of 5 seats used</p></section></div>')),
])]
slug = lambda s: re.sub(r'[^a-z]+', '-', s.lower().replace("'", '')).strip('-')
comp = lambda n, d, b: f'<article class="k-comp" id="{slug(n)}"><h3>{n}</h3>{f"<p>{d}</p>" if d else ""}{b}</article>'

def md(s): return re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', re.sub(r'`(.+?)`', r'<code>\1</code>', esc(s)))
def doc(t):
    out, L, i = [], t.split('\n'), 0
    while i < len(L):
        l = L[i]
        if l.startswith('|'):
            r = []
            while i < len(L) and L[i].startswith('|'): r.append([md(c.strip()) for c in L[i].strip('| ').split(' | ')]); i += 1
            out.append('<div class="k-scroll" tabindex="0"><table class="k-table"><thead><tr>' + ''.join(f'<th>{c}</th>' for c in r[0]) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in x) + '</tr>' for x in r[2:]) + '</tbody></table></div>'); continue
        if l.startswith('- '):
            b = []
            while i < len(L) and L[i].startswith('- '): b.append(f'<li>{md(L[i][2:])}</li>'); i += 1
            out.append('<ul>' + ''.join(b) + '</ul>'); continue
        m = re.match(r'(#+) (.*)', l)
        if m and len(m[1]) > 1: out.append(f'<h{len(m[1]) + 1}>{md(m[2])}</h{len(m[1]) + 1}>')
        elif l.strip() and not m: out.append(f'<p>{md(l)}</p>')
        i += 1
    return '\n'.join(out)

def tok(ts):
    colours = ''.join(f'<div class="k-sw"><i style="background:var({n})"></i><b>{n[8:]}</b><code>{v}</code><span>{esc(c) or "no origin recorded"}</span></div>' for n, v, c in ts if n.startswith('--color'))
    def vis(n, v):
        if n.startswith('--font'): return f'<span style="font:800 2rem/1 var({n})">18,432 accounts</span>'
        if n.startswith('--size'): return f'<span class="k-size" style="font-size:min(var({n}),6rem);font-family:var(--font-{"display" if n[7:] in ("value", "absent", "title", "head", "name") else "text"})">Aa 18</span>'
        if n.startswith('--space'): return f'<i class="k-space" style="width:var({n})"></i>'
        if n.startswith('--radius'): return f'<i class="k-box" style="border-radius:var({n})"></i>'
        return f'<i class="k-box" style="box-shadow:var({n});border-width:1px;border-color:var(--color-rule);background:var(--color-paper)"></i>'
    rest = ''.join(f'<tr><td><code>{n}</code></td><td>{vis(n, v)}</td><td><code>{esc(v)}</code></td><td>{esc(c) or "no origin recorded"}</td></tr>' for n, v, c in ts if not n.startswith('--color'))
    return f'<div class="k-sws">{colours}</div><div class="k-scroll" tabindex="0"><table class="k-table"><thead><tr><th>Variable</th><th>Look</th><th>Value</th><th>Origin</th></tr></thead><tbody>{rest}</tbody></table></div>'

HEAD = '''<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@800;900&family=Work+Sans:wght@400;500;600&display=swap">
<link rel="stylesheet" href="kit.css">'''
page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Kit of components - Plumb</title>
<meta name="robots" content="noindex">
{HEAD}
<link rel="stylesheet" href="../_nav.css">
<script src="../_panel.js"></script>
<style>
/* the showcase only; nothing here is a component */
html{{scroll-padding-top:16px}}
.k-shell{{padding:16px;max-width:1360px;margin:0 auto}}
.k-main{{min-width:0;flex:1}}.k-main>section{{margin-bottom:72px}}
.k-title{{font:900 var(--size-head)/.9 var(--font-display);margin-bottom:48px}}
.k-main h2.k-sec{{font:900 3rem/1 var(--font-display);margin-bottom:20px}}
.k-comp{{margin-bottom:40px}}.k-comp>h3{{font-size:1.25rem;line-height:1.2;margin:0 0 4px}}.k-comp>p{{margin-bottom:4px;color:var(--color-soft);max-width:62ch}}
.k-demo{{container-type:inline-size;margin-top:12px;padding:24px;background:var(--color-paper);border-radius:var(--radius-card);overflow:hidden;position:relative}}
.k-demo.flush{{padding:0}}.k-demo.k-pad{{padding-bottom:24px}}.k-demo.concrete{{outline:1px solid var(--color-rule);background:var(--color-concrete)}}.k-demo.tape{{background:var(--color-tape)}}.k-demo.ink{{background:var(--color-ink);color:var(--color-paper)}}.k-demo.veil{{background:var(--color-soft)}}
.k-row{{display:flex;flex-wrap:wrap;gap:20px;align-items:end}}.k-stack{{display:grid;gap:16px}}.k-gap{{height:24px}}
.k-lab{{display:block;font-size:var(--size-small);margin-bottom:6px}}.k-flat{{box-shadow:none}}
.k-h{{white-space:nowrap}}.k-h1{{margin:0;font:900 var(--size-head)/.9 var(--font-display);text-wrap:balance}}
.k-demo .k-dialog{{position:static;translate:none;box-shadow:none;width:auto;max-width:520px;margin:0 auto;border-radius:var(--radius-card)}}
.k-demo .list{{width:100%}}.k-demo .header__menu{{position:static}}.k-demo .card{{max-width:736px;margin:0 auto}}
.k-frame{{height:700px;overflow:hidden}}.k-frame iframe{{width:100%;height:100%;border:0}}.k-slips{{padding-block:0 40px}}
.k-list{{margin:0 max(0px,calc(50% - 600px))}}
.k-sws{{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:16px;margin-bottom:24px}}.k-sw i{{display:block;height:80px;border:1px solid var(--color-rule);border-radius:var(--radius-card);margin-bottom:8px}}.k-sw b,.k-sw code,.k-sw span{{display:block;font-size:var(--size-small)}}
.k-scroll{{overflow-x:auto;background:var(--color-paper);border-radius:var(--radius-card);margin:12px 0 24px}}.k-table{{border-collapse:collapse;width:100%;min-width:760px;font-size:var(--size-small);text-align:left}}.k-table th,.k-table td{{padding:10px 14px;border-bottom:1px solid var(--color-rule);vertical-align:top}}
.k-size{{line-height:1;white-space:nowrap}}.k-space{{display:block;height:16px;background:var(--color-ink)}}.k-box{{display:block;width:72px;height:44px;border:2px solid var(--color-ink);margin:8px}}
.k-doc h3,.k-doc h4{{font-size:1.25rem;margin:32px 0 8px}}.k-doc p,.k-doc li{{max-width:72ch}}.k-doc p{{margin-bottom:10px}}
code{{overflow-wrap:anywhere}}.k-table td:first-child code{{white-space:nowrap}}
.k-demo .source-section{{margin-top:0}}
@media(max-width:699px){{.k-demo{{padding:16px}}.k-demo.concrete,.k-demo.veil,.k-demo.tape:has(.card){{padding:16px 0}}.k-demo.concrete>:not(.form,.list-head,.empty,.footer){{margin-inline:16px}}}}
@media(min-width:1000px){{.k-shell{{padding:32px}}.k-grid{{display:grid;grid-template-columns:1fr 1fr;gap:0 24px}}}}
</style>
</head>
<body data-state="plain">
<div class="k-shell">
<main class="k-main">
<h1 class="k-title">Kit of components</h1>
{''.join(f'<section id="{slug(t)}"><h2 class="k-sec">{t}</h2>{"".join(comp(*c) for c in cs)}</section>' for t, cs in C)}
<section id="tokens"><h2 class="k-sec">Tokens</h2><h3>From stage 06</h3>{tok(old)}<h3>Added at stage 07</h3>{tok(new)}</section>
<section id="inventory" class="k-doc"><h2 class="k-sec">Inventory</h2>{doc(open('design/kit/docs/inventory.md').read())}</section>
</main>
</div>
<script>
window.DESIGN_BASE = '../';
window.NAV_SECTIONS = [{{id:'atoms',label:'Atoms'}},{{id:'molecules',label:'Molecules'}},{{id:'organisms',label:'Organisms'}},{{id:'shell',label:'Shell'}},{{id:'tokens',label:'Tokens'}},{{id:'inventory',label:'Inventory'}}];
</script>
<script src="../_nav.js"></script>
</body>
</html>
'''
open('design/kit/kit.html', 'w').write(page)
open('design/kit/shell.html', 'w').write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Frames - Plumb</title>
<meta name="robots" content="noindex">
{HEAD}
</head>
<body data-state="plain">
<!-- The frames as markup. A coloured screen copies its frame from here. -->
<!-- ANALYST -->
{HEADER}
<main class="page page--wide"></main>
{APP}
<!-- PUBLIC -->
{BAR}
<main class="page"></main>
{FULL}
<!-- READER: no header, ever -->
<main class="page"></main>
{MIN}
</body>
</html>
''')
used = {c for x in re.findall(r'class="([^"]+)"', page) for c in x.split() if not c.startswith(('k-', 'nav-'))} - {'flush', 'concrete', 'tape', 'ink', 'veil'}
undefined = sorted(c for c in used if not re.search(r'\.' + re.escape(c) + r'(?![\w-])', css))
print(sum(len(c) for _, c in C), 'blocks,', len(old), '+', len(new), 'variables, classes without a rule in the kit:', undefined or 'none')
