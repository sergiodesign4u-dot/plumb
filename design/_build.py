"""Builds the colour copies of the number card (2.1), its source section (2.7), the send dialog (2.8),
connecting a source (3.2), defining a metric (4.4), the metric registry with its search (4.1), the sources (3.1), the product page (6.1), signing in (1.1), the privacy policy (6.5), the terms (6.6), the documentation (6.4), trust and security (6.2), the 404 (7.1), our failure (7.2), maintenance (7.3), support (6.7), pricing (6.3), the plan (5.2), the cookie notice (7.4) and the people of the workspace (5.1) from the frozen wireframes. Run from the repository root: python3 design/_build.py
The copy owns the visual layer only. It takes its classes from the system (design/system/), adds data attributes
for the tape, one element, <mark>, and the drawings of DECOR, which are hidden from assistive technology."""
import collections, glob, html, os, re, hashlib, json
from _names import to_system

W, D = 'wireframes', 'design'
files = sorted(os.path.basename(f) for p in ('number-card', 'source-layer', 'send', 'product-page', 'connect-source', 'define-metric') for f in glob.glob(f'{W}/{p}*.html')) + ['metric-registry.html', 'metric-registry-empty.html', 'metric-registry-saved.html', 'metric-registry-first.html', 'metric-registry-deleted.html', 'metric-registry-states.html', 'metric-registry-unreachable.html', 'metric-registry-search.html', 'metric-registry-search-none.html', 'sources.html', 'sources-empty.html', 'sources-deleted.html', 'privacy.html', 'terms.html', 'documentation.html', 'support.html', 'support-sent.html', 'pricing.html', 'plan-and-seats.html', 'cookie-notice.html', 'trust-security.html', 'trust-security-document.html', 'maintenance.html', 'sign-in.html', 'sign-in-loading.html', 'sign-in-error.html', 'error-500.html', 'error-404.html', 'error-404-signed-in.html',
    'workspace.html', 'workspace-invitation-pending.html', 'workspace-last-admin.html', 'workspace-no-seats.html', 'sign-in-error-domain.html', 'sign-in-error-provider.html', 'sign-in-signed-out.html', 'support-workspace.html', 'support-workspace-sent.html', 'trust-security-sent.html', 'workspace-remove.html', 'workspace-remove-owner.html', 'workspace-removed.html', 'workspace-role-changed.html', 'workspace-invite-error.html']
STATE = [('down', 'Source is down'), ('down', 'answered with an error</b>'), ('empty', 'The query ran and returned nothing'), ('loading', 'wf-skeleton'), ('overdue', '<b>Later than expected</b>'), ('untimed', '<b>Queried at 2:25 PM</b>')]
FOOT = ('<footer class="wf-footer wf-footer--minimal"><span>Plumb keeps no copy of the data. Every number is queried from its source when the card is opened.</span>'
        '<span class="wf-footer__links"><a href="product-page.html">What Plumb is</a><a href="privacy.html">Privacy</a><a href="terms.html">Terms</a></span></footer>')
FULLFOOT = '''<footer class="footer footer--full"><span>Plumb keeps no copy of the data. Every number is queried from its source when the card is opened.</span><div class="footer__columns">
<details class="disclosure disclosure--column" open><summary>Product</summary><a href="#shell">What Plumb is</a><a href="#shell">Pricing</a><a href="#shell">Documentation</a></details><details class="disclosure disclosure--column" open><summary>Trust and legal</summary><a href="#shell">Trust and security</a><a href="#shell">Privacy</a><a href="#shell">Terms</a></details><details class="disclosure disclosure--column" open><summary>Support</summary><a href="#shell">Support and contact</a></details></div><span>Plumb, 2026</span></footer>'''
for label, page in {'What Plumb is': 'product-page', 'Pricing': 'pricing', 'Documentation': 'documentation', 'Trust and security': 'trust-security', 'Privacy': 'privacy', 'Terms': 'terms', 'Support and contact': 'support'}.items():
    FULLFOOT = FULLFOOT.replace(f'href="#shell">{label}<', f'href="{page}.html">{label}<')
BAR = '<header class="pp-bar"><a class="pp-bar__mark" href="product-page.html">Plumb</a><a class="wf-btn wf-btn--quiet" href="sign-in.html">Sign in</a></header>'
APPFOOT = '<footer class="wf-footer wf-footer--app"><span>Plumb</span><span>2026</span></footer>'
def head(on, v='page'):   # a page inside a section marks the section, not itself
    m = lambda k: f' aria-current="{v}"' if on == k else ''
    return ('<header class="wf-header"><a href="metric-registry.html" class="wf-header__mark"' + (m('Metrics') if v == 'page' else '') + '>Plumb</a>'
        '<nav class="wf-header__nav" aria-label="Main"><a href="metric-registry.html"' + m('Metrics') + '>Metrics</a><a href="sources.html"' + m('Sources') + '>Sources</a></nav>'
        '<a href="metric-registry.html" class="wf-header__search-route"' + (m('Metrics') if v == 'page' else '') + '>Search</a>'
        '<details class="wf-header__account"><summary>Dana R.</summary><div class="wf-header__menu"><a href="sign-in-signed-out.html">Sign out</a></div></details></header>')

# wireframe class -> kit class. Longer names first where one starts another.
KIT = {'sys__banner': 'notice', 'wf-contact': 'form form--quiet', 'wf-formrow': 'field-row', 'tp-plans': 'plans', 'tp-plan': 'panel panel--paper panel--large panel--plan', 'tp-price': 'plan__price', 'tp-faq': 'faq', 'sys__lead': 'lede', 'sys__said': 'banner', 'sys__tomb': 'panel panel--gone', 'sys': 'system', 'wf-ghost': 'list__ghost',
       'wf-doc__head': 'page-heading', 'wf-doc__date': 'caption', 'wf-doc': 'document', 'wf-rail__item': '', 'wf-rail__out': 'side-list__out', 'wf-rail': 'side-list', 'wf-prose': 'section prose',
       'wf-hold': 'holds', 'wf-mark': 'panel', 'wf-field--big': 'field--text field--definition', 'wf-field--code': 'field--text field--code', 'wf-field--bad': 'field--error', 'wf-hint--bad': 'hint--error', 'wf-fld': 'field-row',
       'wf-formacts': 'actions', 'wf-run': 'banner banner--info', 'wf-versions': 'versions', 'wf-prev': 'definition--before',
       'wf-choice__list': 'choice', 'wf-choice__item': 'choice__item', 'wf-choice': 'field-row', 'wf-form-grid__top': 'form__top', 'wf-form-grid__body': 'form__body', 'wf-form-grid': 'form__grid',
       'wf-form__actions': '', 'wf-form': 'form', 'wf-crumbs': 'crumb', 'wf-aside': 'panel', 'wf-field-row': 'field-row', 'wf-field--flagged': 'field--error', 'wf-label': 'label',
       'wf-help': 'hint', 'wf-hint': 'hint', 'wf-inline': 'hint hint--error', 'wf-pending': '', 'wf-secret': 'secret', 'wf-banner': 'banner', 'wf-steps': 'steps', 'wf-blocked': 'banner banner--blocked',
       'wf-members__reason': '', 'wf-members': 'members', 'wf-invite': 'form form--line',
       'wf-set-block': 'panel panel--paper panel--large panel--sheet', 'wf-seats': 'seats', 'wf-settings__rail': 'side-list side-list--line', 'wf-settings__item': '', 'wf-settings__panel': 'settings__body side-page__main', 'wf-settings': 'settings',
       'wf-screen': 'page', 'wf-crumb': 'crumb', 'wf-footer': 'footer', 'wf-card': 'card', 'wf-value': 'value', 'wf-skeleton': 'skeleton', 'wf-state': 'state',
       'wf-def': 'definition', 'wf-caps': 'caption', 'wf-att--ask': 'attribution--contact', 'wf-att': 'attribution', 'wf-actions': 'actions', 'wf-src': 'source-line',
       'wf-layer': 'source-section', 'wf-dialog': 'dialog', 'wf-rows': 'rows', 'wf-row': 'row', 'wf-behind': 'behind', 'wf-toast': 'toast', 'wf-muted': 'muted',
       'wf-gate__brand': 'wordmark', 'wf-gate__form': '', 'wf-gate': 'gate', 'wf-legal': 'gate__legal', 'wf-progress': 'banner',
       'wf-listing__bar': 'list-head', 'wf-listing__count': '', 'wf-list__head': '', 'wf-list__total': 'list-count', 'wf-list--ghost': '', 'wf-narrow-only': '', 'wf-nomatch__reset': 'link', 'wf-nomatch': 'empty empty--alone',
       'wf-header': 'header', 'wf-listhead__count': '', 'wf-listhead__search': '', 'wf-listhead__action': '', 'wf-listhead': 'list-head', 'wf-list': 'list', 'wf-field': 'field', 'wf-tail': 'list-count',
       'pp-page': 'page--bands', 'pp-bar__mark': 'wordmark', 'pp-bar': 'bar', 'pp-hero': 'hero', 'pp-lede': 'lede', 'pp-strip': 'hero__strip',
       'tp-lede': 'lede', 'tp-sec': 'section', 'tp-table': 'compare', 'tp-lab': 'caption', 'tp-badges': 'standing', 'tp-badge--not': 'standing__item--not', 'tp-badge': 'standing__item', 'tp-links': 'band__links', 'tp-ul': 'band__list',
       'pp-sect': 'section', 'pp-four': 'tiles', 'pp-faq': 'faq'}

def kit_class(c):
    if c == 'tp-box' or not c.startswith(('wf-', 'pp-', 'tp-', 'sys')): return c
    for a, b in KIT.items():
        if c == a or c.startswith((a + '--', a + '__')): return b + c[len(a):]
    raise SystemExit(f'no kit class for {c}')

# the container of a button sets its size and ground, its wireframe rank sets the emphasis
PLACE = {'wf-contact': 'btn--row', 'sys__banner': 'btn--snug', 'sys': 'btn--large', 'wf-gate': 'btn--large', 'wf-invite': 'btn--large', 'tp-box': 'btn--row', 'tp-sec': '', 'wf-members': 'btn--small', 'wf-card': 'btn--wide', 'wf-def': 'btn--small', 'wf-src': 'btn--wide', 'wf-layer': 'btn--inverse btn--small', 'wf-dialog': 'btn--snug', 'wf-listhead': 'btn--large', 'wf-listing__bar': 'btn--large', 'pp-strip': 'btn--large', 'pp-bar': 'btn--small',
         'wf-secret': 'btn--small', 'wf-form__actions': 'btn--row', 'wf-formacts': 'btn--row', 'wf-form': '', 'wf-screen': ''}
VOID = {'input', 'br', 'img', 'hr', 'meta', 'link'}

def to_kit(m):
    stack = []
    def tag(x):
        end, name, attrs = x[1], x[2], x[3]
        if end:
            while stack.pop()[0] != name: pass
            return x[0]
        c = re.search(r'class="([^"]+)"', attrs)
        names = c[1].split() if c else []
        if name not in VOID: stack.append((name, names))
        if not c: return x[0]
        if 'wf-btn' in names:
            place = next(k for _, ks in reversed(stack[:-1]) for k in ks if k in PLACE)
            out = ['btn', ('btn--danger' if 'wf-btn--quiet' in names else 'btn--danger-main') if 'wf-btn--danger' in names else '' if 'wf-btn--quiet' in names else 'btn--main', PLACE[place], 'btn--wide' if 'wf-btn--full' in names else '']
        else: out = map(kit_class, names)
        out = ' '.join(filter(None, out))
        return x[0].replace(c[0], f'class="{out}"') if out else x[0].replace(' ' + c[0], '')
    return re.sub(r'<(/?)([a-z][a-z0-9]*)([^>]*)>', tag, m)

