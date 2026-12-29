/* The prototype knows twelve metrics and draws one. A page of the card, its source section, its dialog and its form take another metric
   from the address, ?metric=, and the registry answers a search. The product does this on its server.
   The data below is written by _build.py from the table in voice/docs/microcopy.md. */
/* metrics:start, do not edit */
var METRICS = {
 "activation-rate": {
  "name": "Activation rate",
  "number": "41.6%",
  "definition": "Share of new accounts that connected a source within 7 days of signing up.",
  "owner": "Dana Reyes",
  "source": "Snowflake",
  "table": "FACT_ACCOUNTS",
  "link": "6bd383"
 },
 "average-contract-value": {
  "name": "Average contract value",
  "number": "",
  "definition": "Yearly value of all signed contracts, divided by the number of contracts.",
  "owner": "Priya Raman",
  "source": "BigQuery",
  "table": "CONTRACTS",
  "link": "4d602f"
 },
 "churned-accounts": {
  "name": "Churned accounts",
  "number": "",
  "definition": "Accounts whose paid plan ended this month and was not renewed.",
  "owner": "Priya Raman",
  "source": "BigQuery",
  "table": "SUBSCRIPTIONS",
  "link": "ba2dd9"
 },
 "expansion-revenue": {
  "name": "Expansion revenue",
  "number": "",
  "definition": "Extra monthly revenue this month from accounts that already paid last month.",
  "owner": "Priya Raman",
  "source": "BigQuery",
  "table": "SUBSCRIPTIONS",
  "link": "67822e"
 },
 "gross-margin": {
  "name": "Gross margin",
  "number": "",
  "definition": "Revenue less the direct cost of the service, as a share of revenue, last full month.",
  "owner": "Priya Raman",
  "source": "BigQuery",
  "table": "LEDGER",
  "link": "3feba1"
 },
 "monthly-active-accounts": {
  "name": "Monthly active accounts",
  "number": "24,910",
  "definition": "Distinct accounts with at least one session in the last 30 days, counted on the account, not the user.",
  "owner": "Dana Reyes",
  "source": "Snowflake",
  "table": "FACT_SESSIONS",
  "link": "770a21"
 },
 "net-revenue-retention": {
  "name": "Net revenue retention",
  "number": "108%",
  "definition": "Monthly revenue today from accounts that paid 12 months ago, divided by their revenue then.",
  "owner": "Dana Reyes",
  "source": "Snowflake",
  "table": "FACT_SUBSCRIPTIONS",
  "link": "768574"
 },
 "new-accounts": {
  "name": "New accounts",
  "number": "312",
  "definition": "Accounts created in the last 7 days, without test accounts.",
  "owner": "Dana Reyes",
  "source": "Snowflake",
  "table": "FACT_ACCOUNTS",
  "link": "c04d6f"
 },
 "paid-seats": {
  "name": "Paid seats",
  "number": "96,240",
  "definition": "Seats on paid plans today, used or not.",
  "owner": "Priya Raman",
  "source": "Snowflake",
  "table": "FACT_SEATS",
  "link": "1c0e6f"
 },
 "qualified-leads": {
  "name": "Qualified leads",
  "number": "1,274",
  "definition": "Leads that sales accepted in the last 30 days, each person counted once.",
  "owner": "Priya Raman",
  "source": "Snowflake",
  "table": "FACT_LEADS",
  "link": "248eeb"
 },
 "seven-day-retention": {
  "name": "Seven day retention",
  "number": "63.2%",
  "definition": "Share of new accounts with a session on the seventh day after signing up.",
  "owner": "Priya Raman",
  "source": "Snowflake",
  "table": "FACT_SESSIONS",
  "link": "6ec019"
 }
};
/* metrics:end */
(function () {
  var q = new URLSearchParams(location.search), here = location.pathname.split('/').pop(), main = document.querySelector('main');
  var id = q.get('metric'), m = METRICS.hasOwnProperty(id) ? METRICS[id] : null;
  var keep = function (k, v) { try { if (v === undefined) return sessionStorage.getItem(k); v ? sessionStorage.setItem(k, v) : sessionStorage.removeItem(k); } catch (e) {} };

  /* the words of the drawn metric, changed for those of this one */
  function become(root) {
    var full = { Snowflake: 'Snowflake, ANALYTICS.PROD', BigQuery: 'BigQuery, finance-prod' }[m.source], last = /^source-layer/.test(here) ? '7:40 AM today' : '7:40 AM';
    var pairs = [['Distinct accounts with at least one session in the last 7 days, counted on the account, not the user.', m.definition], ['Weekly active accounts', m.name], ['18,432', m.number || '18,432'],
      ['Dana Reyes', m.owner], ['Snowflake, ANALYTICS.PROD', full], ['Snowflake', m.source], ['FACT_SESSIONS', m.table], ['8f2c41', m.link]];
    if (m.source === 'BigQuery') pairs.push(['2:05 PM yesterday', last]);
    var say = function (t) { return pairs.reduce(function (s, p) { return s.split(p[0]).join(p[1]); }, t); };
    var walk = document.createTreeWalker(root, NodeFilter.SHOW_TEXT), n;
    while ((n = walk.nextNode())) { var t = say(n.data); if (t !== n.data) n.data = t; }
    root.querySelectorAll('input[value]').forEach(function (i) { i.setAttribute('value', say(i.getAttribute('value'))); });
    root.querySelectorAll('.tape[data-run]').forEach(function (i) { i.setAttribute('data-run', say(i.getAttribute('data-run'))); });
    root.querySelectorAll('.owner-mark').forEach(function (i) { i.textContent = m.owner.replace(/(\w)\w* (\w)\w*/, '$1$2'); });
  }
  if (m && !/^metric-registry/.test(here)) {
    become(main); document.title = document.title.split('Weekly active accounts').join(m.name);
    var old = main.querySelector('.versions .definition--before'), sql = main.querySelector('#f-query');
    if (old) old.remove();   /* the previous definition is that of the drawn metric */
    if (sql) sql.textContent = 'select value, data_time from ' + m.table.toLowerCase() + '_' + id.replace(/-/g, '_');
  }
  if (m) {   /* the metric travels with the person */
    var goes = /^(number-card|source-layer|send|define-metric-|metric-registry-(saved|deleted))/;
    main.querySelectorAll('a[href]').forEach(function (a) { var h = a.getAttribute('href'); if (goes.test(h) && !/[?&]metric=/.test(h)) a.setAttribute('href', h.replace(/(#.*)?$/, (h.indexOf('?') < 0 ? '?' : '&') + 'metric=' + id + '$1')); });
    main.querySelectorAll('form[action]').forEach(function (f) { if (goes.test(f.getAttribute('action'))) { var i = document.createElement('input'); i.type = 'hidden'; i.name = 'metric'; i.value = id; f.appendChild(i); } });
  }

  /* a definition starts with the words that were not found */
  var name = here === 'define-metric.html' && q.get('name');
  if (name) document.getElementById('f-name').value = name;

  /* the first metric of a workspace is saved into a list of one */
  if (here === 'metric-registry-empty.html') keep('plumb.first', '1');
  if (here === 'metric-registry.html' || here === 'metric-registry-first.html') keep('plumb.first', '');
  if (here === 'define-metric-ran.html' && q.get('ctx') !== 'edit' && keep('plumb.first')) main.querySelector('form').setAttribute('action', 'metric-registry-first.html');

  if (!/^metric-registry-(saved|deleted|search)/.test(here)) return;
  var toast = main.querySelector('.toast');
  if (m && toast) become(toast);
  var asked = (q.get('q') || '').trim(), body = main.querySelector('.list tbody');
  if (here === 'metric-registry-search.html' && q.has('q') && !asked) { location.replace('metric-registry.html'); return; }
  if (/search-none/.test(here) && asked) {
    var walk = document.createTreeWalker(main, NodeFilter.SHOW_TEXT), n;
    while ((n = walk.nextNode())) n.data = n.data.split('pipeline coverage').join(asked);
    main.querySelector('[type=search]').value = asked;
  }
  if (/search-none/.test(here)) { main.querySelector('.btn--main').href = 'define-metric.html?name=' + encodeURIComponent(asked || 'pipeline coverage'); return; }
  var deleted = /deleted/.test(here) && m;
  if (!deleted && !(asked && asked !== 'seven day')) return;   /* the page as it is drawn */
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
    if (!rows.length) { location.replace('metric-registry-search-none.html?q=' + encodeURIComponent(asked)); return; }
    body.replaceChildren.apply(body, rows.map(function (r) { return document.importNode(r, true); }));
    if (!deleted) { main.querySelector('[type=search]').value = asked; main.querySelector('.list-count').textContent = rows.length + ' of ' + all.length; }
  }).catch(function () {});   /* opened as a file: the page as it is drawn */
})();
