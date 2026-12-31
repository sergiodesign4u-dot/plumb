/* The prototype knows twelve metrics and draws one. A page of the card, its source section, its dialog and its form take another metric
   from the address, ?metric=, and the registry answers a search. The product does this on its server.
   The data below is written by _build.py from the table in voice/docs/microcopy.md. */
/* metrics:start, do not edit */
var METRICS = {
 "activation-rate": {
  "name": "Activation rate",
  "number": "41.6%",
  "down": false,
  "definition": "Share of new accounts that connected a source within 7 days of signing up.",
  "owner": "Dana Reyes",
  "source": "Snowflake",
  "table": "FACT_ACCOUNTS",
  "link": "6bd383"
 },
 "average-contract-value": {
  "name": "Average contract value",
  "number": "$48,200",
  "down": true,
  "definition": "Yearly value of all signed contracts, divided by the number of contracts.",
  "owner": "Priya Raman",
  "source": "BigQuery",
  "table": "CONTRACTS",
  "link": "4d602f"
 },
 "churned-accounts": {
  "name": "Churned accounts",
  "number": "37",
  "down": true,
  "definition": "Accounts whose paid plan ended this month and was not renewed.",
  "owner": "Priya Raman",
  "source": "BigQuery",
  "table": "SUBSCRIPTIONS",
  "link": "ba2dd9"
 },
 "expansion-revenue": {
  "name": "Expansion revenue",
  "number": "$61,300",
  "down": true,
  "definition": "Extra monthly revenue this month from accounts that already paid last month.",
  "owner": "Priya Raman",
  "source": "BigQuery",
  "table": "SUBSCRIPTIONS",
  "link": "67822e"
 },
 "gross-margin": {
  "name": "Gross margin",
  "number": "78.4%",
  "down": true,
  "definition": "Revenue less the direct cost of the service, as a share of revenue, last full month.",
  "owner": "Priya Raman",
  "source": "BigQuery",
  "table": "LEDGER",
  "link": "3feba1"
 },
 "monthly-active-accounts": {
  "name": "Monthly active accounts",
  "number": "24,910",
  "down": false,
  "definition": "Distinct accounts with at least one session in the last 30 days, counted on the account, not the user.",
  "owner": "Dana Reyes",
  "source": "Snowflake",
  "table": "FACT_SESSIONS",
  "link": "770a21"
 },
 "net-revenue-retention": {
  "name": "Net revenue retention",
  "number": "108%",
  "down": false,
  "definition": "Monthly revenue today from accounts that paid 12 months ago, divided by their revenue then.",
  "owner": "Dana Reyes",
  "source": "Snowflake",
  "table": "FACT_SUBSCRIPTIONS",
  "link": "768574"
 },
 "new-accounts": {
  "name": "New accounts",
  "number": "312",
  "down": false,
  "definition": "Accounts created in the last 7 days, without test accounts.",
  "owner": "Dana Reyes",
  "source": "Snowflake",
  "table": "FACT_ACCOUNTS",
  "link": "c04d6f"
 },
 "paid-seats": {
  "name": "Paid seats",
  "number": "96,240",
  "down": false,
  "definition": "Seats on paid plans today, used or not.",
  "owner": "Priya Raman",
  "source": "Snowflake",
  "table": "FACT_SEATS",
  "link": "1c0e6f"
 },
 "qualified-leads": {
  "name": "Qualified leads",
  "number": "1,274",
  "down": false,
  "definition": "Leads that sales accepted in the last 30 days, each person counted once.",
  "owner": "Priya Raman",
  "source": "Snowflake",
  "table": "FACT_LEADS",
  "link": "248eeb"
 },
 "seven-day-retention": {
  "name": "Seven day retention",
  "number": "63.2%",
  "down": false,
  "definition": "Share of new accounts with a session on the seventh day after signing up.",
  "owner": "Priya Raman",
  "source": "Snowflake",
  "table": "FACT_SESSIONS",
  "link": "6ec019"
 }
};
/* metrics:end */
var FULL = { Snowflake: 'Snowflake, ANALYTICS.PROD', BigQuery: 'BigQuery, finance-prod' }, DOWN = 'BigQuery';   /* the two sources of the workspace. BigQuery is down until it is tested and saved, _ctx.js */
var DRAWN = { name: 'Weekly active accounts', number: '18,432', definition: 'Distinct accounts with at least one session in the last 7 days, counted on the account, not the user.', owner: 'Dana Reyes', source: 'Snowflake', table: 'FACT_SESSIONS', link: '8f2c41' };
(function () {
  var q = new URLSearchParams(location.search), here = location.pathname.split('/').pop(), main = document.querySelector('main');
  var id = q.get('metric'), named = METRICS.hasOwnProperty(id) ? METRICS[id] : null, first = named || DRAWN, saved = /^metric-registry-saved/.test(here);
  /* One place says where a metric is now. now= is the source it is saved on, when that is not its first one. to= is the source a form asks, before anything is saved.
     edited= says that its definition changed today, so the row and the analyst's card carry the mark, nodes 4.1 and 2.1 */
  var known = function (x) { x = (x || '').split(',')[0]; return FULL.hasOwnProperty(x) ? x : ''; };
  var now = (saved && known(q.get('source'))) || known(q.get('now')) || first.source, moved = now !== first.source ? now : '';
  var edited = q.get('edited') || saved && q.get('changed') ? '1' : '';
  var ask = /^define-metric/.test(here) && known(q.get('to')) || now;
  var m = named || ask !== first.source ? Object.assign({}, first, { source: ask }) : null;
  var tail = (named ? '&metric=' + id : '') + (moved ? '&now=' + moved : '') + (edited ? '&edited=1' : '');
  var add = function (h) { return tail ? h.replace(/(#.*)?$/, (h.indexOf('?') < 0 ? '?' : '&') + tail.slice(1) + '$1') : h; };
  var keep = function (k, v) { try { if (v === undefined) return sessionStorage.getItem(k); v ? sessionStorage.setItem(k, v) : sessionStorage.removeItem(k); } catch (e) {} };

  /* BigQuery was repaired: its metrics answer when they are opened. The registry asks nothing, so a row says so only after its card was open, node 4.1 */
  var up = keep('plumb.repaired') || '';
  if (up && m && m.source === DOWN && /^number-card(-analyst|-analyst-down|-source-down)?\.html$/.test(here)) {
    if (named && up.indexOf(',' + id + ',') < 0) keep('plumb.repaired', up + id + ',');
    if (/-down/.test(here)) { location.replace((/analyst/.test(location.href) ? 'number-card-analyst.html' : 'number-card.html') + location.search); return; }
  }
  function woken(rows) {
    rows.forEach(function (r) {
      var a = r.querySelector('.list__name a'), k = a && new URL(a.getAttribute('href'), location.href).searchParams.get('metric');
      if (!k || up.indexOf(',' + k + ',') < 0 || !/-(analyst|source)-down/.test(a.getAttribute('href'))) return;
      var c = r.querySelector('.list__state'), t = c.querySelector('.tape'); t.removeAttribute('data-state');
      c.replaceChildren('As of 2:05 PM, 20 minutes ago', t); a.setAttribute('href', a.getAttribute('href').replace(/number-card-(analyst|source)-down/, 'number-card-analyst'));
    });
  }
  if (up && /^metric-registry/.test(here)) woken([].slice.call(main.querySelectorAll('.list-row')));

  /* the words of the drawn metric, changed for those of this one */
  function become(root) {
    var full = FULL[m.source], last = '7:40 AM';
    var pairs = [['Distinct accounts with at least one session in the last 7 days, counted on the account, not the user.', m.definition], ['Weekly active accounts', m.name], ['18,432', m.number || '18,432'],
      ['Dana Reyes', m.owner], ['Snowflake, ANALYTICS.PROD', full], ['Snowflake', m.source], ['FACT_SESSIONS', m.table], ['8f2c41', m.link]];
    if (m.source === 'BigQuery') pairs.push(['2:05 PM yesterday', last], ['ANALYTICS.PROD', 'finance-prod']);
    var say = function (t) { return pairs.reduce(function (s, p) { return s.split(p[0]).join(p[1]); }, t); };
    var walk = document.createTreeWalker(root, NodeFilter.SHOW_TEXT), n;
    while ((n = walk.nextNode())) { if (n.parentNode.closest('select')) continue; var t = say(n.data); if (t !== n.data) n.data = n.parentNode.closest('.source-section') ? t.replace('7:40 AM', '7:40 AM today') : t; }
    if (window.fitValue) window.fitValue(root);   /* value-length.js */
    root.querySelectorAll('input[value]').forEach(function (i) { i.setAttribute('value', say(i.getAttribute('value'))); });
    root.querySelectorAll('.tape[data-run]').forEach(function (i) { i.setAttribute('data-run', say(i.getAttribute('data-run'))); });
    root.querySelectorAll('.owner-mark').forEach(function (i) { i.textContent = m.owner.replace(/(\w)\w* (\w)\w*/, '$1$2'); });
  }
  if (m && !/^metric-registry/.test(here)) {
    become(main);
    document.title = document.title.split('Weekly active accounts').join(m.name);
    var old = main.querySelector('.versions .definition--before'), sql = main.querySelector('#f-query');
    if (old && named) old.remove();   /* the previous definition is that of the drawn metric */
    if (sql && named) sql.textContent = (/untimed/.test(keep('plumb.card') || '') ? 'select value from ' : 'select value, data_time from ') + m.table.toLowerCase() + '_' + id.replace(/-/g, '_');
  }
  var before = edited && !named && main.querySelector('.versions .definition--before');   /* changed today already: the definition before that is the one that stood until today */
  if (before) {
    var w = document.createTreeWalker(before, NodeFilter.SHOW_TEXT), s; while ((s = w.nextNode())) s.data = s.data.replace('August 3', 'August 12');
    var said = before.querySelector('.definition__text') || before.lastElementChild; said.textContent = DRAWN.definition;
  }
  /* The choice of a source is the browser's to forget, and Safari puts it back before this script. The options keep their words, and the choice of a person waits in the entry of the page. */
  var pick = main.querySelector('#f-source'), at = function (x) { return [].findIndex.call(pick.options, function (o) { return o.text === FULL[x]; }); };
  if (pick) {
    var chosen = known(history.state && history.state.source);
    if (m) [].forEach.call(pick.options, function (o, i) { o.defaultSelected = i === at(ask); });
    if (m || chosen) pick.selectedIndex = at(chosen || ask);
    pick.addEventListener('change', function () { history.replaceState(Object.assign({}, history.state, { source: known(pick.value) }), ''); });
  }
  if (tail) {   /* the metric travels with the person. In the registry every other row is another metric, so there only the message leads to it */
    var goes = /^(number-card|source-layer|send|define-metric-|metric-registry-(saved|deleted))/;
    main.querySelectorAll(/^metric-registry/.test(here) ? '.toast a[href]' : 'a[href]').forEach(function (a) { var h = a.getAttribute('href'); if (goes.test(h) && !/[?&](metric|now|edited)=/.test(h)) a.setAttribute('href', add(h)); });
    main.querySelectorAll('form[action]').forEach(function (f) {
      if (goes.test(f.getAttribute('action'))) new URLSearchParams(tail).forEach(function (v, k) { var i = document.createElement('input'); i.type = 'hidden'; i.name = k; i.value = v; f.appendChild(i); });
    });
  }
  /* the analyst's card of a definition changed today: the mark and the date, as on the drawn page of a change */
  var mark = function () { var k = document.createElement('mark'); k.className = 'mark'; k.textContent = 'Definition changed August 12'; return k; };
  function dated(root) {
    if (!edited || (document.body.getAttribute('data-wf-ctx') || q.get('ctx')) !== 'analyst') return;
    var text = root.querySelector('.definition:not(.definition--before) .definition__text'), old = root.querySelector('.definition mark.mark'), by = root.querySelector('.attribution p:not(.attribution--contact)'), p = document.createElement('p');
    if (old && /^Definition changed/.test(old.textContent)) old.replaceWith(mark()); else if (text) { p.className = 'muted'; p.append(mark()); text.after(p); }
    if (by) by.textContent = by.textContent.replace('Defined on August 3', 'Defined on August 12');
  }
  if (/^(number-card|source-layer|send)/.test(here)) dated(main);

  /* The source section and the dialog keep the state of the card they open from, nodes 2.7 and 2.8. They are drawn over some cards; over the others
     they take the card from its own page, ?card=. Opened as a file the page stays as it is drawn. */
  var card = q.get('card');
  if (/^number-card(-[a-z]+)*$/.test(card || '') && /^(source-layer|send)/.test(here)) {
    main.querySelectorAll('.dialog a[href^=send-]').forEach(function (a) { var u = new URL(a.getAttribute('href'), location.href); u.searchParams.set('card', card); a.setAttribute('href', u.pathname.split('/').pop() + u.search); });   /* the answer stands over the same card */
    var who = document.body.getAttribute('data-wf-ctx') || q.get('ctx') || '';
    var carry = function (h) { return h + (who && !/[?&]ctx=/.test(h) ? (h.indexOf('?') < 0 ? '?' : '&') + 'ctx=' + who : ''); };
    main.querySelectorAll('.source-section a[href^=number-card], .dialog a[href^=number-card]').forEach(function (a) { a.setAttribute('href', add(carry(card + '.html'))); });
    fetch(card + '.html').then(function (x) { return x.text(); }).then(function (html) {
      var from = new DOMParser().parseFromString(html, 'text/html').querySelector('.card'), line = main.querySelector('.card .source-line'), box = document.createElement('div');
      if (!from || !line) return;
      var go = from.querySelector(':scope > .actions a[href^=send]'), send = main.querySelector('.card > .actions a[href^=send]');
      for (var k = from.firstElementChild; k && !k.matches('.source-line'); k = from.firstElementChild) box.appendChild(document.adoptNode(k));
      box.querySelectorAll('[data-wf-when]').forEach(function (e) { e.hidden = e.getAttribute('data-wf-when') !== who; });
      if (/^send/.test(here)) box.querySelectorAll('.definition > .actions, .state a').forEach(function (e) { e.remove(); });
      box.querySelectorAll('a[href^=define-metric]').forEach(function (a) { a.setAttribute('href', add(a.getAttribute('href'))); });
      if (m) become(box);
      dated(box);
      if (/query-error/.test(card)) [['.source-section dd', 'The source did not answer', 'The source answered with an error'], ['.dialog__note', 'The source is down right now.', 'The query does not run right now.']].forEach(function (w) {
        main.querySelectorAll(w[0]).forEach(function (e) { e.textContent = e.textContent.replace(w[1], w[2]); });   /* node 2.4, the source answered and the query did not run */
      });
      var at = main.querySelector('.source-section'), y = at && at.getBoundingClientRect().top;
      while (line.previousElementSibling) line.previousElementSibling.remove();
      line.before.apply(line, [].slice.call(box.children));
      if (go && send) send.setAttribute('href', add(carry(go.getAttribute('href'))));
      if (at && scrollY) window.scrollBy(0, at.getBoundingClientRect().top - y);   /* the section stays where it was */
    }).catch(function () {});
  }

  /* a definition starts with the words that were not found */
  var name = here === 'define-metric.html' && q.get('name');
  if (name) document.getElementById('f-name').value = name;

  /* the first metric of a workspace is saved into a list of one */
  if (here === 'metric-registry-empty.html') keep('plumb.first', '1');
  if (here === 'metric-registry.html' || here === 'metric-registry-first.html') keep('plumb.first', '');
  if (here === 'define-metric-ran.html' && q.get('ctx') !== 'edit' && keep('plumb.first')) main.querySelector('form').setAttribute('action', 'metric-registry-first.html');

  if (!/^metric-registry-(saved|first|deleted|search)/.test(here)) return;
  var toast = main.querySelector('.toast');
  if (m && toast) become(toast);
  var nothing = q.get('returned') === 'nothing';   /* a metric may be saved without a value, node 4.5 */
  if (/-(saved|first)/.test(here) && (moved || edited || nothing)) main.querySelectorAll('.list-row').forEach(function (r) {   /* its row answers from the source it is saved on */
    var a = r.querySelector('.list__name a'); if (a.textContent !== first.name) return;
    var c = r.querySelector('.list__state'), t = c.querySelector('.tape'), is = c.cloneNode(true), href = a.getAttribute('href');
    is.querySelectorAll('.tape').forEach(function (e) { e.remove(); }); is.querySelectorAll('mark').forEach(function (e) { if (/^Definition changed/.test(e.textContent)) e.remove(); });
    if (nothing) { t.setAttribute('data-state', 'empty'); is.textContent = 'The query ran and returned nothing. Queried at 2:25 PM'; href = 'number-card-empty.html?ctx=analyst'; }
    else if (moved) { t.removeAttribute('data-state'); is.textContent = 'As of 2:05 PM, 20 minutes ago'; href = 'number-card-analyst.html'; }
    if (edited) { is.append(/\.\s*$/.test(is.textContent) ? ' ' : '. ', mark()); }
    c.replaceChildren.apply(c, [].slice.call(is.childNodes).concat(t));
    var u = new URL(href, location.href); new URLSearchParams(tail).forEach(function (v, k) { u.searchParams.set(k, v); });
    a.setAttribute('href', u.pathname.split('/').pop() + u.search);
    var open = toast && toast.querySelector('a'); if (open) open.setAttribute('href', a.getAttribute('href'));   /* the message and the row open one card */
  });
  var asked = (q.get('q') || '').trim().replace(/\s+/g, ' '),   /* node 4.3: neither the case nor a doubled space matters */
     body = main.querySelector('.list tbody');
  if (here === 'metric-registry-search.html' && q.has('q') && !asked) { location.replace('metric-registry.html'); return; }
  if (/search-none/.test(here) && asked) {
    var walk = document.createTreeWalker(main, NodeFilter.SHOW_TEXT), n;
    while ((n = walk.nextNode())) n.data = n.data.split('pipeline coverage').join(asked);
    main.querySelector('[type=search]').value = asked;
  }
  if (/search-none/.test(here)) { main.querySelector('.btn--main').href = 'define-metric.html?name=' + encodeURIComponent(asked || 'pipeline coverage'); return; }
  var deleted = /deleted/.test(here) && m;
  if (!deleted && !asked) return;   /* the page as it is drawn */
  fetch('metric-registry.html').then(function (x) { return x.text(); }).then(function (html) {
    var all = [].slice.call(new DOMParser().parseFromString(html, 'text/html').querySelectorAll('.list-row')), low = asked.toLowerCase();
    var rows = all.filter(function (r) {
      var a = r.querySelector('.list__name a'), o = METRICS[a.textContent.toLowerCase().replace(/ /g, '-')];
      if (deleted) return a.textContent !== m.name;
      var text = o ? o.definition : 'Distinct accounts with at least one session in the last 7 days, counted on the account, not the user.', at = text.toLowerCase().indexOf(low);
      if (at >= 0) {
        var s = document.createElement('span'), k = document.createElement('mark'); s.className = 'list__frag'; k.className = 'mark mark--found'; k.textContent = text.substr(at, asked.length);
        s.append(text.slice(0, at), k, text.slice(at + asked.length)); a.after(' ', s);
      }
      return at >= 0 || a.textContent.toLowerCase().indexOf(low) >= 0;
    });
    if (!deleted && up) woken(rows);
    if (!deleted && rows.length === 1) { location.replace(rows[0].querySelector('.list__name a').getAttribute('href')); return; }   /* one match opens its card, node 4.1 */
    if (!rows.length) { location.replace('metric-registry-search-none.html?q=' + encodeURIComponent(asked)); return; }
    body.replaceChildren.apply(body, rows.map(function (r) { return document.importNode(r, true); }));
    if (!deleted) { main.querySelector('[type=search]').value = asked; main.querySelector('.list-count').textContent = rows.length + ' of ' + all.length; }
  }).catch(function () {});   /* opened as a file: the page as it is drawn */
})();

/* The form of a saved metric says what changed in it, node 4.7: the definition, only its query or only its source.
   More than one is a changed definition. What changed goes with the person through a run, ?changed=, and so does the source the form asks, ?to=. */
(function () {
  var here = location.pathname.split('/').pop(), main = document.querySelector('main'), f = main.querySelector('form.form'), q = new URLSearchParams(location.search);
  if (!/^define-metric/.test(here)) return;

  /* the way back leads to the card the person came from, in the state it had */
  var crumb = main.querySelector('.crumb a[href^=number-card]'), from = '';
  try { from = sessionStorage.getItem('plumb.card') || ''; } catch (e) {}
  if (crumb && from && new URL(from, location.href).searchParams.get('metric') === q.get('metric')) crumb.href = from;

  if (!f || !f.elements.source) return;
  var pick = f.elements.source, first = (METRICS[q.get('metric')] || DRAWN).source, home = FULL[q.get('now')] || FULL[first];
  var edit = document.body.getAttribute('data-wf-ctx') === 'edit' || q.get('ctx') === 'edit', sent;
  var say = [].filter.call(main.querySelectorAll('.banner b'), function (b) { return /^If you save, cards/.test(b.textContent); })[0];
  var base = (q.get('changed') || (/editing-query/.test(here) ? 'query' : '')).split(',');
  if (edit) { sent = document.createElement('input'); sent.type = 'hidden'; sent.name = 'changed'; f.appendChild(sent); }
  var other = function (i) { return i.value !== i.defaultValue; };
  var tell = function () {
    var what = {}; base.forEach(function (b) { if (b && b !== 'source') what[b] = 1; });   /* the source is asked below: it may have been put back */
    if (other(f.elements.definition)) what.definition = 1;
    if (other(f.elements.query)) what.query = 1;
    if (pick.value !== home) what.source = 1;
    var k = Object.keys(what), one = k.length === 1 && k[0] !== 'definition' ? k[0] : '';
    main.querySelectorAll('a[href*="define-metric-running"], a[href*="define-metric-stopped"]').forEach(function (l) {
      var u = new URL(l.getAttribute('href'), location.href), put = function (n, v) { v ? u.searchParams.set(n, v) : u.searchParams.delete(n); };
      put('to', pick.value !== home && pick.value.split(',')[0]); put('changed', edit && k.join());
      l.setAttribute('href', u.pathname.split('/').pop() + u.search);
    });
    if (sent) { sent.value = k.join(); sent.disabled = !k.length; }
    if (!edit || !say) return;
    var box = say.closest('.banner'), at = document.activeElement, y = f.contains(at) ? at.getBoundingClientRect().top : null;
    box.hidden = !k.length;   /* a new owner, name or contact marks no link, node 4.7 */
    if (y !== null) window.scrollBy(0, at.getBoundingClientRect().top - y);   /* the field stays under the hand */
    var text = 'If you save, cards already sent will show that ' + (one ? 'the ' + one : 'this definition') + ' changed.';
    if (say.textContent !== text) say.textContent = text;
  };
  f.addEventListener('input', tell); window.addEventListener('pageshow', tell); tell();
})();

/* The card a person edits from, for the way back. The source section stands under its card, so its Close names it. */
document.addEventListener('click', function (e) {
  var a = e.target.closest ? e.target.closest('main a[href^=define-metric-editing]') : null, close = document.querySelector('.source-section [data-wf-back]');
  if (a) try { sessionStorage.setItem('plumb.card', /\/number-card/.test(location.pathname) ? location.href : close ? close.href : ''); } catch (x) {}
});

/* A metric saved without a value stands in the list as one: the registry reads ?returned=. */
if (/\/define-metric-ran-empty/.test(location.pathname)) (function () {
  var i = document.createElement('input'); i.type = 'hidden'; i.name = 'returned'; i.value = 'nothing'; document.querySelector('main form.form').appendChild(i);
})();

/* No connection, node 0.3. A card that is open says that its number stays true, with its time; a form says that nothing was saved. */
(function () {
  var here = location.pathname.split('/').pop(), main = document.querySelector('main'), value = main.querySelector('.card .value'), note;
  var say = function (text, role) { var p = document.createElement('p'); p.className = 'toast ' + (role === 'alert' ? 'toast--strip toast--alert' : 'toast--card'); p.setAttribute('role', role); p.textContent = text; return p; };
  if (/^(number-card|source-layer)/.test(here) && value && !value.matches('.value--absent, :has(.skeleton)')) {
    window.addEventListener('offline', function () {
      if (main.querySelector('.toast')) return;
      var c = main.querySelector('.card'), y = c.getBoundingClientRect().top;
      note = say('You are offline. This number was queried at 2:25 PM.', 'status'); main.prepend(note);
      if (scrollY) window.scrollBy(0, c.getBoundingClientRect().top - y);   /* the number stays under the eye */
    });
    window.addEventListener('online', function () { if (note) note.remove(); note = null; });
  }
  var f = /^define-metric/.test(here) && main.querySelector('form.form');
  if (f) f.addEventListener('submit', function (e) {
    if (navigator.onLine || e.defaultPrevented) return;
    e.preventDefault();
    main.querySelectorAll('.toast, .banner[role=status], .banner[role=alert]').forEach(function (o) { o.remove(); });   /* one message at a time, rule of use 9 */
    note = say('You are offline. The metric is not saved. Save it again when you are back online.', 'alert');
    (main.querySelector('.connection') || main.querySelector('.page-heading')).after(note); note.scrollIntoView({ block: 'center' });
  });
})();