# Drawings of the approved tape direction. They repeat the text beside them, so they are aria-hidden.
def art(c, inner, tag='span'): return f'<{tag} class="{c}" aria-hidden="true">{inner}</{tag}>'
DECOR = {
 'bob': '<svg class="bob" viewBox="0 0 90 470" aria-hidden="true"><path class="bob__string" d="M45-900V300"/><path class="bob__body" d="M36 296h18v16h14v50l18 0-41 104L4 362l18-30v-20h14z"/><path class="bob__light" d="M30 336h9l-8 26 12 82L14 362z"/><path class="bob__ring" d="M4 362h82"/></svg>',
 'slips': art('slips', '<span><b>18,432</b>Distinct accounts with at least one session in the last 7 days</span><span><b>21,960</b>Distinct users with at least one session in the last 7 days</span>', 'div'),
 'gate': '<svg class="bob bob--gate" viewBox="0 0 90 470" aria-hidden="true"><path class="bob__string" d="M45-900V300"/><path class="bob__body" d="M36 296h18v16h14v50l18 0-41 104L4 362l18-30v-20h14z"/><path class="bob__light" d="M30 336h9l-8 26 12 82L14 362z"/><path class="bob__ring" d="M4 362h82"/></svg>',
 'words': art('tile__art tile__words', '<span>Distinct <mark>accounts</mark> with at least one session in the last 7 days<mark>, counted on the account, not the user</mark></span>'),
 'states': art('tile__art', '<span class="tile__state">Data as of 2:05 PM, 20 minutes ago</span><span class="tile__state" data-kind="down">Source is down</span><span class="tile__state" data-kind="changed">The definition changed after this link was made</span>'),
 'owner': art('tile__art', '<span class="tile__owner" data-initials="DR"><span><b>Dana Reyes</b>Defined on August 3</span></span>'),
 'link': art('tile__art', '<span class="tile__link">plumb.app/m/8f2c41</span>'),
 'crowd': art('crowd', '<div class="crowd__seats"><b>Needs a seat</b></div><div class="crowd__readers"><b>Readers</b></div>', 'div'),
 'reply': art('connection', '<b>You</b><i></i><b>A person</b>', 'div').replace(' aria', ' data-line="on" aria'),
 'transfer': art('transfer', '<div class="transfer__rows"><b>Your source</b></div><div class="transfer__way"></div><div class="transfer__words"><b>Plumb</b>Definitions<br>Owners<br>Connection settings</div>', 'div')}
for look in ('none', 'try', 'on', 'off'):   # the line from the source to Plumb: not tested, being tested, answers, does not answer
    for source in ('Snowflake', 'BigQuery', 'Postgres'): DECOR[f'line {look} {source}'] = art('connection', f'<b>{source}</b><i></i><b>Plumb</b>', 'div').replace(' aria', f' data-line="{look}" aria')

    DECOR[f'query {look}'] = art('connection', '<b>Snowflake</b><i></i><b class="connection__value">' + ('<span class="value--came">18,432</span><span>Queried 2:25&nbsp;PM</span>' if look == 'on' else '<span class="skeleton"></span>') + '</b>', 'div').replace(' aria', f' data-line="{look}" aria', 1)
DECOR['query empty'] = art('connection connection--empty', '<b>Snowflake</b><i></i><b class="connection__value"><span>Queried 2:25&nbsp;PM</span></b>', 'div').replace(' aria', ' data-line="on" aria', 1)   # the source answered, and there is no value to show
# after the critique of 2026-12-24: the message names the metric and leads to its card, where Send is
SAVED = ('<p class="toast" role="status">Metric saved</p>', '<p class="toast toast--strip" role="status">Weekly active accounts is saved. <a href="number-card-analyst.html">Open the card</a></p>')
DECOR['lost'] = art('connection connection--plain connection--lost', '<b>plumb.app/m/8f2c41</b><i></i><b></b>', 'div').replace(' aria', ' data-line="off" aria')

# Words and routes the owner changed after wireframes/ was frozen: the audit of 2026-12-24. The words live in voice/docs/microcopy.md.
# They are applied to the wireframe text itself, so the check of differences below compares everything else.
SHOWN = '<b>Cards already sent will show that this definition changed.</b>'
IF_SAVED = '<b>If you save, cards already sent will show that this definition changed.</b> Your name and the date will appear on them.'   # the owner, 2026-12-29
BOTH = ' Anyone who opens a link made before this change will see both the new definition and the previous one.'   # not true of a link older than the previous definition; out by the owner, 2026-12-27
NEEDS = 'An account identifier, a user with read access, and a key or password.'
CADENCE = 'Choose how often this source actually updates.'
AGAIN = 'The number is queried again when the card is opened, so it can differ from this one.'
PREVIOUS = '''<div class="wf-prev"%s>
              <p class="wf-caps">Definition before August 3</p>
              <p>Distinct users with at least one session in the last 7 days.</p>
            </div>'''
EDIT = ' data-wf-when="edit" hidden'
SOURCE_USED = '<p class="wf-banner wf-banner--info"' + EDIT + '>\n        <b>8 metrics read from this source.</b> They keep using the current details until you save new ones.\n      </p>\n\n      '
SOURCE_KEPT = ('\n      <div class="wf-blocked" id="source-in-use"' + EDIT + '>\n        <p><b>This source cannot be deleted.</b></p>\n        <p>8 metrics read from it. Delete them or move them to another source first.</p>\n      </div>'
               '\n      <p class="wf-actions"' + EDIT + '><button class="wf-btn wf-btn--quiet wf-btn--danger" type="button" disabled aria-describedby="source-in-use">Delete source</button></p>')
slug = lambda n: n.lower().replace(' ', '-')
SEAT = 'A person who can sign in to your workspace, or who is invited to it. A name on a metric does not take a seat.'
NEW_ACCOUNTS = '''<tr>
              <td class="wf-list__name">
                <a href="number-card-overdue.html?ctx=analyst">New accounts</a>
                <span class="wf-list__frag">Accounts created in the <mark>last 7 days</mark>, without test accounts.</span>
              </td>
              <td class="wf-list__state">As of 9:05 AM, 5 hours ago. Later than expected. Queried at 2:25 PM</td>
              <td class="wf-list__owner">Dana Reyes</td>
            </tr>'''
METRICS = {}   # the other eleven metrics, from the table in microcopy.md. Written into _metrics.js for the pages that take the metric from their address
for n, number, text, owner, source, table in re.findall(r'(?m)^\| ([^|]+) \| ([^|]+) \| ([^|]+) \| (Dana Reyes|Priya Raman) \| (Snowflake|BigQuery) \| (\w+) \|$', open('voice/docs/microcopy.md').read()):
    METRICS[n] = dict(name=n, number=number.split(', not shown')[0], down='not shown' in number, definition=text, owner=owner, source=source, table=table, link=hashlib.sha1(n.encode()).hexdigest()[:6])
