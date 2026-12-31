/* design/_nav.js : the one panel of the coloured product. Own namespace (DESIGN_NAV, dn-*), so it never meets /_nav.js.
   The registry between the markers is written by design/_hub.py from the wireframe registry and the files in design/.
   Every screen of the product is in the list. A ready one opens here, a grey one opens its wireframe.
   A page loads design/_panel.js and design/_nav.css in <head> and this file at the end of <body>.
   A page outside design/ root sets window.DESIGN_BASE, the kit sets window.NAV_SECTIONS. The hub, overview.html,
   does not load it: it is a page of the project and carries the project menu. Inside a frame there is no panel. */
/* registry:start */
window.DESIGN_NAV = [
 {
  "group": "Sign in",
  "screens": [
   {
    "label": "Sign in through SSO",
    "node": "1.1",
    "file": "sign-in.html",
    "done": true,
    "later": false,
    "states": [
     {
      "label": "Loading: the provider answers",
      "file": "sign-in-loading.html",
      "done": true
     },
     {
      "label": "Error: authentication failed",
      "file": "sign-in-error.html",
      "done": true
     },
     {
      "label": "Error: no workspace for this address",
      "file": "sign-in-error-domain.html",
      "done": true
     },
     {
      "label": "Error: the provider did not answer",
      "file": "sign-in-error-provider.html",
      "done": true
     },
     {
      "label": "Signed out",
      "file": "sign-in-signed-out.html",
      "done": true
     }
    ]
   }
  ]
 },
 {
  "group": "The number card",
  "screens": [
   {
    "label": "The number card",
    "node": "2.1",
    "file": "number-card.html",
    "done": true,
    "later": false,
    "states": [
     {
      "label": "Loading: the value is queried",
      "file": "number-card-loading.html",
      "done": true
     },
     {
      "label": "Source is down",
      "file": "number-card-source-down.html",
      "done": true
     },
     {
      "label": "The query no longer runs",
      "file": "number-card-query-error.html",
      "done": true
     },
     {
      "label": "Definition changed",
      "file": "number-card-definition-changed.html",
      "done": true
     },
     {
      "label": "Empty: nothing returned",
      "file": "number-card-empty.html",
      "done": true
     },
     {
      "label": "Later than expected",
      "file": "number-card-overdue.html",
      "done": true
     },
     {
      "label": "Signed in analyst",
      "file": "number-card-analyst.html",
      "done": true
     },
     {
      "label": "Source down and changed",
      "file": "number-card-down-and-changed.html",
      "done": true
     },
     {
      "label": "Empty and changed",
      "file": "number-card-empty-and-changed.html",
      "done": true
     },
     {
      "label": "Later than expected and changed",
      "file": "number-card-overdue-and-changed.html",
      "done": true
     },
     {
      "label": "No time of its data",
      "file": "number-card-untimed.html",
      "done": true
     },
     {
      "label": "Only the query changed",
      "file": "number-card-query-changed.html",
      "done": true
     },
     {
      "label": "Only the source changed",
      "file": "number-card-source-changed.html",
      "done": true
     },
     {
      "label": "Changed more than once",
      "file": "number-card-changed-twice.html",
      "done": true
     },
     {
      "label": "Offline with the card open",
      "file": "number-card-offline.html",
      "done": true
     },
     {
      "label": "Analyst, 30 days after a change",
      "file": "number-card-analyst-changed.html",
      "done": true
     },
     {
      "label": "Analyst, the source is down",
      "file": "number-card-analyst-down.html",
      "done": true
     }
    ]
   },
   {
    "label": "Where this number came from",
    "node": "2.7",
    "file": "source-layer.html",
    "done": true,
    "later": false,
    "states": [
     {
      "label": "Open while the source is down",
      "file": "source-layer-source-down.html",
      "done": true
     },
     {
      "label": "On a card later than expected",
      "file": "source-layer-overdue.html",
      "done": true
     },
     {
      "label": "On a card whose definition changed",
      "file": "source-layer-definition-changed.html",
      "done": true
     },
     {
      "label": "On an empty card",
      "file": "source-layer-empty.html",
      "done": true
     },
     {
      "label": "On a card down and changed",
      "file": "source-layer-down-and-changed.html",
      "done": true
     },
     {
      "label": "On a card empty and changed",
      "file": "source-layer-empty-and-changed.html",
      "done": true
     },
     {
      "label": "Open on a bare URL",
      "file": "source-layer-bare-url.html",
      "done": true
     },
     {
      "label": "On a card with no time of its data",
      "file": "source-layer-untimed.html",
      "done": true
     }
    ]
   },
   {
    "label": "Send this number",
    "node": "2.8",
    "file": "send.html",
    "done": true,
    "later": false,
    "states": [
     {
      "label": "Copied",
      "file": "send-copied.html",
      "done": true
     },
     {
      "label": "Clipboard unavailable",
      "file": "send-clipboard-unavailable.html",
      "done": true
     },
     {
      "label": "Sending a card that is down",
      "file": "send-source-down.html",
      "done": true
     },
     {
      "label": "On a card later than expected",
      "file": "send-overdue.html",
      "done": true
     },
     {
      "label": "On a card whose definition changed",
      "file": "send-definition-changed.html",
      "done": true
     },
     {
      "label": "On an empty card",
      "file": "send-empty.html",
      "done": true
     },
     {
      "label": "On a card down and changed",
      "file": "send-down-and-changed.html",
      "done": true
     },
     {
      "label": "On a card empty and changed",
      "file": "send-empty-and-changed.html",
      "done": true
     }
    ]
   }
  ]
 },
 {
  "group": "Sources",
  "screens": [
   {
    "label": "Sources",
    "node": "3.1",
    "file": "sources.html",
    "done": true,
    "later": false,
    "states": [
     {
      "label": "Empty: no sources connected",
      "file": "sources-empty.html",
      "done": true
     },
     {
      "label": "A source was deleted",
      "file": "sources-deleted.html",
      "done": true
     }
    ]
   },
   {
    "label": "Connect a source",
    "node": "3.2",
    "file": "connect-source.html",
    "done": true,
    "later": false,
    "states": [
     {
      "label": "Loading: testing the connection",
      "file": "connect-source-testing.html",
      "done": true
     },
     {
      "label": "Connected: the test passed",
      "file": "connect-source-connected.html",
      "done": true
     },
     {
      "label": "Error: connection failed",
      "file": "connect-source-error.html",
      "done": true
     },
     {
      "label": "Replacing the saved key",
      "file": "connect-source-replacing-key.html",
      "done": true
     },
     {
      "label": "A source that exists",
      "file": "connect-source-existing.html",
      "done": true
     },
     {
      "label": "A source that exists and is down",
      "file": "connect-source-existing-down.html",
      "done": true
     },
     {
      "label": "BigQuery: a new source",
      "file": "connect-source-bigquery.html",
      "done": true
     },
     {
      "label": "BigQuery: testing",
      "file": "connect-source-testing-bigquery.html",
      "done": true
     },
     {
      "label": "BigQuery: the test passed",
      "file": "connect-source-connected-bigquery.html",
      "done": true
     },
     {
      "label": "BigQuery: could not be reached",
      "file": "connect-source-error-bigquery.html",
      "done": true
     },
     {
      "label": "BigQuery: the test was stopped",
      "file": "connect-source-stopped-bigquery.html",
      "done": true
     },
     {
      "label": "Postgres: a new source",
      "file": "connect-source-postgres.html",
      "done": true
     },
     {
      "label": "Error: the host was not reached",
      "file": "connect-source-error-host.html",
      "done": true
     },
     {
      "label": "Error: the database is not visible",
      "file": "connect-source-error-database.html",
      "done": true
     },
     {
      "label": "The test was stopped",
      "file": "connect-source-stopped.html",
      "done": true
     },
     {
      "label": "A source that no metric reads from",
      "file": "connect-source-unused.html",
      "done": true
     },
     {
      "label": "Deleting a source",
      "file": "connect-source-delete.html",
      "done": true
     }
    ]
   }
  ]
 },
 {
  "group": "Registry and definition",
  "screens": [
   {
    "label": "Metric registry",
    "node": "4.1",
    "file": "metric-registry.html",
    "done": true,
    "later": false,
    "states": [
     {
      "label": "Empty: no metrics yet",
      "file": "metric-registry-empty.html",
      "done": true
     },
     {
      "label": "Search results",
      "file": "metric-registry-search.html",
      "done": true
     },
     {
      "label": "Search found nothing",
      "file": "metric-registry-search-none.html",
      "done": true
     },
     {
      "label": "A metric was just saved",
      "file": "metric-registry-saved.html",
      "done": true
     },
     {
      "label": "The first metric was saved",
      "file": "metric-registry-first.html",
      "done": true
     },
     {
      "label": "A metric was deleted",
      "file": "metric-registry-deleted.html",
      "done": true
     },
     {
      "label": "Every state of a row",
      "file": "metric-registry-states.html",
      "done": true
     },
     {
      "label": "Error: the metrics did not load",
      "file": "metric-registry-unreachable.html",
      "done": true
     }
    ]
   },
   {
    "label": "Define a metric",
    "node": "4.4",
    "file": "define-metric.html",
    "done": true,
    "later": false,
    "states": [
     {
      "label": "Loading: the definition runs",
      "file": "define-metric-running.html",
      "done": true
     },
     {
      "label": "The query was stopped",
      "file": "define-metric-stopped.html",
      "done": true
     },
     {
      "label": "The query returned a value",
      "file": "define-metric-ran.html",
      "done": true
     },
     {
      "label": "Error: the definition does not run",
      "file": "define-metric-error.html",
      "done": true
     },
     {
      "label": "Error: the source did not answer",
      "file": "define-metric-error-source.html",
      "done": true
     },
     {
      "label": "Error: more than one value",
      "file": "define-metric-error-values.html",
      "done": true
     },
     {
      "label": "The query returned nothing",
      "file": "define-metric-ran-empty.html",
      "done": true
     },
     {
      "label": "Editing, previous version retained",
      "file": "define-metric-editing.html",
      "done": true
     },
     {
      "label": "Editing, only the query changed",
      "file": "define-metric-editing-query.html",
      "done": true
     },
     {
      "label": "Editing, only the source changed",
      "file": "define-metric-editing-source.html",
      "done": true
     },
     {
      "label": "Deleting, the confirmation",
      "file": "define-metric-delete.html",
      "done": true
     },
     {
      "label": "Offline, the metric is not saved",
      "file": "define-metric-offline.html",
      "done": true
     },
     {
      "label": "The metric was not deleted",
      "file": "define-metric-editing-failed.html",
      "done": true
     }
    ]
   }
  ]
 },
 {
  "group": "Workspace",
  "screens": [
   {
    "label": "Workspace and people",
    "node": "5.1",
    "file": "workspace.html",
    "done": true,
    "later": true,
    "states": [
     {
      "label": "The last administrator",
      "file": "workspace-last-admin.html",
      "done": true
     },
     {
      "label": "Invitation pending",
      "file": "workspace-invitation-pending.html",
      "done": true
     },
     {
      "label": "No seats left",
      "file": "workspace-no-seats.html",
      "done": true
     },
     {
      "label": "Error: the address cannot be invited",
      "file": "workspace-invite-error.html",
      "done": true
     },
     {
      "label": "Removing a person",
      "file": "workspace-remove.html",
      "done": true
     },
     {
      "label": "Removing an owner of metrics",
      "file": "workspace-remove-owner.html",
      "done": true
     },
     {
      "label": "A person was removed",
      "file": "workspace-removed.html",
      "done": true
     },
     {
      "label": "A role was changed",
      "file": "workspace-role-changed.html",
      "done": true
     }
    ]
   },
   {
    "label": "Plan and seats",
    "node": "5.2",
    "file": "plan-and-seats.html",
    "done": true,
    "later": true,
    "states": []
   }
  ]
 },
 {
  "group": "Public surface",
  "screens": [
   {
    "label": "Product page",
    "node": "6.1",
    "file": "product-page.html",
    "done": true,
    "later": false,
    "states": [
     {
      "label": "Signed in, analyst",
      "file": "product-page-analyst.html",
      "done": true
     },
     {
      "label": "Signed in, no workspace",
      "file": "product-page-no-workspace.html",
      "done": true
     },
     {
      "label": "The live card cannot load",
      "file": "product-page-card-down.html",
      "done": true
     }
    ]
   },
   {
    "label": "Privacy policy",
    "node": "6.5",
    "file": "privacy.html",
    "done": true,
    "later": false,
    "states": []
   },
   {
    "label": "Terms of service",
    "node": "6.6",
    "file": "terms.html",
    "done": true,
    "later": false,
    "states": []
   },
   {
    "label": "Trust and security",
    "node": "6.2",
    "file": "trust-security.html",
    "done": true,
    "later": true,
    "states": [
     {
      "label": "A document is requested",
      "file": "trust-security-document.html",
      "done": true
     },
     {
      "label": "Request sent",
      "file": "trust-security-sent.html",
      "done": true
     }
    ]
   },
   {
    "label": "Pricing",
    "node": "6.3",
    "file": "pricing.html",
    "done": true,
    "later": true,
    "states": []
   },
   {
    "label": "Documentation",
    "node": "6.4",
    "file": "documentation.html",
    "done": true,
    "later": true,
    "states": []
   },
   {
    "label": "Support and contact",
    "node": "6.7",
    "file": "support.html",
    "done": true,
    "later": true,
    "states": [
     {
      "label": "Message sent",
      "file": "support-sent.html",
      "done": true
     },
     {
      "label": "Ask for a workspace",
      "file": "support-workspace.html",
      "done": true
     },
     {
      "label": "Request for a workspace sent",
      "file": "support-workspace-sent.html",
      "done": true
     }
    ]
   }
  ]
 },
 {
  "group": "System nodes",
  "screens": [
   {
    "label": "404",
    "node": "7.1",
    "file": "error-404.html",
    "done": true,
    "later": false,
    "states": [
     {
      "label": "Signed in, the analyst rendering",
      "file": "error-404-signed-in.html",
      "done": true
     }
    ]
   },
   {
    "label": "500",
    "node": "7.2",
    "file": "error-500.html",
    "done": true,
    "later": false,
    "states": []
   },
   {
    "label": "Maintenance",
    "node": "7.3",
    "file": "maintenance.html",
    "done": true,
    "later": true,
    "states": []
   },
   {
    "label": "Cookie notice",
    "node": "7.4",
    "file": "cookie-notice.html",
    "done": true,
    "later": true,
    "states": []
   }
  ]
 }
];
/* registry:end */
(function () {
  if (window.top !== window) return;
  var root = document.documentElement, base = window.DESIGN_BASE || '', here = location.pathname.split('/').pop();
  var wide = window.matchMedia('(min-width:1000px)'), now = 'Kit of components', grey = 'overview.html';
  /* A run or a test that a person has started goes on to its good answer by itself, as in the product. Opened from this list it stands still.
     The note is taken off at once and lives on in the history entry of the page, so a reload goes on and a later visit does not. */
  var NEXT = { 'sign-in-loading.html': 'metric-registry.html', 'connect-source-testing.html': 'connect-source-connected.html', 'connect-source-testing-bigquery.html': 'connect-source-connected-bigquery.html', 'define-metric-running.html': 'define-metric-ran.html' };
  function starts(to) { to = to && to.split(/[?#]/)[0].split('/').pop(); if (NEXT[to]) try { sessionStorage.setItem('plumb.started', to); } catch (e) {} }
  document.addEventListener('click', function (e) { if (e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; var a = e.target.closest && e.target.closest('main a[href]'); if (a) starts(a.getAttribute('href')); });
  document.addEventListener('submit', function (e) { if (!e.defaultPrevented) starts(e.target.getAttribute('action')); });
  var up = ''; try { up = sessionStorage.getItem('plumb.repaired') || ''; } catch (e) {}   /* BigQuery was tested and saved, _ctx.js */
  document.addEventListener('click', function (e) { if (e.target.closest && e.target.closest('.dn a[href]')) try { sessionStorage.removeItem('plumb.repaired'); } catch (x) {} });   /* a page opened from the list is as it is drawn */
  function asks() { var q = new URLSearchParams(location.search); return q.get('to') || q.get('now') || (METRICS[q.get('metric')] || DRAWN).source; }   /* the source this run asks, _metrics.js */
  if (NEXT[here]) {
    var started = ''; try { started = sessionStorage.getItem('plumb.started'); sessionStorage.removeItem('plumb.started'); } catch (e) {}
    var on = started === here || (history.state && history.state.plumbStarted === here);
    if (on) history.replaceState({ plumbStarted: here }, '');
    var next = here === 'connect-source-testing-bigquery.html' && /connect-source-existing-down/.test(document.referrer) ? 'connect-source-error-bigquery.html' : here === 'define-metric-running.html' && asks() === DOWN && !up ? 'define-metric-error-source.html' : NEXT[here];   /* the source that is down fails its first test */
    if (on) {
      var wait = setTimeout(function () { location.replace(next + location.search); }, 2000);
      document.addEventListener('click', function (e) { if (e.target.closest('main a[href]')) clearTimeout(wait); });   /* "Stop the test" wins over the answer */
    }
  }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text) e.textContent = text; return e; }
  function add(parent, child) { parent.appendChild(child); return child; }
  function row(list, node, label, file, done) {
    var a = el('a', 'dn-link' + (done ? '' : ' is-grey'));
    a.href = base + (done ? '' : '../wireframes/') + file;
    if (node !== null) add(a, el('i', '', node));
    add(a, el('b', '', label));
    if (!done) add(a, el('small', '', 'grey ↗'));
    if (done && file.split('/').pop() === here) a.setAttribute('aria-current', 'page');
    add(add(list, el('li')), a);
    return a;
  }
  var nav = el('nav', 'dn'); nav.setAttribute('aria-label', 'Prototype screens');
  var bar = add(nav, el('div', 'dn-bar'));
  var hub = add(bar, el('a', 'dn-hub', '←\u00a0')); hub.href = base + 'overview.html'; hub.setAttribute('aria-label', 'All screens'); add(hub, el('span', '', 'All screens'));
  var title = add(bar, el('span', 'dn-now')), fold = add(bar, el('button', 'dn-fold'));
  fold.type = 'button'; fold.setAttribute('aria-controls', 'dn-tree');
  var tree = add(nav, el('div', 'dn-tree')); tree.id = 'dn-tree';

  row(add(tree, el('ul')), '', 'Kit and tokens', 'kit/overview.html', true);
  window.DESIGN_NAV.forEach(function (g) {
    var ready = g.screens.filter(function (s) { return s.done; }).length;
    add(tree, el('div', 'dn-group', g.group + ', ' + ready + ' of ' + g.screens.length));
    var ul = add(tree, el('ul'));
    g.screens.forEach(function (s) {
      var a = row(ul, s.node, s.label, s.file, s.done), state = s.states.filter(function (x) { return x.done && x.file === here; })[0];
      if (s.file !== here && !state) return;
      if (state) a.classList.add('is-here');
      now = s.node + ' ' + s.label + (state ? ', ' + state.label : ''); grey = here;
      if (!s.states.length) return;
      var sub = add(a.parentNode, el('ul', 'dn-states'));
      s.states.forEach(function (x) { row(sub, null, x.label, x.file, x.done); });
    });
  });
  title.textContent = now;
  var foot = add(nav, el('div', 'dn-foot'));
  [['The grey original ↗', '../wireframes/' + grey], ['Visual language (Concept)', 'concept/concept.html'], ['Design process', '../index.html']].forEach(function (x) { add(foot, el('a', '', x[0])).href = base + x[1]; });
  document.body.insertBefore(nav, document.body.firstChild);

  /* The list opens where it was left, and the current page is always in sight. */
  function place() {
    var cur = tree.querySelector('[aria-current]'), was = null;
    if (!cur || !tree.clientHeight) return;
    try { was = sessionStorage.getItem('plumb-panel-top'); } catch (e) {}
    if (was !== null) tree.scrollTop = +was;
    var a = tree.getBoundingClientRect(), b = cur.getBoundingClientRect(), all = cur.closest('.dn-tree > ul > li').getBoundingClientRect();
    if (all.height < a.height - 16) b = all;   /* a screen is shown with its states */
    if (b.top < a.top + 8 || b.bottom > a.bottom - 8) tree.scrollTop += b.top - a.top - (a.height - b.height) / 2;
  }
  window.addEventListener('pagehide', function () { if (tree.clientHeight) try { sessionStorage.setItem('plumb-panel-top', tree.scrollTop); } catch (e) {} });

  function show(open, keep) {
    root.setAttribute('data-panel', open ? 'open' : 'closed');
    fold.textContent = wide.matches ? (open ? '«' : '»') : (open ? '×' : '≡');
    fold.setAttribute('aria-expanded', open);
    fold.setAttribute('aria-label', open ? 'Hide the list of screens' : 'Show the list of screens');
    fold.title = fold.getAttribute('aria-label') + (wide.matches ? ' ( \\ )' : '');
    if (keep && wide.matches) try { localStorage.setItem('plumb-panel', open ? 'open' : 'closed'); } catch (e) {}
    if (open) place();
  }
  function isOpen() { return root.getAttribute('data-panel') === 'open'; }
  fold.addEventListener('click', function () { show(!isOpen(), true); });
  document.addEventListener('keydown', function (e) {
    if (e.key !== '\\' || e.metaKey || e.ctrlKey || e.altKey || e.target.closest('input,textarea,select,[contenteditable]')) return;
    e.preventDefault(); show(!isOpen(), true);
  });
  wide.addEventListener('change', function () { var kept = null; try { kept = localStorage.getItem('plumb-panel'); } catch (e) {} show(wide.matches && kept !== 'closed'); });
  show(isOpen());
})();