assert len(METRICS) == 11, len(METRICS)
OWNS = {n: sum(m['owner'] == n for m in METRICS.values()) + (n == 'Dana Reyes') for n in ('Dana Reyes', 'Priya Raman')}; assert OWNS['Priya Raman'] == 7   # the twelfth metric is Dana's
def edits(name, t):
    has = lambda a: a in t
    def sub(a, b, n=1):
        nonlocal t
        assert t.count(a) == n, (name, a, t.count(a)); t = t.replace(a, b)
    for a in ('Dana Reyes changed it last on August 3', 'its data has not been updated since 9:05 AM'): t = t.replace(a + '</span>', a + '.</span>')   # a whole sentence ends with a full stop, 2026-12-30
    if name.startswith('send'):
        if has('It does not show the value.'): sub('It does not show the value.', 'It does not show the value. ' + AGAIN)
        if has('changed it on August 3'): t = re.sub(r'(<p class="wf-muted">The link preview shows.*?)</p>', r'\1 The recipient will not see this change notice.</p>', t)
        if 'clipboard' in name:
            sub('href="send-copied.html">Share', 'href="send-clipboard-unavailable.html">Share')
            sub('<p class="wf-dialog__link">', '<p class="wf-dialog__link" role="textbox" aria-readonly="true" aria-labelledby="send-title" tabindex="0">')   # node 2.8: the link is selected and the keyboard reaches it
    if has('changed it on August 3</span>') and '18,432' in t: sub('changed it on August 3</span>', 'changed it on August 3.</span>' + ('' if has('<b>Later than expected</b>') else '\n          <span>The number above uses the new definition.</span>'))   # two strips push the owner off the first screen. The owner, 2026-12-30
    t = t.replace('changed it on August 3</span>', 'changed it on August 3.</span>')
    if name == 'number-card-source-changed.html': sub('\n          <span>The number above uses the new definition.</span>', '')   # "Now" says it
    if not name.startswith('support'): t = re.sub(r'(<strong>)?\b((?:support|security)@plumb\.app)(</strong>)?', r'\1<a href="mailto:\2">\2</a>\3', t)   # an address is a link everywhere
    if name.startswith('source-layer') and 'bare-url' not in name:   # the card above says the definition and its owner. On a bare address the row says something else and stays. The owner, 2026-12-29
        t, k = re.subn(r'\n\s*<div class="wf-row"><dt>The definition it ran against</dt>.*?</div>', '', t); assert k == 1, name
    if name in ('source-layer.html', 'source-layer-source-down.html', 'source-layer-untimed.html'):   # the analyst keeps Edit metric when the section opens
        t = edit_line(t)
    if name.startswith(('number-card', 'source-layer')) and has('<b>Source is down</b>') and not has('Check the source'):   # node 2.4: an analyst has a step, a reader does not
        t, k = re.subn(r'(<span>Last successful run: [^<]*</span>)', r'\1\n          <a href="connect-source-existing-down.html" data-wf-when="analyst" hidden>Check the source</a>', t, count=1); assert k == 1, name
    if name == 'product-page-card-down.html': sub('href="number-card.html">Open an example card', 'href="number-card-source-down.html">Open an example card', 2)
    if name == 'number-card-loading.html': sub('class="wf-skeleton" aria-label', 'class="wf-skeleton" role="img" aria-label')
    if name == 'connect-source-error.html': sub('>Check this first. Plumb never shows', '>Snowflake refused the sign-in. Check this first. Plumb never shows')   # the banner may stand above the screen: the control names the reason too
    if name == 'connect-source-error-bigquery.html':   # the source that is down was not reached: a refusal is an answer, node 0.4. The owner, 2026-12-31
        sub('<b>BigQuery refused the sign-in.</b>', '<b>Plumb could not reach BigQuery.</b>')
        sub('Plumb reached BigQuery, so your network is not the cause. Check the service account and its key, then test the connection again.', 'Ask your network admin to allow 52.9.0.0/24, then test again.')
        sub('<div class="wf-secret wf-field--flagged" aria-describedby="key-msg">', '<div class="wf-secret">')
        t, k = re.subn(r'\s*<p class="wf-inline" id="key-msg">.*?</p>', '', t); assert k == 1
    if name.startswith('connect-source') and has(NEEDS): sub(NEEDS, NEEDS + ' In Snowflake, set a default warehouse and a default role for this user.')   # the form does not ask for them, node 3.2. The owner, 2026-12-31
    if name.startswith('connect-source'):
        sub(CADENCE, CADENCE + ' Cards say "Later than expected" when data is more than twice this old.')
        sub('Choose a name your team will recognize.', 'Readers see this name in the source section. Choose one your team will recognize.')
        sub('id="user" name="user"', 'id="user" name="user" autocomplete="off"')
        if name == 'connect-source-testing.html': sub('<button class="wf-btn wf-btn--quiet" type="button" disabled>Test the connection</button>', '<a class="wf-btn wf-btn--quiet" href="connect-source-stopped.html">Stop the test</a>')   # stage 12: a test that runs can be stopped
        if name == 'connect-source-existing-down.html': t = t.replace('connect-source-testing.html', 'connect-source-testing-bigquery.html')
        if name.endswith(('existing.html', 'existing-down.html', 'unused.html', 'delete.html')):
            if has('If you change these details'): sub('If you change these details, they show no value until the connection test passes.', 'They keep using the current details until you save new ones.')
            t = re.sub(r'(\n\s*<p class="wf-(?:form__)?actions[^"]*">\s*<a[^>]*>Test the connection)', r'\n      <p class="wf-hint" id="save-note">Test the connection once to save this source.</p>\1', t, count=1)
        t, k = re.subn(r'(<(?:input|select)[^>]*id="(?:user|key|account|host|port|database|name|cadence)")(?![^>]*required)', r'\1 required', t); assert k >= 5, (name, k)   # node 3.2: a reader sees the name
        t = t.replace('<p class="wf-hint">Test the connection once', '<p class="wf-hint" id="save-note">Test the connection once').replace('<p class="wf-muted">You can save the source after', '<p class="wf-muted" id="save-note">You can save the source after')
        t = t.replace(' You can save the source after the test passes.</p>', ' <span id="save-note">You can save the source after the test passes.</span></p>') if 'id="save-note"' not in t else t
    if name.startswith('define-metric') and not has('select plan'):   # the card of this metric says how old its number is, so its query returns the time. The owner, 2026-12-31
        t, k = re.subn(r'select count\(distinct account_id\) from', 'select count(distinct account_id), max(ts) from', t); assert k == 1, name
    if name.startswith('define-metric'):
        if name == 'define-metric-delete.html': sub('its name, its owner and the date you deleted it', 'its name, its owner, your name and the date you deleted it')
        if 'delete' in name: sub('href="metric-registry.html">Delete metric', 'href="metric-registry-deleted.html">Delete metric')
        if 'delete' in name: sub('href="define-metric-editing.html">Cancel', 'href="define-metric-editing.html" data-wf-back>Cancel')   # back to the form with what was typed in it
        t, k = re.subn(r'(<(?:input|select|textarea)[^>]*id="f-(?:name|owner|source|query)")(?![^>]*required)', r'\1 required', t); assert k == 4, (name, k)   # node 4.4: all but the contact
        if name == 'define-metric-running.html': sub('Run the query once to save this metric.', 'You can save this metric after the query runs.')
        if name == 'define-metric-running.html': sub('<button class="wf-btn wf-btn--quiet" type="button" disabled>Running</button>', '<a class="wf-btn wf-btn--quiet" href="define-metric-stopped.html">Stop the query</a>')   # stage 12: a query that runs can be stopped
        if not has('finance-prod'): sub('<option selected>Snowflake, ANALYTICS.PROD</option>', '<option selected>Snowflake, ANALYTICS.PROD</option>\n            <option>BigQuery, finance-prod</option>')   # both sources of the workspace
        t, k = re.subn(r'(id="f-query".*?</textarea>(?:\s*<p class="wf-hint wf-hint--bad".*?</p>)?)', r'\1\n          <p class="wf-hint">To show how old the number is, return the time of its data as a second column. Without it, cards say only when the number was queried.</p>', t, count=1, flags=re.S); assert k == 1, name
        form = '<div class="wf-formacts">'
        sub(form, '<p class="wf-hint">Anyone with the link can open the card. They do not need an account.</p>\n        ' + form)
        t = re.sub(r'<p class="wf-hint">(Run the query once|You can save this metric)', r'<p class="wf-hint" id="save-note">\1', t)
        note = '<p class="wf-hint">A new query counts as a new definition. If you change it, run it once before you save.</p>'
        saved = name.startswith(('define-metric-editing', 'define-metric-delete'))
        if saved: t = re.sub(r'(id="f-query".*?</textarea>)', r'\1\n          ' + note, t, count=1, flags=re.S)
        elif name != 'define-metric.html':   # the consequence stays through a run started from an existing metric
            t = re.sub(r'(<form class="wf-form")', '<p class="wf-banner wf-banner--info" data-wf-when="edit" hidden>\n        ' + IF_SAVED + r'\n      </p>\n      \1', t, count=1)
        if saved:
            if has(SHOWN): sub(SHOWN, IF_SAVED); sub(BOTH, '')
        elif name != 'define-metric.html':   # and so does the previous definition, node 4.7
            t, k = re.subn(r'(<textarea class="wf-field wf-field--big".*?</textarea>)', lambda x: '<div class="wf-versions">' + x[1] + PREVIOUS % EDIT + '</div>', t, count=1, flags=re.S); assert k == 1
        # a deletion is not a step of the form: it stands under the sheet, as for a source. The owner, 2026-12-28
        t, k = re.subn(r'\s*<span class="wf-formacts__gap"></span>(?:\s*<a[^>]*wf-btn--danger[^>]*>Delete metric</a>)?', '', t); assert k == 1, name
        if name != 'define-metric.html': sub('</form>', '</form>\n      <p class="wf-actions"' + ('' if saved else EDIT) + '><a class="wf-btn wf-btn--quiet wf-btn--danger" href="define-metric-delete.html">Delete metric</a></p>')
        if 'wf-versions' in t:   # the hint belongs to the new definition, so it stands under it and not under the previous one. The owner, 2026-12-27
            hint = '<p class="wf-hint">This is what the reader sees. Write it for somebody who did not build it.</p>'
            t, k = re.subn(r'\n\s*' + re.escape(hint), '', t); assert k == 1, name
            t, k = re.subn(r'(<div class="wf-versions">)(\s*)(<textarea.*?</textarea>)', lambda x: x[1] + x[2] + '<div>' + x[3] + hint + '</div>', t, flags=re.S); assert k == 1, name
    if name.startswith(('connect-source-testing', 'connect-source-connected', 'connect-source-error', 'connect-source-stopped', 'connect-source-replacing')):   # an edit keeps the facts of the source, node 3.4
        count, saved = ('4 metrics', 'BigQuery, finance-prod') if 'bigquery' in name else ('8 metrics', 'Snowflake, ANALYTICS.PROD')
        t = t.replace('<form class="wf-form"', SOURCE_USED.replace('8 metrics', count) + '<form class="wf-form"', 1).replace('</form>', '</form>' + SOURCE_KEPT.replace('8 metrics', count), 1)
        t, k = re.subn(r'(id="name"(?: required)? name="name" type="text" value="")', rf'\1 data-wf-edit-value="{saved}"', t); assert k or f'value="{saved}"' in t, name
    if name.startswith('source-layer'):
        t = re.sub(r'(<dt>Queried at</dt>\s*<dd>2:25 PM),', r'\1 ET,', t)
        if not re.search('No value can be shown|returned nothing', t): t = t.replace('<dt>Last successful run</dt>', '<dt>Data as of</dt>')   # voice.md, D6: "Last successful run" only when there is no number now
    if name.startswith('workspace'):   # stage 12: the controls of a row name their person, and "Remove" asks first
        def person(x):
            who, q = x[1], slug(x[1]); page = 'workspace-remove-owner.html' if who in OWNS else 'workspace-remove.html'
            b = x[0].replace('aria-label="Role"', f'aria-label="Role of {who}"')
            b = b.replace('<button class="wf-btn wf-btn--quiet" type="button">Remove</button>', f'<a class="wf-btn wf-btn--quiet" href="{page}?person={q}" aria-label="Remove {who}">Remove</a>')
            b = re.sub(r'(<button[^>]*)>Remove<', rf'\1 aria-label="Remove {who}">Remove<', b)
            return re.sub(r'(<a[^>]*)>Cancel<', rf'\1 aria-label="Cancel the invitation for {who}">Cancel<', b)
        t = re.sub(r'<td class="wf-members__person">([^<]+)</td>.*?</tr>', person, t, flags=re.S)
        t, k = re.subn(r'(<form class="wf-invite")', r'\1 novalidate', t); assert k == 1   # the words of the error are ours, _people.js
        t, k = re.subn(r'(type="email" name="email")', r'\1 aria-label="Work email"', t); assert k == 1   # the reason of an error stands in the label too and is not a part of the name
        if 'dialog' in t: sub('href="workspace.html">Cancel</a>\n        </p>', 'href="workspace.html" data-wf-back>Cancel</a>\n        </p>')
        if name != 'workspace-no-seats.html':   # an invitation takes a seat: said before the action, node 5.1
            n = re.search(r'(\d of 5 seats used)</p>', t)[1]
            sub('</form>', f'</form>\n            <p class="wf-hint">An invitation holds a seat until it is accepted. <span>{n}.</span></p>')
            t = re.sub(r'\s*<p class="wf-muted">An invitation holds a seat until it is accepted.</p>', '', t)
        else: t, k = re.subn(r'\s*<p class="wf-muted">An invitation holds a seat until it is accepted.</p>', '', t); assert k == 1   # the sentence above says it, 2026-12-30
        if name == 'workspace-invitation-pending.html': sub('      <nav class="wf-crumb"', '      <p class="wf-toast" role="status">Invitation sent to sam@northwind.com.</p>\n\n      <nav class="wf-crumb"')
    if name in ('product-page-analyst.html', 'product-page-no-workspace.html'): sub('href="product-page.html">Plumb', f'href="{name}">Plumb')   # still signed in
    if name.startswith(('connect-source', 'define-metric')) and 'id="save-note"' in t:   # the reason stands in the row of the button, rule of use 7
        note = re.search(r'\s*<(p|span)[^>]*id="save-note"[^>]*>(.*?)</\1>', t, re.S)
        t = t.replace(note[0], '', 1)
        t, k = re.subn(r'(<(?:p|div) class="wf-(?:actions wf-form__actions|formacts)">)', lambda x: x[1] + '\n          <span class="wf-hint actions__why" id="save-note">' + note[2] + '</span>', t, count=1); assert k == 1, name
    if name.startswith(('connect-source', 'define-metric')) and 'id="save-note"' in t:
        t = re.sub(r'type="submit" disabled>Save', 'type="submit" aria-describedby="save-note" disabled>Save', t)
    if name in ('define-metric-editing.html', 'define-metric-delete.html', 'define-metric-ran.html', 'define-metric-ran-empty.html', 'define-metric-offline.html', 'define-metric-editing-failed.html') or name.startswith('connect-source-connected'):   # Save is open and closes when what was tried changes, _ctx.js. The words are those of the closed one
        why = 'Test the connection once to save this source.' if name[0] == 'c' else 'Run the query once to save this metric.'
        t, k = re.subn(r'(<(?:p|div) class="wf-(?:actions wf-form__actions|formacts)">)', lambda x: x[1] + '\n          <span class="wf-hint actions__why" id="save-note" hidden>' + why + '</span>', t, count=1); assert k == 1 and t.count('id="save-note"') == 1, name
    if name.startswith('sign-in'):   # the owner, 2026-12-29: a person who agrees to the terms can open them
        sub('agree to the Terms of service,', 'agree to the <a href="terms.html">Terms of service</a>,')
        sub('type="email"\n', 'type="email" required\n')
        if 'loading' in name:   # the message stands above the field, rule of use 8. The owner, 2026-12-26
            say = re.search(r'\s*<div class="wf-progress".*?</div>', t, re.S)[0]
            t = t.replace(say, '', 1); sub('</h1>', '</h1>' + say)
    if name.startswith('metric-registry'):   # each row opens its own card: one page takes the metric from its address, _metrics.js. The owner, 2026-12-29
        t = t.replace('Later than expected</td>', 'Later than expected. Queried at 2:25 PM</td>')   # late at the last query, not at the moment of reading. The owner, 2026-12-27
        t = re.sub(r'href="(number-card[\w-]*\.html)(\?ctx=analyst)?">([^<]+)</a>', lambda x: x[0] if x[3] not in METRICS else f'href="{x[1]}{x[2] + "&amp;" if x[2] else "?"}metric={slug(x[3])}">{x[3]}</a>', t)
        def opens(x):   # a row opens the card in the state it names
            b = x[0]
            if 'Definition changed August 3' in b: b = b.replace('number-card-analyst.html', 'number-card-analyst-changed.html')
            if '>Queried at' in b: b = re.sub(r'number-card-analyst\.html(\?)?', lambda y: 'number-card-untimed.html?ctx=analyst' + ('&amp;' if y[1] else ''), b)
            return b
        t = re.sub(r'<tr[^>]*>(?:(?!</tr>).)*</tr>', opens, t, flags=re.S)
        if name == 'metric-registry-empty.html': sub('Define the first one:', '<a href="define-metric.html">Define the first one</a>:')
    if name == 'metric-registry-search.html':   # the words are found as they are typed, node 4.3. The owner, 2026-12-30
        sub('value="seven day"', 'value="last 7 days"'); sub('in the last <mark>7 days</mark>', 'in the <mark>last 7 days</mark>')
        t, k = re.subn(r'<tr>\s*<td class="wf-list__name"><a[^>]*>Seven day retention</a></td>.*?</tr>', lambda x: NEW_ACCOUNTS, t, flags=re.S); assert k == 1
    if name == 'metric-registry-search.html':   # the case with no match has a page of its own since stage 12, so the two lists lose the frame that switched them
        t, k = re.subn(r'<section id="wf-nomatch">.*?</section>', '', t, flags=re.S); assert k == 1
        t, k = re.subn(r'<section id="wf-matches">(.*?)</section>', r'\1', t, flags=re.S); assert k == 1
    if name == 'sources.html':   # voice.md, D6: a source has no time of data of its own. The heading is that of the registry
        sub('As of 2:05 PM', 'Last successful run: 2:05 PM')
        sub('Name, sorted A to Z', 'Name <span aria-hidden="true">&darr;</span>')
    if name == 'sources-empty.html':   # the names of the columns stay over an empty list on a phone, as in the registry. The owner, 2026-12-28
        t, k = re.subn(r'<tr>(\s*)<td class="wf-empty" colspan="3">', r'<tr class="wf-ghost" aria-hidden="true"><td>Name</td><td>Last known state</td><td>Metrics on it</td></tr>\1<tr class="wf-list__empty">\1<td colspan="3">', t); assert k == 1
    if name.startswith('trust-security'):   # the same facts as on Privacy, in the words of microcopy.md
        sub('and the query behind each metric</td>', 'and the query behind each</td>')
        sub('The owner and date of each definition, and a contact', 'The owner and date of each definition, who saved it, who changed the owner and when, and a contact')
        sub('its name, owner and the date</td>', 'its name, its owner, who deleted it and the date</td>')
        sub('and the time of the last successful run</td>', 'and the times of the last successful run and of its data</td>')
        sub('who sign in, and how often a metric is opened, without who opened it</td>', 'who sign in, the email and role of people who are invited, and what you send us in a form. How often a metric is opened, the state it showed and how often its source was opened, without who opened it</td>')
        sub('We keep only the time of the last successful run for each metric, and the next one replaces it', 'We keep only two times for each metric, the last successful run and the time of its data, and the next ones replace them')
        if 'document' in name:
            sub('action="#documents"', 'action="trust-security-sent.html#documents"')
            t, k = re.subn(r'(<input class="wf-field" type="(?:text|email)")', r'\1 required', t); assert k == 3
    if name == 'trust-security.html' or name.startswith('trust-security-'): sub('One anonymous counter per metric names nobody and is never shown in the product', 'The counts name nobody and are never shown in the product')   # there are three. The owner, 2026-12-30
    if name == 'support-workspace-sent.html': sub('<h2>Ask for a workspace</h2>', '<h2>Request sent</h2>')   # the call is answered. The owner, 2026-12-31
    if name == 'trust-security-sent.html': sub('>Request a document under NDA<', '>Request sent<')
    if name == 'sign-in-error.html': sub('Your email address was not the problem.', 'Your email address is not the cause.')
    if name == 'pricing.html':   # a seat is a person with access or an invitation. The owner, 2026-12-30
        sub('A seat is for somebody who connects a source, defines a metric or owns one.', SEAT.replace('A person', 'A seat is for a person', 1))
        sub('A person who connects a source, defines a metric or owns one.', SEAT); sub('Own a metric', 'Choose who owns a metric')
        sub('You pay for each person who writes definitions.', 'You pay for each person in your workspace.'); sub('Invite another analyst to the workspace', 'Invite people to the workspace, as an Admin')
        t, k = re.subn(r'\s*<p class="[^"]*">(?:Everything in the first column is free\.|Never charged for)</p>', '', t); assert k == 2, k
    if name.startswith('plan-and-seats'):   # the sheet above says the same
        t, k = re.subn(r'\s*<section class="wf-set-block">\s*<h2 class="wf-caps">Price and invoicing</h2>.*?</section>', '', t, flags=re.S); assert k == 1
    if name == 'pricing.html':   # microcopy.md, the owner, 2026-12-28 and 2026-12-29: in the MVP the first workspace is made on request, and people agree to the terms on sign-in
        sub('href="sign-in.html">Sign in to start a workspace', 'href="support-workspace.html#ask">Ask for a workspace')
        t, k = re.subn(r'You sign in through your identity provider\..*?What we keep is in the (<a[^>]*>Privacy policy</a>)', r'What we keep is in the \1', t, flags=re.S); assert k == 1
    if name.startswith('support'):
        t = re.sub(r'\b((?:support|security)@plumb\.app)', r'<a href="mailto:\1">\1</a>', t)
        if name in ('support.html', 'support-workspace.html'): t, k = re.subn(r'(<(?:input|textarea) class="wf-field")', r'\1 required', t); assert k == 2 + ('workspace' in name)
    if name == 'maintenance.html': sub('3:00 AM UTC</h1>', '3:00&nbsp;AM&nbsp;UTC</h1>')
    if name == 'documentation.html':   # microcopy.md, the owner, 2026-12-27 and 2026-12-30
        sub('A number with nothing wrong shows its age.', 'A number with nothing wrong shows its age, or when it was queried.')
        t, k = re.subn(r'(<div class="wf-row">\s*<dt>)Later than expected(</dt>\s*<dd>).*?(</dd>\s*</div>)', lambda x: f'{x[1]}Queried at{x[2]}The query returned a value and no time of its data. The card says when the number was queried and not how old it is.{x[3]}\n              {x[0]}', t, flags=re.S); assert k == 1
        sub('The source could not be reached when you opened the card.', 'The source could not be reached when you opened the card. If it answered but the query no longer runs, the card says that it answered with an error.')
        sub('When the source is down and the definition changed, the source comes first.', 'When the source is down and the definition changed, the source comes first. When the data is later than expected and the definition changed, the lateness comes first.')
        sub('When the definition changes, a link made before the change shows what the definition said before.', 'When the definition changes, the card says so to anyone with an earlier link.')
        sub('The card says how old it is and when to expect the next one: Data as of', 'The card says how old the number is when the query returns the time of its data: Data as of')
        sub('You see the current value, the current definition and the one before it.', 'You see the current value and the current definition. If your link was made with the previous definition, you see that one too.')
    if name in ('privacy.html', 'trust-security.html') or name.startswith('trust-security-'): sub('The name and work email of people', 'The name, work email and role of people')   # the owner, 2026-12-31
    if name == 'privacy.html':
        sub('about the people who read a number?</h2>', 'about people?</h2>')   # the answer names four groups. The owner, 2026-12-31
        sub('and the query behind each metric</li>', 'and the query behind each</li>')
        sub('<li>The owner and date of each definition, and a contact', '<li>The owner and date of each definition, who saved it, who changed the owner and when, and a contact')   # the owner, 2026-12-29: the card names who changed it
        sub('its name, owner and the date</li>', 'its name, its owner, who deleted it and the date</li>')
        sub('We count how often a metric is opened, without who opened it.', 'We count how often a metric is opened, the state it showed and how often its source was opened, without who opened it.')   # the owner, 2026-12-26
        sub('For people who sign in, we keep their name and work email.', 'For people who sign in, we keep their name, work email and role. For people who are invited, we keep the email address the invitation went to and the role. If you send us a form, we keep what you wrote in it.')
        sub('and the time of the last successful run</li>', 'and the times of the last successful run and of its data</li>')
        sub('who sign in, and how often a metric is opened, without who opened it</li>', 'who sign in, the email and role of people who are invited, and what you send us in a form. How often a metric is opened, the state it showed and how often its source was opened, without who opened it</li>')
        sub('We keep only the time of the last successful run for each metric, and the next one replaces it', 'We keep only two times for each metric, the last successful run and the time of its data, and the next ones replace them')
    if name == 'sign-in-signed-out.html': t = re.sub(r'(<input class="wf-field" id="wf-email")', r'\1 placeholder="you@company.com"', t)   # as on the first page of signing in
    return t

def edit_line(t):   # the same line as on the other cards, after the definition
    a = '<p class="wf-actions" data-wf-when="analyst" hidden><a class="wf-btn wf-btn--quiet" href="define-metric-editing.html">Edit metric</a></p>'
    n, k = re.subn(r'(<div class="wf-def">.*?)(\n\s*</div>)', lambda x: x[1] + '\n          ' + a + x[2], t, count=1, flags=re.S)
    assert k == 1; return n

def sheet(m):
    m = m.replace('class="banner banner--info" data-wf-when="edit"', 'class="banner banner--sheet banner--info" data-wf-when="edit"')
    return re.sub(r'(<main[^>]*>.*?<(?:div|p) class="banner)(?= |")(?! banner--sheet)', r'\1 banner--sheet', m, count=1, flags=re.S) if re.search(r'\n      <(?:div|p) class="banner', m) else m

def define(name, m):   # the slot at the end of the line waits for the number the query returns; a saved metric runs nothing yet
    look = {'define-metric': 'none', 'define-metric-running': 'try', 'define-metric-ran': 'on', 'define-metric-offline': 'on', 'define-metric-ran-empty': 'empty', 'define-metric-error': 'empty', 'define-metric-error-source': 'off', 'define-metric-error-values': 'empty', 'define-metric-stopped': 'none'}.get(name[:-5])
    if look: m = one(m, '</h1>', '</h1>' + DECOR[f'query {look}'])
    if 'Definition before August 3' in m: m = one(m, '<p>Distinct users with', '<p>Distinct <mark>users</mark> with')
    return sheet(one(m, '<main class="page">', '<main class="page page--wide page--form page--column">').replace('<label for=', '<label class="label" for='))

def connect(name, m):
    kind = re.sub(r'-(bigquery|postgres)$', '', name[:-5])[15:]
    look = {'': 'none', 'stopped': 'none', 'testing': 'try', 'connected': 'on', 'existing': 'on', 'unused': 'on', 'delete': 'on'}.get(kind, 'off')
    m = one(m, '</h1>', '</h1>' + DECOR[f"line {look} {'BigQuery' if 'finance-prod' in m else 'Postgres' if 'db.northwind.com' in m else 'Snowflake'}"])
    m = one(m, '<main class="page page--wide">', '<main class="page page--wide page--form">')
    if 'id="key-msg"' in m:   # the error belongs to the control, not to its frame
        m = one(m, '<div class="secret field--error" aria-describedby="key-msg">', '<div class="secret field--error">')
        m = one(m, 'type="button">Replace', 'type="button" aria-describedby="key-msg">Replace')
    return sheet(m).replace('<legend class="caption">', '<legend class="label">').replace('<li class="is-now">', '<li aria-current="step">')

DOCS = ('privacy.html', 'terms.html', 'documentation.html', 'support.html', 'support-sent.html', 'support-workspace.html', 'support-workspace-sent.html')
def trust(m):   # each ground changes with the thought, as on the product page
    m = one(m, '<main class="page">', '<main class="page page--bands">')
    m = re.sub(r'<header>(\s*<h1>)', r'<header class="page-heading page-heading--band page-heading--open">\1', m)
    looks = iter(['band--split band--ink', '', 'band--split band--concrete', 'band--split', 'band--concrete', 'band--split', 'band--split band--tape', 'band--split band--concrete'])
    m = re.sub(r'<section class="section"', lambda x: f'<section class="{("section band " + next(looks)).strip()}"', m)
    m = one(m, 'before you have seen the product.</p>', 'before you have seen the product.</p>' + DECOR['transfer']).replace('<p class="muted"><a href="product-page', '<p><a href="product-page')
    m = re.sub(r'<div class="tp-box">(?=\s*<h3)', '<div class="panel panel--paper panel--sheet">', m).replace('<div class="tp-box">', '<div class="panel panel--paper">')
    m = re.sub(r'<label class="field-row">(\s*)<span>', r'<label class="field-row">\1<span class="label">', m)
    return roles(m)

def pricing(m):   # few pay and any number read: the grounds and the drawing say it before the words do
    m = one(m, '<main class="page">', '<main class="page page--bands">')
    m = re.sub(r'<header>(\s*<h1>)', r'<header class="page-heading page-heading--band page-heading--open">\1', m)
    looks = iter(['band--concrete', 'band--split band--ink', '', 'band--split band--concrete', 'band--tape'])
    m = re.sub(r'<section class="section"', lambda x: f'<section class="{("section band " + next(looks)).strip()}"', m)
    m = one(m, '<div class="tp-box">', '<div class="band__body">')
    m = one(m, 'Neither does defining more metrics.</p>', 'Neither does defining more metrics.</p>' + DECOR['crowd'])
    m = one(m, 'class="plan__price">Seat', 'class="plan__price standing__item standing__item--not">Seat')
    m = one(m, '<p class="muted"><a href="product-page', '<p><a href="product-page')
    m = one(m, 'class="btn btn--main"', 'class="btn btn--main btn--large"')
    m = one(m, '<p class="muted">What we keep', '<p>What we keep')
    return roles(m.replace('<details>', '<details class="disclosure">'))

def document(m):
    kinds = {'Queried at': 'untimed', 'Later than expected': 'overdue', 'Source is down': 'down', 'Definition changed': 'changed', 'The query ran and returned nothing': 'empty', 'Data as of': 'asof'}
    m = re.sub(r'<dt>(.*?)</dt>', lambda x: f'<dt data-kind="{kinds[x[1]]}">{x[1]}</dt>', m)   # the states of a number, each with its tape
    m = one(m, '<main class="page">', '<main class="page page--bands">').replace(' class="is-current"', '')
    m = m.replace('<label for=', '<label class="label" for=').replace('<textarea class="field"', '<textarea class="field field--text"').replace('<div class="form form--quiet">', '<div class="panel panel--large">').replace('<p class="toast">', '<p class="toast" role="status">')   # 6.7
    if '<h1>Support and contact</h1>' in m: m = one(m, 'the date it was written.</p>', 'the date it was written.</p>' + DECOR['reply'])
    if '<h1>Documentation</h1>' in m: m = m.replace('class="page-heading"', 'class="page-heading page-heading--long"')
    return m if 'and it is not kept afterwards.</p>' not in m else one(m, 'and it is not kept afterwards.</p>', 'and it is not kept afterwards.</p>' + DECOR['transfer'].replace('class="transfer"', 'class="transfer transfer--sheet"'))

def settings(m):   # the sheets have headings of their own; a label holds its field
    m = one(m, '<main class="page">', '<main class="page page--wide">').replace('<h2 class="caption">', '<h2>').replace(' class="caption" scope="col"', ' scope="col"')
    m = re.sub(r'<p><a (href="(?:[^"]*plan-and-seats|workspace).html">)', r'<p><a class="link" \1', m).replace('<dd><span>', '<dd><span class="standing__item standing__item--not">')   # a link on a line of its own
    return re.sub(r'<label>(\s*)<span class="caption">', r'<label class="field-row">\1<span class="label">', m)

SHOW = ''.join(f'\n<script src="system/{x}.js"></script>' for x in ('vendor/gsap/gsap.min', 'vendor/gsap/ScrollTrigger.min', 'vendor/gsap/SplitText.min', 'scripts/public-motion'))   # the show of a public page, motion.md
FIRST = '\n<script src="system/scripts/public-motion-first.js"></script>'
LENGTH = '\n<script src="system/scripts/value-length.js"></script>'   # before _metrics.js, which puts another number on the page
METRIC = '\n<script src="_metrics.js"></script>'
PEOPLE = '<script src="_people.js"></script>\n'   # before _ctx.js, which gives the focus back to a row this script draws
PRODUCT = ('product-page', 'cookie-notice')   # 7.4 is a part of the product page, not a page
def product(m):
    m = re.sub(r'<h3 class="card__name">(.*?)</h3>', r'<h2 class="card__name">\1</h2>', m)   # no level is skipped after the h1
    m = m.replace('class="value"', 'class="value value--figure"').replace('class="source-line"', 'class="source-line source-line--last"')
    m = one(m, '<div class="hero__card">', '<div class="hero__card">' + DECOR['bob'])
    looks = iter(['band--split band--concrete', '', 'band--split band--ink', 'band--split', 'band--tape'])
    m = re.sub(r'<section class="section">', lambda x: f'<section class="{("section band " + next(looks)).strip()}">', m)
    m = one(m, 'and the decision waits.</p>', 'and the decision waits.</p>' + DECOR['slips'])
    m = one(m, 'Trust and security</a></p>', 'Trust and security</a></p>' + DECOR['transfer'])
    tiles = iter([('', 'words'), ('tile--quiet', 'states'), ('tile--ink', 'owner'), ('', 'link')])
    def tile(x):
        c, d = next(tiles); return f'<p class="{("tile " + c).strip()}">{DECOR[d]}{x[1]}</p>'
    a, b = m.index('<div class="tiles">'), m.index('</div>', m.index('<div class="tiles">'))
    m = m[:a] + re.sub(r'<p>(.*?)</p>', tile, m[a:b]) + m[b:]
    return m.replace('<details>', '<details class="disclosure">')

def one(t, a, b):
    assert t.count(a) == 1, (a, t.count(a))
    return t.replace(a, b)

# a question that leads nowhere; out of the colour copies by the owner on 2026-12-24 until the documentation exists
NOWHERE = r'\s*<p class="wf-(?:help|hint)"><span class="wf-pending">Where do I find this\?</span></p>'

def roles(m):   # a phone lays the rows out as blocks, which drops table semantics unless the roles are explicit
    for tag, role in (('table', 'table'), ('thead', 'rowgroup'), ('tbody', 'rowgroup'), ('tr', 'row'), ('th', 'columnheader'), ('td', 'cell')):
        m = re.sub(rf'<{tag}(?=[ >])', f'<{tag} role="{role}"', m)
    return m

def build(name):
    src = open(f'{W}/{name}').read()
    m = re.sub(r'\n\s*<!--.*?-->', '', re.search(r'<main.*?</main>', src, re.S)[0], flags=re.S)
    m = re.sub(r'<!--.*?-->', '', m, flags=re.S)
    m = edits(name, re.sub(NOWHERE, '', m))
    if name.startswith(('metric-registry', 'sources')):
        m = one(m, '<div id="wf-header"></div>', head('Metrics' if name[0] == 'm' else 'Sources'))
        m = m.replace('class="wf-btn" href="connect-source.html"', 'class="wf-btn wf-btn--full" href="connect-source.html"').replace('wf-list__total wf-muted', 'wf-list__total')
        m = re.sub(r'(<span class="wf-list__frag">.*?)<mark>(.*?</span>)', r'\1<mark class="mark mark--found">\2', m, flags=re.S)
        m = re.sub(r'<div id="wf-footer"[^>]*></div>', APPFOOT, m)
        def row(x):
            s = x[1]
            if s == 'Last known state': return x[0]   # the ghost row of the empty list has a label here, not a state
            age = 'empty' if 'returned nothing' in s else 'untimed' if s.startswith('Queried') else 'down' if 'down' in s else 'overdue' if 'Later' in s else 'asof'
            s = re.sub(r'(Definition changed August 3|Later than expected)', r'<mark>\1</mark>', s)
            return f'<td class="wf-list__state" data-age="{age}">{s}</td>'
        m = re.sub(r'<td class="wf-list__state">([^<]*)</td>', row, m)
        m = re.sub(r'<td class="wf-list__owner">((\w)\w* (\w)\w*)</td>', r'<td class="wf-list__owner" data-initials="\2\3">\1</td>', m)
        m = roles(m)
        state = 'registry'
    elif name.startswith(('error-', 'maintenance')):   # 7.3 has no footer either: every link would lead back to it. 7.2 has no place for a header: it is the same page for everybody
        m = m.replace('<div id="wf-header"></div>', head(None))
        m = re.sub(r'<div id="wf-footer"[^>]*></div>', APPFOOT if 'signed-in' in name else FOOT, m)
        state = 'plain'
    elif name.startswith('sign-in'):   # no bar: its button would lead to this page
        m = re.sub(r'<div id="wf-footer"[^>]*></div>', FOOT, m).replace('wf-caps wf-gate__brand', 'wf-gate__brand')
        state = 'plain'
    elif name in DOCS or name.startswith(('trust-security', 'pricing')):
        m = one(m, '<div id="wf-publicbar"></div>', BAR)
        m = re.sub(r'<div id="wf-footer"[^>]*></div>', FULLFOOT, m)
        state = 'plain'
    elif name.startswith(('workspace', 'plan-and-seats')):
        m = one(m, '<div id="wf-header"></div>', head(None))
        m = re.sub(r'<div id="wf-footer"[^>]*></div>', APPFOOT, m)
        m = re.sub(r'<td class="wf-members__person">((\w)\w* (\w)\w*)</td>', r'<td class="wf-members__person" data-initials="\2\3">\1</td>', m)
        m = roles(m); state = 'plain'
    elif name.startswith(('connect-source', 'define-metric')):
        m = one(m, '<div id="wf-header"></div>', head('Sources' if name[0] == 'c' else 'Metrics', 'true'))
        m = re.sub(r'<div id="wf-footer"[^>]*></div>', APPFOOT, m)
        state = 'plain'
    else:
        foot = FULLFOOT if name.startswith(PRODUCT) else FOOT
        if name in ('product-page-analyst.html', 'product-page-no-workspace.html'): foot = foot.replace('href="product-page.html"', f'href="{name}"')   # still signed in
        m = re.sub(r'<div id="wf-footer"[^>]*></div>', foot, m)
        state = next((s for s, k in STATE if k in m), 'asof')
        run, now = {'asof': ('2:05', '2:25'), 'overdue': ('9:05', '2:25'), 'down': ('2:05 PM yesterday', ''), 'empty': ('', '2:25'), 'loading': ('', ''), 'untimed': ('', '2:25')}[state]
        if state == 'down': run = re.search(r'Last successful run: ([^<]+)<', m)[1]
        m = m.replace('<p class="wf-state">', f'<p class="wf-state" data-kind="time" data-run="{run}" data-now="{now}">', 1)
        m = re.sub(r'<p class="wf-state">(\s*<b>The definition changed)', r'<p class="wf-state" data-kind="changed">\1', m).replace('>Definition changed August 3</p>', '><mark>Definition changed August 3</mark></p>')
        m = re.sub(r'<p class="wf-state">(\s*<b>Later)', r'<p class="wf-state" data-kind="late">\1', m)
        m = re.sub(r'<p class="wf-att">(Owner: (\w)\w* (\w))', r'<p class="wf-att" data-initials="\2\3">\1', m)
        if 'Definition before August 3' in m:
            m = m.replace('<p>Distinct accounts with at least one session in the last 7 days, counted on the account, not the user.</p>',
                          '<p>Distinct <mark>accounts</mark> with at least one session in the last 7 days<mark>, counted on the account, not the user</mark>.</p>', 1)
            m = one(m, '<p>Distinct users with', '<p>Distinct <mark>users</mark> with')
    def link(x):
        base = x[2].split('?')[0].split('#')[0]
        return x[0] if not base.endswith('.html') or base in files or '/' in base else f'{x[1]}="../{W}/{x[2]}"'
    m = re.sub(r'(href|action)="([^"]+)"', link, m)
    m = m.replace('"tp-box tp-box--gate tp-form"', '"wf-form"').replace('"tp-box tp-box--gate"', '"tp-box"').replace('"tp-field"', '"wf-field-row"').replace('class="wf-btn" href="trust-security-document.html"', 'class="wf-btn wf-btn--quiet" href="trust-security-document.html"')   # node 6.2: no primary action, the act is reading
    m = to_kit(m)
    if name.startswith(PRODUCT): m = product(m)
    if name == 'cookie-notice.html': m = one(m, '<form class="actions"', '<form class="actions actions--dialog"')
    if name in DOCS: m = document(m)
    if name.startswith('support'): m = one(m, 'class="page-heading"', 'class="page-heading page-heading--open"')
    if name.startswith('sign-in-loading'): m = one(m, 'class="banner"', 'class="banner banner--info"')   # it is running, not in trouble
    if name == 'metric-registry-search-none.html': m = one(m, 'class="btn btn--main btn--large', 'class="btn btn--main btn--breaks btn--large')
    if name.startswith('trust-security'): m = trust(m)
    if name.startswith('sign-in'): m = one(one(m, '<main class="page">', '<main class="page page--bands page--gate">'), '<div class="gate">', DECOR['gate'] + '<div class="gate">')
    if name.startswith(('workspace', 'plan-and-seats')): m = settings(m)
    if name == 'pricing.html': m = pricing(m)
    if name.startswith(('error-', 'maintenance')): m = one(m, '<main class="page">', '<main class="page page--bands">')
    if name.startswith('error-404'):
        m = one(m, 'pointed to a number card.</p>', 'pointed to a number card.</p>' + DECOR['lost'])
    if name.startswith('connect-source'): m = connect(name, m)
    if name.startswith('define-metric'): m = define(name, m)
    if name.startswith(('error-', 'maintenance')): m = re.sub(r'class="(banner|panel)(?= |")', r'class="\1 \1--large', m)
    if name in ('metric-registry-saved.html', 'metric-registry-first.html'): m = one(m, SAVED[0], SAVED[1])
    if name in ('metric-registry-deleted.html', 'sources-deleted.html', 'workspace-removed.html', 'workspace-invitation-pending.html'): m = one(m, 'class="toast"', 'class="toast toast--strip"')
    if name == 'number-card-offline.html': m = one(m, 'class="toast"', 'class="toast toast--card"')
    if name in ('define-metric-offline.html', 'define-metric-editing-failed.html'): m = one(m, 'class="toast"', 'class="toast toast--strip toast--alert"')
    m = re.sub(r'(class="attribution attribution--contact">(?:(?!</p>).)*</p>\s*<div class="definition)"', r'\1 definition--before"', m, flags=re.S)
    if state == 'loading': m = one(m, '<p class="state" data-kind="time"', '<p class="state" role="status" data-kind="time"')
    if name == 'metric-registry-unreachable.html': m = one(one(m, 'class="banner"', 'class="banner banner--large banner--list"'), 'class="btn" href="metric-registry.html"', 'class="btn btn--inverse" href="metric-registry.html"')
    title = re.search(r'<title>.*?</title>', src)[0].replace('Plumb pricing: analysts pay, readers never do', 'Plumb pricing: pay for your workspace, readers are free')   # a seat is a person. The owner, 2026-12-31
    ctx = re.search(r'<body[^>]*data-wf-ctx="(\w+)"', src)
    body = f'<body data-state="{state}"' + (f' data-wf-ctx="{ctx[1]}"' if ctx else '') + '>'
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{title}
<meta name="robots" content="noindex">
<link rel="stylesheet" href="system/index.css">
<link rel="stylesheet" href="_nav.css">
<script src="_panel.js"></script>{FIRST if name.startswith(PRODUCT) else ''}
</head>
{body}
{m}
{PEOPLE if name.startswith(("workspace", "sign-in", "plan-and-seats")) else ''}<script src="_ctx.js"></script>{LENGTH if name.startswith(("number-card", "source-layer", "send", "define-metric")) or name.startswith(PRODUCT) else ''}{METRIC if name.startswith(("number-card", "source-layer", "send", "define-metric", "metric-registry")) else ''}{SHOW if name.startswith(PRODUCT) else ''}
<script src="_nav.js"></script>
</body>
</html>
'''

def skeleton(t, strip, name=''):
    t = re.search(r'<main.*?</main>', t, re.S)[0]
    t = re.sub(r'<!--.*?-->', '', t, flags=re.S)
    t = re.sub(NOWHERE, '', t)
    if not strip: t = edits(name, t)
    t = t.replace(SAVED[1], SAVED[0]).replace('transfer transfer--sheet', 'transfer')
    t = re.sub(r'<h3 class="wf-card__name">(.*?)</h3>', r'<h2>\1</h2>', t)
    for d in DECOR.values(): t = t.replace(d, '')
    t = re.sub(r'<div id="wf-(footer|header|publicbar)"[^>]*></div>|<footer.*?</footer>|<header class="(bar|header|pp-bar)".*?</header>', '', t, flags=re.S)
    t = re.sub(r'</?mark\b[^>]*>', '', t)   # both sides: the grey search marks the words it found
    t = re.sub(r' role="(table|rowgroup|row|columnheader|cell)"', '', t)
    t = re.sub(r' data-(kind|run|now|initials|age)="[^"]*"| aria-current="step"', '', t).replace(f'../{W}/', '')
    t = re.sub(r' role="status"| aria-describedby="key-msg"', '', t)   # announcements, tied here after the critique
    return re.sub(r'\s+', '', html.unescape(re.sub(r' class="[^"]*"', '', t)))

def words(t):   # the initials of an owner are drawn, so they are not words of the page
    t = re.sub(r'<span class="owner-mark[^>]*>\w+</span>', '', re.search(r'<main.*?</main>', t, re.S)[0])
    return collections.Counter(re.sub(r'<[^>]*>', ' ', t).split())
RULES = set(re.findall(r'\.([a-zA-Z][\w-]*)', ''.join(open(f).read() for f in glob.glob(f'{D}/system/**/*.css', recursive=True))))
def tie(row):   # a hint is read out together with its field
    c = re.search(r'<(?:input|select|textarea)(?![^>]*type="radio")[^>]*\bid="([\w-]+)"[^>]*>', row)
    if not c: return row
    own, end, rest = row.partition('\n        </div>')   # what stands after the row belongs to the form
    n = own.count('<p class="hint">')
    if not n or (n > 1 and not end): return row
    ids = [c[1] + '-hint' + (f'-{i + 1}' if i else '') for i in range(n)]
    for i in ids: own = own.replace('<p class="hint">', f'<p class="hint" id="{i}">', 1)
    if 'aria-describedby' in c[0]: new = re.sub(r'aria-describedby="([^"]*)"', lambda x: f'aria-describedby="{x[1]} {" ".join(ids)}"', c[0])   # the error first
    else: new = re.sub(r'^<(\w+)', rf'<\1 aria-describedby="{" ".join(ids)}"', c[0])
    return own.replace(c[0], new, 1) + end + rest
def shell(t):   # the header and the footer stand beside main, not in it; a page with a header gets a way past it
    rows = t.split('<div class="field-row">'); t = '<div class="field-row">'.join([rows[0]] + [tie(r) for r in rows[1:]])
    m = re.search(r'<main class="([^"]*)">(\s*<header class="(?:header|bar)".*?</header>)?(.*?)(<footer.*?</footer>)?\s*</main>', t, re.S)
    top = f'\n      <a class="skip" href="#main">Skip to content</a>{m[2]}' if m[2] else ''
    return t[:m.start()] + f'<div class="{m[1]}">{top}\n      <main id="main" tabindex="-1">{m[3].rstrip()}\n      </main>\n      {m[4] or ""}\n</div>' + t[m.end():]
SAMPLE_WORDS = {'select count(distinct account_id), max(ts) from fact_sessions where is_internal = false and ts > dateadd(day, -#, current_date)', 'select plan, count(distinct account_id) from fact_sessions where ts > dateadd(day, -#, current_date) group by plan', 'from bigquery',
    'weekly active accounts, as it stands today: distinct accounts with at least one session in the last # days, counted on the account, not the user.'}   # what the example holds: a query, a name. The file of words has the sentence around them
PAGES, bad, lost = {}, [], {}   # rows: the name of a list, its look is in the rows
for f in files:   # compared with the wireframe under the old names, then written under the names of the system
    old = build(f); PAGES[f] = to_system(old)
    if skeleton(open(f'{W}/{f}').read(), 0, f) != skeleton(old, 1) or words(old) != words(PAGES[f]): bad.append(f)
    PAGES[f] = shell(PAGES[f]); assert '<div id="wf-' not in PAGES[f], (f, 'an empty place for a header or a footer: build() has no branch for this screen')
    for c in {c for m in re.findall(r'class="([^"]*)"', PAGES[f]) for c in m.split()} - RULES - {'rows'}: lost.setdefault(c, []).append(f)
    open(f'{D}/{f}', 'w').write(PAGES[f])
for f in files:   # every label and every question has its look, a deletion is not a step of a form, a disabled Save says why
    t = open(f'{D}/{f}').read()
    bare = re.findall(r'<label(?![^>]*\bclass=)[^>]*>', t); assert not bare, f'{f}: a label without a class {bare[:2]}. Give it class="label" in the branch of this screen'
    bare = re.findall(r'<details(?![^>]*\bclass=)[^>]*>', t); assert not bare, f'{f}: a question without a class. Give it class="disclosure" in the branch of this screen, as product() does'
    assert not any('btn--danger' in x for x in re.findall(r'<form.*?</form>', t, re.S)), f'{f}: a deletion inside a form. It stands under the sheet, rule of use 11'
    for s in re.findall(r'<button[^>]*type="submit"[^>]*disabled(?:="true")?>Save', t): assert 'aria-describedby="save-note"' in s and t.count('id="save-note"') == 1, f
def whole(t, start, tag):   # the text of every element that opens with start, nesting counted
    out = []
    for m in re.finditer(start, t):
        depth = 0
        for x in re.finditer(rf'<(/?){tag}\b', t[m.start():]):
            depth += -1 if x[1] else 1
            if not depth: out.append(t[m.start():m.start() + x.start()]); break
    return out
BLACK = r'\sclass="(?:[^"]* )?(?:banner(?=[ "])(?![^"]*banner--(?:info|blocked))|toast--alert(?=[ "]))'   # the two black grounds a message can have, banner.css and toast.css
def black(t): return [('toast' if 'toast--alert' in b[:b.index('>')] else 'banner', x) for tag in sorted(set(re.findall(rf'<(\w+)\b[^>]*{BLACK}', t))) for b in whole(t, rf'<{tag}\b[^>]*{BLACK}', tag) for x in re.findall(r'\sclass="((?:[^"]* )?btn(?: [^"]*)?)"', b) if 'btn--inverse' not in x.split()]
KEEPS = ('If you save, cards already sent', 'read from this source')   # a banner that names a consequence stays beside an answer, rule of use 9
for f in files:   # the rules of use that can be counted, architecture.md. Rules 6, 7 and 8 are for the eye
    t = re.search(r'<div class="page.*(?=<script src="_ctx)', open(f'{D}/{f}').read(), re.S)[0]
    has = lambda c, s=t: len(re.findall(rf'class="(?:[^"]* )?{c}(?: [^"]*)?"', s))
    dark = black(t); assert not dark, f'{f}: a black button on a black {dark[0][0]}, class="{dark[0][1]}". It wears btn--inverse, architecture.md, "A new screen in colour"'
    dialogs = whole(t, r'<section class="dialog[ "]', 'section'); rest = t
    for d in dialogs: rest = rest.replace(d, '')
    live = [x for x in re.findall(r'<(?:a|button)\b[^>]*class="[^"]*\bbtn--main(?![\w-])[^>]*>', t) if not re.search(r'\sdisabled\b|aria-disabled="true"', x)]
    assert len(live) <= 1, f'{f}: {len(live)} main buttons that can be pressed, rule of use 1'
    assert not any(has('btn--main', c) for c in whole(rest, r'<article class="card[ "]', 'article')), f'{f}: a main button on the card, rule of use 2'
    assert has('value') == len(re.findall(r'<p class="value[ "](?:(?!</p>).)*</p>\s*<(?:p|div) class="state"', t, re.S)), f'{f}: a value without its state right after it, rule of use 3'
    assert has('card') <= 1, f'{f}: two cards, rule of use 4'
    assert not (has('header') and (has('card') or has('bar'))), f'{f}: the header of the analyst over a card or beside the public bar, rule of use 5'
    said = [b for b in re.findall(r'<(?:p|div) class="banner[ "].*?</(?:p|div)>', t, re.S) if 'banner--blocked' not in b and not any(k in b for k in KEEPS)]
    assert len(said) <= 1 and has('toast') <= 1 and not (said and has('toast')), f'{f}: {len(said)} banners and {has("toast")} toasts, rule of use 9'
    assert len(dialogs) == has('dialog') <= 1 and not (dialogs and has('source-section')), f'{f}: two layers over the page, rule of use 10'
    assert not has('btn--danger-main', rest), f'{f}: a full red button outside a dialog, rule of use 11'
    bare = [x for x in re.findall(r'<td[^>]*class="list__state"[^>]*>.*?</td>', t, re.S) if 'class="tape' not in x]; assert not bare, f'{f}: a row says how old a number is and has no tape: {bare[0][:120]}. Give the cell data-age in the branch of this screen, as the registry does'
js = open(f'{D}/_metrics.js').read()
open(f'{D}/_metrics.js', 'w').write(re.sub(r'(/\* metrics:start.*?\*/\n).*?(\n/\* metrics:end \*/)', lambda x: x[1] + 'var METRICS = ' + json.dumps({slug(n): v for n, v in METRICS.items()}, indent=1) + ';' + x[2], js, flags=re.S))
open(f'{D}/index.html', 'w').write('''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Plumb</title>
<meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url=product-page.html">
</head>
<body><p><a href="product-page.html">What Plumb is</a></p></body>
</html>
''')
def script(t, texts=None):   # a script without its comments: the code, where every string is the number of its text, and the texts. What stands in ${} is code
    texts = [] if texts is None else texts; code, i, last = '', 0, ''
    while i < len(t):
        c = t[i]
        if t[i:i + 2] in ('//', '/*'): j = t.find('\n' if t[i + 1] == '/' else '*/', i + 2); i = len(t) if j < 0 else j + 2 * (t[i + 1] == '*'); code += ' '; continue
        rx = c == '/' and (not last or last in '(,=:[!&|?{};+' or re.search(r'\b(?:return|typeof|case)\s*$', code))
        if c not in '\'"`' and not rx: code += c; last = last if c.isspace() else c; i += 1; continue
        j, box, buf = i + 1, False, ''
        while t[j:j + 1] != c or box:
            assert j < len(t) and (c == '`' or t[j] != '\n'), f'a script this check cannot read, near {t[i:i + 60]!r}'
            if t[j] == '\\': buf += t[j:j + 2]; j += 2; continue
            if rx: box = t[j] == '[' or box and t[j] != ']'
            if c == '`' and t.startswith('${', j):
                k, d = j + 2, 1
                while d: d += {'{': 1, '}': -1}.get(t[k], 0); k += 1
                code += f'({script(t[j + 2:k - 1], texts)[0]})'; buf += '#'; j = k; continue
            buf += t[j]; j += 1
        if rx: code += '/ /'
        else:
            buf = re.sub(r'\\u\{([0-9a-fA-F]+)\}|\\u([0-9a-fA-F]{4})|\\x([0-9a-fA-F]{2})', lambda x: chr(int(x[1] or x[2] or x[3], 16)), buf); texts.append(re.sub(r'\\(.)', lambda x: ' ' if x[1] in 'nrt\n' else x[1], buf, flags=re.S)); code += f'"{len(texts) - 1}"'
        last = '"'; i = j + 1
    return code, texts
def spelled(t):   # the same with the strings put back, each in single quotes; 'a' + 'b' is one string
    code, texts = script(t); n = 1
    while n: code, n = re.subn(r'"([\d,]+)"\s*\+\s*"([\d,]+)"', r'"\1,\2"', code)
    join = lambda x: ''.join(texts[int(k)] for k in x.split(','))
    return re.sub(r'"([\d,]+)"', lambda x: "'" + join(x[1]) + "'", code), [join(x) for x in re.findall(r'"([\d,]+)"', code)], re.sub(r'"[\d,]+"', '""', code)
# a grey page nobody listed stays grey in silence, and a page outside the registry is on no menu
grey = {os.path.basename(f) for f in glob.glob(f'{W}/*.html')} - {'overview.html', 'index.html'}
assert grey == set(files), f'{sorted(grey - set(files))}: a grey page that is not in the list "files" above'
menu = set(re.findall(r"(?:\bfile|'file')\s*:\s*'([^']+)'", spelled(open(f'{W}/_nav.js').read())[0])); assert not grey - menu, f'{sorted(grey - menu)}: not in the registry, {W}/_nav.js. The panel and design/overview.html would not show it'
assert not menu - grey, f'{sorted(menu - grey)}: on the menu of {W}/_nav.js and there is no such page'
# the words: every sentence stands in microcopy.md, and none of them judges a number. voice.md
plain = lambda s: re.sub(r'\d+', '#', re.sub(r'\s+', ' ', re.sub('[\u00ad\u200b-\u200d\u2060]', '', html.unescape(s)))).strip()
anybody = lambda s: re.sub(r'Priya Raman|Ana Ferreira|sam@northwind\.com', 'Dana Reyes', s)   # one person of the example stands for any other
sentences = lambda s: [x for x in re.split(r'(?<=[.?!])\s+', plain(anybody(s)).lstrip('› ')) if x]
def accepted():   # only what was accepted: "Became", or "Was" where "Became" keeps it, and the table of the other metrics. Rules, reasons and the lists of discrepancies are talk about words
    out, cols, late = [], None, False
    for l in open('voice/docs/microcopy.md').read().splitlines():
        late = late or l.startswith('### Repair round')
        if not l.startswith('|'): cols = None; continue
        c = [x.strip() for x in re.sub(r'[`*]', '', l).strip().strip('|').split('|')]
        if cols is None: cols = c; continue
        if 'Became' in cols:
            was, now = c[cols.index('Was')], c[cols.index('Became')]; kept = now.lower().startswith(('unchanged', 'not ours'))
            if late and not kept and not now.startswith('Left out'):   # a later round took a sentence back: it is not accepted in the rows above either
                for x in sentences(was): out = [o if x in sentences(now) else [y for y in o if y != x] for o in out]
            out.append(sentences(was if kept else now))
        elif cols[0] == 'Metric': out.append([plain(anybody(' | '.join(c)))])
    return '\n'.join(' '.join(o) for o in out)
said = accepted(); strange = {}; known = {}
def stands(x):   # whole words, and what starts with a capital starts with it there too: "Metric saved" is not the end of "Metrics, metric saved"
    if x not in known: known[x] = bool(re.search((r'(?<!\w)' if x[0].isalnum() else '') + re.escape(x[0]) + f'(?i:{re.escape(x[1:])})' + (r'(?!\w)' if x[-1].isalnum() else ''), said))
    return known[x]
def read(part, f):
    for x in sentences(re.sub(r' - Plumb$', '', part)):
        if re.search('(?i)[a-z]{3}', x) and not stands(x): strange.setdefault(x.lower(), f)
WORD = r'(?:un|in)?(?:trusted|verified|healthy|certified|accurate|reliable|trustworthy)'; OF = r'(?:trust|health|quality|confidence|reliability|accuracy)'
OTHER = r'(?:e-?mail|domain|address|way)(?:e?s)?'   # what may be verified or reliable, because it is not a number: the way to reach us, the address of a person
FINE = rf'(?i)\b{WORD} (?:(?:work|company|email) )?{OTHER}\b|\b{OTHER} (?:(?:is|are|was|were|has|have|been|be|must|not|yet|now|already) )+{WORD}\b'
SCORE = rf'(?i)\b{OF}[ -]?(?:score|level|index|rating|grade|rank)s?\b|\b(?:score|level|index|rating|grade) of {OF}\b|\b{OF} ?:|\b{OF} [\d#]+ ?(?:%|/|percent|out of)|[\d#] ?(?:%|percent)? ?(?:trust|health|reliab|confiden|verif|certif|accura)\w*'
ABOUT_US = 'We are not certified yet'   # the one live sentence with such a word: SOC 2 on Pricing, about Plumb and not about a number
INLINE = r'(?i)</?(?:a|abbr|b|code|em|i|mark|small|span|strong|sub|sup|u|wbr)\b[^>]*>'
def fair(x): return '' if x == ABOUT_US else x if re.search(r'(?i)\b(?:number|metric|value|figure|data|definition|source|card|quer)', x) else re.sub(FINE, '', x)   # a sentence without what it may say of something else
def judged(t):   # a verdict word in its own sentence, a score across the borders of the parts too
    each = lambda s: ' '.join(fair(x) for x in re.split(r'(?<=[.?!])\s+', plain(s))); out = []
    for s in (t, re.sub(r'(?<=\w)</?(?:b|em|i|mark|small|strong|wbr)\b[^>]*>(?=\w)', '', t)):   # the second time a word cut by a tag is whole
        out += re.findall(SCORE, plain(re.sub(r'<[^<>]*>', ' ', s)))
        if re.search(rf'(?i){WORD}', s):
            s = re.sub(r'(^|>)([^<>]+)', lambda x: x[1] + each(x[2]).join(re.match(r'(\s*).*?(\s*)$', x[2], re.S).groups()), s)
            for part in re.split(r'<[^<>]*>', re.sub(INLINE, ' ', s)): out += re.findall(rf'(?i)\b{WORD}\b', each(part))
    return out
ATTR = r'\s(?:placeholder|title|alt|label|content|aria-(?:label|description|roledescription|valuetext)|data-wf-edit-value)\s*=\s*(?:"([^"]*)"|\'([^\']*)\')'
def shown(t):   # what a page says besides its text: a name that is read out, a tip, a value a person sees in a field
    fields = ' '.join(re.sub(r'.*?\s(value\s*=\s*(?:"[^"]*"|\'[^\']*\')).*|.*', lambda x: ' ' + (x[1] or '').replace('value', 'title', 1), x, flags=re.S) for x in re.findall(r'<input\b[^>]*>', t) if not re.search(r'type="(?:radio|checkbox|hidden)"', x))
    return [a or b for a, b in re.findall(ATTR, t + ' ' + fields) if (a or b) != 'noindex']
OUTSIDE = r'(?i)(?:^|[\s,])(?:(?:https?|wss?):)?//\w'
for f in files:
    t = re.sub(r'<!--.*?-->', '', open(f'{D}/{f}').read(), flags=re.S); assert not re.search(r'data-theme|color-scheme', t), f'{f}: the dark theme is not in the product, CLAUDE.md'
    away = [x for x in re.findall(r'<(?!a\b)[^>]*?\s(?:src|srcset|poster)\s*=\s*["\']?([^"\'>]*)', t) + re.findall(r'<link\b[^>]*\shref\s*=\s*["\']?([^"\'>]*)', t) if re.search(OUTSIDE, x)]; assert not away, f'{f}: {away[0]}. A page asks nobody else for a file: that gives away the address of the reader, CLAUDE.md'
    assert not re.search(r'<script(?![^>]*\ssrc=)|<[^>]*\son[a-z]+\s*=|javascript:', t), f'{f}: a script inside the page. It stands in a file of its own, where the checks below read it'
    t = t[t.index('<title>'):]; bad_ = judged(t) + [y for x in shown(t) for y in judged(x)]; assert not bad_, f'{f}: {bad_[0]}, a verdict on a number, voice.md'
    for part in re.split(r'<[^>]*>', t) + shown(t): read(part, f)
# every script a page of the product loads: its words, and nothing that identifies a reader is stored or sent
OURS = {'_nav.js', '_panel.js'}   # the panel of the prototype. Its words are furniture, and it alone remembers in localStorage whether it is open
KEYS = {'plumb.nosource', 'plumb.back', 'plumb.from', 'plumb.opener', 'plumb.invite', 'plumb.card', 'plumb.first', 'plumb.started', 'plumb.repaired', 'plumb-panel-top'}   # the way back and what was typed, until the tab is closed
NAMED = {'_people.js': ('hold', r'\bhold = '), '_metrics.js': ('k', r'(?<![\w.])keep\(')}   # a key that comes under a name, and where the name gets it
ASKS = {'_ctx.js': {'page'}, '_metrics.js': {"card + '.html'", "'metric-registry.html'"}}   # the prototype reads its own pages
SPIES = 'cookie|cookieStore|localStorage|indexedDB|randomUUID|sendBeacon|XMLHttpRequest|Image|WebSocket|EventSource|fingerprint'
CODE = {'Escape', 'Tab', 'main form', 'top top', 'bottom top'}; met = set()   # names of keys, a selector, places of the show: not words of a page. Neither is a query
loaded = {x for f in files for x in re.findall(r'<script[^>]*\ssrc="([^"]+)"', PAGES[f])}
for f in sorted(loaded):
    t = open(f'{D}/{f}').read()
    if '/vendor/' in f: kept = re.findall(r'document\.cookie|cookieStore|localStorage|sessionStorage|indexedDB|randomUUID|sendBeacon|XMLHttpRequest|new Image\b|\bfetch\(', t); assert not kept, f'{f}: {kept[0]}. Nothing that identifies a reader is stored or sent, CLAUDE.md'; continue
    code, texts, bare = spelled(re.sub(r'/\* metrics:start.*?metrics:end \*/', '', t, flags=re.S)); n = f.split('/')[-1]
    mine = code if n not in OURS else re.sub(r"\blocalStorage\.(?:getItem|setItem)\('plumb-panel'(?=[,)])", '', code)
    kept = re.findall(rf"\b(?:{SPIES})\b", re.sub(r"'[^']*'", "''", mine)) + [x for x in texts if re.fullmatch(SPIES + '|sessionStorage|fetch', x)]
    assert not kept, f'{f}: {kept[0]}. Nothing that identifies a reader is stored or sent, CLAUDE.md'
    name, gets = NAMED.get(n, ('', '(?!)')); odd = [x[:60] for x in re.findall(r"\bsessionStorage\b.{0,60}", code) if not ((k := re.match(r"sessionStorage\.(?:get|set|remove)Item\((?:'([^']*)'|([\w$]+))[,)]", x)) and (k[1] in KEYS or k[2] == name))]
    odd += [x for x in re.findall(gets + r'(.{0,30})', code) if not ((k := re.match(r"'([^']*)'", x)) and k[1] in KEYS)]; assert not odd, f'{f}: {odd[0]}. A key of sessionStorage that is not in KEYS: what is remembered, and why, is a decision, CLAUDE.md'
    odd = [x for x in re.findall(r'\bfetch\b(?:\(([^()]*)\))?', re.sub(r'\.fetch\b', ' fetch', code)) if x not in ASKS.get(n, set())]; assert not odd, f'{f}: fetch({odd[0]}). Nothing is sent from a page, and the prototype reads only the pages in ASKS'
    away = [x for x in texts if re.search(OUTSIDE, x)]; assert not away, f'{f}: {away[0]}. A script asks nobody else, CLAUDE.md'
    ring = re.findall(r'\boutline(?:Width|Style|Color)?\b', bare) + [x for x in texts if re.search(r'(?i)\boutline(?:-\w+)?\s*(?::|$)', x)]; assert not ring, f'{f}: {ring[0]}. The ring of the focus belongs to base.css, a script does not touch it'
    dark = re.findall(r'\bcolorScheme\b|\bdataset\.theme\b', bare) + [x for x in texts if re.search(r'data-theme|color-scheme|^theme$', x)]; assert not dark, f'{f}: {dark[0]}. The dark theme is not in the product, CLAUDE.md'
    if n in OURS: continue
    for x in texts:
        bad_ = judged(x) + [z for y in shown(x) for z in judged(y)]; assert not bad_, f'{f}: {bad_[0]}, a verdict on a number, voice.md'
        assert not black(x), f'{f}: a black button on a black message, {black(x)[0][1]}. It wears btn--inverse'
        # a tag may begin in one string and end in another, so half a tag at an edge is cut off and the name in it is read
        parts = re.split(r'<[^<>]*>', re.sub(r'^[^<>]*"[^<>]*>|<[^<>]*$', '', x)) + shown(x) + re.findall(ATTR.split('(?:"(')[0] + r'"([^"]*)$', x)
        for part in parts:
            y = part.strip()
            if y in CODE: met.add(y)
            elif re.match(r'select [\w, ]+ from$', y): continue
            elif re.match(r'[A-Z][a-z]+(?:\W|$)', y) or re.search(r'[a-z]{2,},? [a-z]{2,}', y) and not re.search(r'--|__|[\[\]{}=>]|(?:^|[\s,(])[.#:]\w|\w\.[a-z]', y): read(part, f)
assert met == CODE, f'an exception nobody needs in CODE: {CODE - met}'
SAMPLE_WORDS |= {'plumb-reader@finance-prod.iam.gserviceaccount.com', 'db.northwind.com'}   # two values of the example in their fields
SHEETS = {f: re.sub(r'/\*.*?\*/', '', open(f).read(), flags=re.S) for f in glob.glob(f'{D}/system/**/*.css', recursive=True) + [f'{D}/_nav.css']}
RULED = [(f, re.sub(r'\s+', ' ', s).strip(), re.sub(r'\s+', ' ', d).strip()) for f, t in SHEETS.items() for s, d in re.findall(r'([^{};]+)\{([^{}]*)\}', t)]
for f, s, d in RULED:   # a word drawn by css is a word of the page
    for v in re.findall(r'(?:^|;)\s*(?:content|--(?!font)[\w-]+)\s*:([^;]*)', d):
        for x in re.findall(r'"([^"]*)"|\'([^\']*)\'', v):
            x = re.sub(r'\\([0-9a-fA-F]{1,6})\s?', lambda y: chr(int(y[1], 16)), x[0] or x[1]); assert not judged(x), f'{f}: {judged(x)[0]}, a verdict on a number, voice.md'; read(x, f)
    away = [x for x in re.findall(r'url\(\s*["\']?([^"\')]*)', d) if re.search(OUTSIDE, x)]; assert not away, f'{f}: {away[0]}. A page asks nobody else for a file, base.css'
assert set(strange) == SAMPLE_WORDS, f'words that microcopy.md does not have: { {k: v for k, v in strange.items() if k not in SAMPLE_WORDS} }, or an exception nobody needs: {SAMPLE_WORDS - set(strange)}'
schemes = {(f.split('/')[-1], s, x) for f, s, d in RULED for x in re.findall(r'color-scheme\s*:\s*([^;]+)', d)}; assert schemes == {('tokens.css', ':root,[data-theme="light"]', 'light'), ('tokens.css', '[data-theme="dark"]', 'dark')}, f'the dark theme is not in the product, CLAUDE.md: {sorted(schemes)}'
dark = [f for f, t in SHEETS.items() if re.search(r'prefers-color-scheme|\blight-dark\(', t) or 'data-theme' in t and not f.endswith('/tokens.css')]; assert not dark, f'{dark}: the dark theme is not in the product, CLAUDE.md'
RINGS = {'main:focus{outline:0}', '.radio input:focus-visible{outline:0;box-shadow:none}'}   # the page itself, and a radio whose tile wears the ring
NONE = r'(?<![\w.-])(?:0*\.?0+(?:px|r?em|pt)?|none|hidden|transparent|unset|initial|inherit|revert|revert-layer|(?:rgb|hsl)a?\(.*|#[0-9a-f]+)(?![\w.-])'
LINE = r'\b(?:solid|dashed|dotted|double|auto)\b'   # an outline without a kind of line is not drawn, whatever its width
def gone(d): return any(re.search(NONE, v) or p == 'outline' and not re.search(LINE, v) for p, v in re.findall(r'(?:^|;)\s*(outline(?:-style|-width|-color)?|all|--line-focus|--border-focus)\s*:\s*([^;]*)', d.lower()))
rings = {f'{s}{{{d.rstrip("; ")}}}' for f, s, d in RULED if gone(d)}
assert rings == RINGS, f'a focus ring is taken away: {rings ^ RINGS}'
base = SHEETS[f'{D}/system/base.css']; flat = ''
while flat != base: flat, base = base, re.sub(r'(@[^{};]*)\{(?:[^{}]*\{[^{}]*\})*[^{}]*\}', '', base)   # a rule inside @media works only there
assert re.search(r'(?:^|\})\s*:focus-visible\s*\{\s*outline\s*:\s*var\(--border-focus\) solid var\(--line-focus\)\s*[;}]', flat), 'base.css: the general rule ":focus-visible{outline:var(--border-focus) solid var(--line-focus)...}" is gone. Without it no control shows the keyboard where it is'
print(len(files), 'copies, structural differences from the wireframes:', bad or 'none')
print('classes without a rule in the system:', lost or 'none')
if bad or lost: raise SystemExit(1)
