/* wireframes/_nav.js : the single registry of wireframe screens.
   Stage 04 step 3, filled in BEFORE the first screen is drawn, which is the point of it:
   every screen of the map stands here from the start with a status, so "how much is left"
   is visible in the browser at every step instead of being counted at the end. A missing
   file is invisible; an empty row in a register is not.

   Own namespace on purpose. The roadmap of the whole project lives in the root /_nav.js
   under NAV* globals and nav-* classes, and overview.html loads both registries at once,
   so a name collision would silently render the wrong array in the roadmap.

   One record per SCREEN. States are not screens: they are pages of their own file, listed
   under their screen, and that is what the three level tree in the panel renders.
     label   human name
     node    X.Y from ia/docs/sitemap.md
     cluster the IA cluster, used to group both the panel and the coverage map
     scope   MVP or ПОТІМ, carried over from the map, never re-derived here
     file    the page, relative to wireframes/. null until the screen is built
     spec    the IA node page in ia/, for the cross link at the bottom of the panel
     states  [{ label, file, node }], file null until built
     status  'built' when the screen and all its listed states exist, else 'spec' */

window.WF_NAV = [
  { cluster:'0. Global frame', kind:'component', label:'Global navigation', node:'0.1', scope:'MVP', file:null, spec:'navigation.html', status:'spec', states:[] },
  { cluster:'0. Global frame', kind:'component', label:'Footer', node:'0.2', scope:'MVP', file:null, spec:'footer.html', status:'spec', states:[] },
  { cluster:'0. Global frame', kind:'component', label:'Toast and inline feedback', node:'0.3', scope:'MVP', file:null, spec:'toasts.html', status:'spec', states:[] },
  { cluster:'0. Global frame', kind:'component', label:'State vocabulary', node:'0.4', scope:'MVP', file:null, spec:'state-vocabulary.html', status:'spec', states:[] },

  { cluster:'1. Sign in', label:'Sign in through SSO', node:'1.1', scope:'MVP', file:'sign-in.html', spec:'sign-in.html', status:'built', states:[
    { label:'Loading: the provider answers', node:'1.2', file:'sign-in-loading.html' },
    { label:'Error: authentication failed', node:'1.3', file:'sign-in-error.html' },
    { label:'Error: no workspace for this address', node:'1.3', file:'sign-in-error-domain.html' },
    { label:'Error: the provider did not answer', node:'1.3', file:'sign-in-error-provider.html' },
    { label:'Signed out', node:'0.3', file:'sign-in-signed-out.html' }
  ] },

  { cluster:'2. The number card', label:'The number card', node:'2.1', scope:'MVP', file:'number-card.html', spec:'number-card.html', status:'built', flow:1, states:[
    { label:'Loading: the value is queried', node:'2.2', file:'number-card-loading.html' },
    { label:'Source is down', node:'2.4', file:'number-card-source-down.html' },
    { label:'The query no longer runs', node:'2.4', file:'number-card-query-error.html' },
    { label:'Definition changed', node:'2.5', file:'number-card-definition-changed.html' },
    { label:'Empty: nothing returned', node:'2.6', file:'number-card-empty.html' },
    { label:'Later than expected', node:'2.3', file:'number-card-overdue.html' },
    { label:'Signed in analyst', node:'2.1', file:'number-card-analyst.html' },
    { label:'Source down and changed', node:'2.4 + 2.5', file:'number-card-down-and-changed.html' },
    { label:'Empty and changed', node:'2.6 + 2.5', file:'number-card-empty-and-changed.html' },
    { label:'Later than expected and changed', node:'2.3 + 2.5', file:'number-card-overdue-and-changed.html' },
    { label:'No time of its data', node:'2.3', file:'number-card-untimed.html' },
    { label:'Only the query changed', node:'2.5', file:'number-card-query-changed.html' },
    { label:'Only the source changed', node:'2.5', file:'number-card-source-changed.html' },
    { label:'Changed more than once', node:'2.5', file:'number-card-changed-twice.html' },
    { label:'Offline with the card open', node:'2.1', file:'number-card-offline.html' },
    { label:'Analyst, 30 days after a change', node:'2.1', file:'number-card-analyst-changed.html' },
    { label:'Analyst, the source is down', node:'2.4', file:'number-card-analyst-down.html' },
    { label:'Not readable without an account', node:'2.9', file:null, deferred:true },
    { label:'Owner named, no value', node:'2.10', file:null, deferred:true }
  ] },
  { cluster:'2. The number card', label:'Where this number came from', node:'2.7', scope:'MVP', file:'source-layer.html', spec:'source-layer.html', status:'built', flow:1, states:[
    { label:'Open while the source is down', node:'2.7', file:'source-layer-source-down.html' },
    { label:'On a card later than expected', node:'2.7', file:'source-layer-overdue.html' },
    { label:'On a card whose definition changed', node:'2.7', file:'source-layer-definition-changed.html' },
    { label:'On an empty card', node:'2.7', file:'source-layer-empty.html' },
    { label:'On a card down and changed', node:'2.7', file:'source-layer-down-and-changed.html' },
    { label:'On a card empty and changed', node:'2.7', file:'source-layer-empty-and-changed.html' },
    { label:'Open on a bare URL', node:'2.7', file:'source-layer-bare-url.html' },
    { label:'On a card with no time of its data', node:'2.7', file:'source-layer-untimed.html' },
    { label:'Open with restricted visibility', node:'2.7', file:null, deferred:true }
  ] },
  { cluster:'2. The number card', label:'Send this number', node:'2.8', scope:'MVP', file:'send.html', spec:'send.html', status:'built', flow:1, states:[
    { label:'Copied', node:'0.3', file:'send-copied.html' },
    { label:'Clipboard unavailable', node:'2.8', file:'send-clipboard-unavailable.html' },
    { label:'Sending a card that is down', node:'2.8', file:'send-source-down.html' },
    { label:'On a card later than expected', node:'2.8', file:'send-overdue.html' },
    { label:'On a card whose definition changed', node:'2.8', file:'send-definition-changed.html' },
    { label:'On an empty card', node:'2.8', file:'send-empty.html' },
    { label:'On a card down and changed', node:'2.8', file:'send-down-and-changed.html' },
    { label:'On a card empty and changed', node:'2.8', file:'send-empty-and-changed.html' }
  ] },

  { cluster:'3. Sources', label:'Sources', node:'3.1', scope:'MVP', file:'sources.html', spec:'sources.html', status:'built', states:[
    { label:'Empty: no sources connected', node:'3.5', file:'sources-empty.html' },
    { label:'A source was deleted', node:'3.1', file:'sources-deleted.html' }
  ] },
  { cluster:'3. Sources', label:'Connect a source', node:'3.2', scope:'MVP', file:'connect-source.html', spec:'connect-source.html', status:'built', states:[
    { label:'Loading: testing the connection', node:'3.3', file:'connect-source-testing.html' },
    { label:'Connected: the test passed', node:'3.3', file:'connect-source-connected.html' },
    { label:'Error: connection failed', node:'3.4', file:'connect-source-error.html' },
    { label:'Replacing the saved key', node:'3.2', file:'connect-source-replacing-key.html' },
    { label:'A source that exists', node:'3.2', file:'connect-source-existing.html' },
    { label:'A source that exists and is down', node:'3.2', file:'connect-source-existing-down.html' },
    { label:'BigQuery: a new source', node:'3.2', file:'connect-source-bigquery.html' },
    { label:'BigQuery: testing', node:'3.3', file:'connect-source-testing-bigquery.html' },
    { label:'BigQuery: the test passed', node:'3.3', file:'connect-source-connected-bigquery.html' },
    { label:'BigQuery: sign-in refused', node:'3.4', file:'connect-source-error-bigquery.html' },
    { label:'BigQuery: the test was stopped', node:'3.3', file:'connect-source-stopped-bigquery.html' },
    { label:'Postgres: a new source', node:'3.2', file:'connect-source-postgres.html' },
    { label:'Error: the host was not reached', node:'3.4', file:'connect-source-error-host.html' },
    { label:'Error: the database is not visible', node:'3.4', file:'connect-source-error-database.html' },
    { label:'The test was stopped', node:'3.3', file:'connect-source-stopped.html' },
    { label:'A source that no metric reads from', node:'3.2', file:'connect-source-unused.html' },
    { label:'Deleting a source', node:'3.2', file:'connect-source-delete.html' }
  ] },

  { cluster:'4. Registry and definition', label:'Metric registry', node:'4.1', scope:'MVP', file:'metric-registry.html', spec:'metric-registry.html', status:'built', states:[
    { label:'Empty: no metrics yet', node:'4.2', file:'metric-registry-empty.html' },
    { label:'Search results', node:'4.3', file:'metric-registry-search.html' },
    { label:'Search found nothing', node:'4.3', file:'metric-registry-search-none.html' },
    { label:'A metric was just saved', node:'0.3', file:'metric-registry-saved.html' },
    { label:'The first metric was saved', node:'4.1', file:'metric-registry-first.html' },
    { label:'A metric was deleted', node:'4.1', file:'metric-registry-deleted.html' },
    { label:'Every state of a row', node:'4.1', file:'metric-registry-states.html' },
    { label:'Error: the metrics did not load', node:'4.1', file:'metric-registry-unreachable.html' }
  ] },
  { cluster:'4. Registry and definition', label:'Define a metric', node:'4.4', scope:'MVP', file:'define-metric.html', spec:'define-metric.html', status:'built', states:[
    { label:'Loading: the definition runs', node:'4.5', file:'define-metric-running.html' },
    { label:'The query was stopped', node:'4.5', file:'define-metric-stopped.html' },
    { label:'The query returned a value', node:'4.5', file:'define-metric-ran.html' },
    { label:'Error: the definition does not run', node:'4.6', file:'define-metric-error.html' },
    { label:'Error: the source did not answer', node:'4.6', file:'define-metric-error-source.html' },
    { label:'Error: more than one value', node:'4.6', file:'define-metric-error-values.html' },
    { label:'The query returned nothing', node:'4.6', file:'define-metric-ran-empty.html' },
    { label:'Editing, previous version retained', node:'4.7', file:'define-metric-editing.html' },
    { label:'Editing, only the query changed', node:'4.7', file:'define-metric-editing-query.html' },
    { label:'Editing, only the source changed', node:'4.7', file:'define-metric-editing-source.html' },
    { label:'Deleting, the confirmation', node:'4.4', file:'define-metric-delete.html' },
    { label:'Offline, the metric is not saved', node:'0.3', file:'define-metric-offline.html' },
    { label:'The metric was not deleted', node:'0.3', file:'define-metric-editing-failed.html' }
  ] },

  { cluster:'5. Workspace', label:'Workspace and people', node:'5.1', scope:'ПОТІМ', file:'workspace.html', spec:'workspace.html', status:'built', states:[
    { label:'The last administrator', node:'5.1', file:'workspace-last-admin.html' },
    { label:'Invitation pending', node:'5.1', file:'workspace-invitation-pending.html' },
    { label:'No seats left', node:'5.1', file:'workspace-no-seats.html' },
    { label:'Error: the address cannot be invited', node:'5.1', file:'workspace-invite-error.html' },
    { label:'Removing a person', node:'5.1', file:'workspace-remove.html' },
    { label:'Removing an owner of metrics', node:'5.1', file:'workspace-remove-owner.html' },
    { label:'A person was removed', node:'0.3', file:'workspace-removed.html' },
    { label:'A role was changed', node:'0.3', file:'workspace-role-changed.html' }
  ] },
  { cluster:'5. Workspace', label:'Plan and seats', node:'5.2', scope:'ПОТІМ', file:'plan-and-seats.html', spec:'workspace.html', status:'built', states:[] },

  { cluster:'6. Public surface', label:'Product page', node:'6.1', scope:'MVP', file:'product-page.html', spec:'product-page.html', status:'built', states:[
    { label:'Signed in, analyst', node:'6.1', file:'product-page-analyst.html' },
    { label:'Signed in, no workspace', node:'6.1', file:'product-page-no-workspace.html' },
    { label:'The live card cannot load', node:'2.4', file:'product-page-card-down.html' }
  ] },
  { cluster:'6. Public surface', label:'Privacy policy', node:'6.5', scope:'MVP', file:'privacy.html', spec:'legal-and-content.html', status:'built', states:[] },
  { cluster:'6. Public surface', label:'Terms of service', node:'6.6', scope:'MVP', file:'terms.html', spec:'legal-and-content.html', status:'built', states:[] },
  { cluster:'6. Public surface', label:'Trust and security', node:'6.2', scope:'ПОТІМ', file:'trust-security.html', spec:'trust-security.html', status:'built', states:[
    { label:'A document is requested', node:'6.2', file:'trust-security-document.html' },
    { label:'Request sent', node:'0.3', file:'trust-security-sent.html' }
  ] },
  { cluster:'6. Public surface', label:'Pricing', node:'6.3', scope:'ПОТІМ', file:'pricing.html', spec:'pricing.html', status:'built', states:[] },
  { cluster:'6. Public surface', label:'Documentation', node:'6.4', scope:'ПОТІМ', file:'documentation.html', spec:'legal-and-content.html', status:'built', states:[] },
  { cluster:'6. Public surface', label:'Support and contact', node:'6.7', scope:'ПОТІМ', file:'support.html', spec:'legal-and-content.html', status:'built', states:[
    { label:'Message sent', node:'0.3', file:'support-sent.html' },
    { label:'Ask for a workspace', node:'6.7', file:'support-workspace.html' },
    { label:'Request for a workspace sent', node:'0.3', file:'support-workspace-sent.html' }
  ] },

  { cluster:'7. System nodes', label:'404', node:'7.1', scope:'MVP', file:'error-404.html', spec:'system-pages.html', status:'built', states:[
    { label:'Signed in, the analyst rendering', node:'7.1', file:'error-404-signed-in.html' }
  ] },
  { cluster:'7. System nodes', label:'500', node:'7.2', scope:'MVP', file:'error-500.html', spec:'system-pages.html', status:'built', states:[] },
  { cluster:'7. System nodes', label:'Maintenance', node:'7.3', scope:'ПОТІМ', file:'maintenance.html', spec:'system-pages.html', status:'built', states:[] },
  { cluster:'7. System nodes', label:'Cookie notice', node:'7.4', scope:'ПОТІМ', file:'cookie-notice.html', spec:'system-pages.html', status:'built', states:[] }
];

/* The flows of the product, from ia/docs/flows.md. Screens are named by node so that a
   renamed file never has to be chased through two files. */
window.WF_FLOWS = [
  { n:1, label:'Flow 1. The main job: how far the number can be trusted',
    note:'The reader. Assembled first, and it is the flow this stage starts from.',
    nodes:['2.1','2.7','2.8'] },
  { n:2, label:'Flow 2. R1: who is answerable',
    note:'The same card. The job closes on the attribution line, with a contact when the owner gave one.',
    nodes:['2.1'] },
  { n:3, label:'Flow 3. R4: an old figure does not travel as a current one',
    note:'The same card again, entered from a link that carries the moment it was read.',
    nodes:['2.1'] },
  { n:4, label:"Flow 4. R5: the definition stops living in somebody's head",
    note:'The analyst. Six screens, three loadings and three recoverable errors. Step 8 round.',
    nodes:['1.1','3.2','3.1','4.1','4.4','2.8'] }
];

/* Global components, node 0.2 and the ones that follow it. A screen carries a
   placeholder and this file fills it, so that twenty screens do not carry twenty
   editions of the same footer. The header of the analyst's screens (node 0.1) becomes a
   component here when the first analyst screen exists, and not before: a renderer with
   no caller is a thing invented ahead of its need. */
window.WF_GLOBALS = {
  /* Node 0.1, the analyst's header. The reader never sees it: their guest column in the
     node's state matrix is empty on purpose, and that is the largest single decision in
     this IA. Two destinations, no hamburger, no bottom tab bar, and the account corner
     carries sign out only, because cluster 5 is ПОТІМ and a menu may not offer routes to
     nodes that do not exist in the current scope. It is built to take them unchanged. */
  header: function (mount) {
    function target(node, label, cls) {
      var s = (window.WF_NAV || []).filter(function (x) { return x.node === node; })[0];
      var e;
      if (s && s.file) {
        e = document.createElement('a');
        e.href = s.file;
        /* Node 0.1 asks the active destination to say so. The panel already does this
           test; the header did not, so every screen looked like every other one. */
        var here = location.pathname.split('/').pop();
        var mine = [s.file].concat((s.states || []).map(function (x) { return x.file; }));
        if (mine.indexOf(here) !== -1) e.setAttribute('aria-current', 'page');
      }
      else { e = document.createElement('span'); e.className = 'wf-pending'; }
      if (cls) e.className = (e.className ? e.className + ' ' : '') + cls;
      e.textContent = label;
      return e;
    }
    var h = document.createElement('header');
    h.className = 'wf-header';
    h.appendChild(target('4.1', 'Plumb', 'wf-header__mark'));
    var nav = document.createElement('nav');
    nav.className = 'wf-header__nav';
    nav.appendChild(target('4.1', 'Metrics'));
    nav.appendChild(target('3.1', 'Sources'));
    h.appendChild(nav);
    /* Settled in the IA at stage 04, and this is the render of that decision. Node 0.1
       carries a ROUTE to the registry's search; the field itself belongs to node 4.1,
       because state 4.3 needs the query visible in the field it searches with and a
       global component that takes no arguments cannot hold one. One tap from any analyst
       screen, which is what this node meant by a persistent affordance. */
    h.appendChild(target('4.1', 'Search', 'wf-header__search-route'));

    var account = document.createElement('details');
    account.className = 'wf-header__account';
    var who = document.createElement('summary');
    who.textContent = 'Dana R.';
    account.appendChild(who);
    var menu = document.createElement('div');
    menu.className = 'wf-header__menu';
    var out = document.createElement('a');
    out.href = 'sign-in.html';
    out.textContent = 'Sign out';
    menu.appendChild(out);
    account.appendChild(menu);
    h.appendChild(account);
    mount.appendChild(h);
  },

  /* The public bar, node 6.1. Eight public pages had no way back to the product and no way
     in until the audit of 2026-12-24. One component, so they cannot drift apart. */
  publicbar: function (mount) {
    var b = document.createElement('header');
    b.className = 'pp-bar';
    var m = document.createElement('a');
    m.className = 'pp-bar__mark'; m.href = 'product-page.html'; m.textContent = 'Plumb';
    var i = document.createElement('a');
    i.className = 'wf-btn wf-btn--quiet'; i.href = 'sign-in.html'; i.textContent = 'Sign in';
    b.appendChild(m); b.appendChild(i);
    mount.appendChild(b);
  },

  /* Node 0.2 defines THREE footer variants and the mount says which one it wants through
     data-variant. The fan-out found this the hard way: six screens in a row either shipped
     the reader's trust line under an analyst's settings form or refused to render a footer
     at all. A component that knows one variant is a component that lies on two thirds of
     the product.

       minimal  the reader's card and its states. Trust line, and the three routes a
                stranger may need. The only footer a reader ever sees
       app      behind sign-in. The bottom line only: the analyst has navigation and does
                not need a second one
       full     the public surface. Trust strip, link columns, the bottom line

     Every target is a LINK when that screen exists in the registry and TEXT when it does
     not, which is the IA rule about navigational elements applied automatically rather
     than remembered by hand. */
  footer: function (mount, variant) {
    variant = variant || mount.getAttribute('data-variant') || 'minimal';

    function target(node, label) {
      var s2 = (window.WF_NAV || []).filter(function (x) { return x.node === node; })[0];
      var e;
      if (s2 && s2.file) { e = document.createElement('a'); e.href = s2.file; }
      else { e = document.createElement('span'); e.className = 'wf-pending'; }
      e.textContent = label;
      return e;
    }
    function line(text, cls) {
      var e = document.createElement('span');
      if (cls) e.className = cls;
      e.textContent = text;
      return e;
    }
    /* Node 0.2: the link columns collapse into accordions on a phone, collapsed rather
       than removed, so the links stay in the document and stay crawlable. */
    function column(title, targets) {
      var c = document.createElement('details');
      c.className = 'wf-footer__col';
      if (window.matchMedia('(min-width:700px)').matches) c.open = true;
      var t = document.createElement('summary');
      t.className = 'wf-caps';
      t.textContent = title;
      c.appendChild(t);
      targets.forEach(function (x) { c.appendChild(target(x[0], x[1])); });
      return c;
    }

    var f = document.createElement('footer');
    f.className = 'wf-footer wf-footer--' + variant;

    if (variant === 'app') {
      f.appendChild(line('Plumb'));
      f.appendChild(line('2026'));
      mount.appendChild(f);
      return;
    }

    /* One sentence for every page, set at stage 05. The earlier version claimed "this
       number was queried" on every card, and four card states show no number. This one
       is true with a number, without one, and on a page that has no card at all. */
    f.appendChild(line('Plumb keeps no copy of the data. ' +
                       'Every number is queried from its source when the card is opened.'));

    if (variant === 'full') {
      var cols = document.createElement('div');
      cols.className = 'wf-footer__cols';
      cols.appendChild(column('Product', [['6.1', 'What Plumb is'], ['6.3', 'Pricing'], ['6.4', 'Documentation']]));
      cols.appendChild(column('Trust and legal', [['6.2', 'Trust and security'], ['6.5', 'Privacy'], ['6.6', 'Terms']]));
      cols.appendChild(column('Support', [['6.7', 'Support and contact']]));
      f.appendChild(cols);
      f.appendChild(line('Plumb, 2026'));
    } else {
      var links = document.createElement('span');
      links.className = 'wf-footer__links';
      [['6.1', 'What Plumb is'], ['6.5', 'Privacy'], ['6.6', 'Terms']].forEach(function (t) {
        links.appendChild(target(t[0], t[1]));
      });
      f.appendChild(links);
    }
    mount.appendChild(f);
  }
};

(function () {
  var NAV = window.WF_NAV || [];
  var headerMount = document.getElementById('wf-header');
  if (headerMount) window.WF_GLOBALS.header(headerMount);
  var footerMount = document.getElementById('wf-footer');
  if (footerMount) window.WF_GLOBALS.footer(footerMount);
  var barMount = document.getElementById('wf-publicbar');
  if (barMount) window.WF_GLOBALS.publicbar(barMount);
  var here = (location.pathname.split('/').pop() || '');

  /* Who opened this page. Prototype plumbing, and it exists so that one state is one file:
     the card, its source section and its send dialog are the same for the reader and the
     analyst, and the running and error states are the same for a new metric and a saved
     one. The context comes from the body of the page that starts it, travels in ?ctx=, and
     switches the elements that carry data-wf-when. */
  var FAMILY = { analyst:/^(number-card|source-layer|send)(-|\.)/,
                 edit:/^(define-metric-(running|stopped|ran|error|delete|editing)[a-z-]*|connect-source-(testing|connected|error|stopped)[a-z-]*)\./ };
  var ctx = document.body.getAttribute('data-wf-ctx') ||
            new URLSearchParams(location.search).get('ctx') || '';
  if (!FAMILY.hasOwnProperty(ctx)) ctx = '';
  document.querySelectorAll('[data-wf-when]').forEach(function (e) {
    var w = e.getAttribute('data-wf-when');
    e.hidden = w === 'new' ? ctx === 'edit' : w !== ctx;
  });
  if (ctx) {
    document.querySelectorAll('main a[href], .wf-routes a[href]').forEach(function (a) {
      var h = a.getAttribute('href');
      if (FAMILY[ctx].test(h) && h.indexOf('?') === -1) a.setAttribute('href', h + '?ctx=' + ctx);
    });
    document.querySelectorAll('main form[action]').forEach(function (f) {
      if (ctx === 'edit' && f.hasAttribute('data-wf-edit-action')) f.setAttribute('action', f.getAttribute('data-wf-edit-action'));
      if (!FAMILY[ctx].test(f.getAttribute('action'))) return;
      var i = document.createElement('input');
      i.type = 'hidden'; i.name = 'ctx'; i.value = ctx; f.appendChild(i);
    });
  }

  function byCluster(){
    var order = [], map = {};
    NAV.forEach(function(s){
      if (!map[s.cluster]) { map[s.cluster] = []; order.push(s.cluster); }
      map[s.cluster].push(s);
    });
    return order.map(function(c){ return { cluster:c, screens:map[c] }; });
  }
  function pagesOf(s){
    var n = s.file ? 1 : 0;
    (s.states || []).forEach(function(st){ if (st.file) n++; });
    return n;
  }
  function currentScreen(){
    var found = null;
    NAV.forEach(function(s){
      if (s.file === here) found = found || s;
      (s.states || []).forEach(function(st){ if (st.file === here) found = found || s; });
    });
    return found;
  }
  function el(tag, cls, text){
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }
  function link(href, cls, text){
    var a = el(href ? 'a' : 'span', cls, text);
    if (href) a.href = href;
    return a;
  }

  /* A. The wireframe only side panel, on the screens themselves. Four blocks: a header
     that answers "where am I and which version of this screen is this", a three level
     tree, states open only under the current screen, and the way out to the IA at the
     bottom as a separate quiet block rather than as an item of the prototype. */
  var panel = document.getElementById('wf-sidebar');
  if (panel) {
    var cur = currentScreen();

    var head = el('div', 'wf-nav-head');
    head.appendChild(link('overview.html', 'wf-nav-back', 'All screens'));
    var badge = el('div');
    badge.appendChild(el('span', 'wf-nav-badge', 'Wireframes'));
    head.appendChild(badge);
    head.appendChild(el('div', 'wf-caps', 'grey clickable prototype'));
    panel.appendChild(head);

    byCluster().forEach(function(group){
      var anyPage = group.screens.some(function(s){ return s.file || (s.states||[]).some(function(st){ return st.file; }); });
      if (!anyPage) return;                       // a cluster with nothing built yet is not a tree branch
      panel.appendChild(el('div', 'wf-nav-cluster', group.cluster));
      group.screens.forEach(function(s){
        if (!s.file && !(s.states||[]).some(function(st){ return st.file; })) return;
        var isCur = (s === cur);
        var a = link(s.file, 'wf-nav-screen' + (s.file === here ? ' is-current' : ''), s.label);
        panel.appendChild(a);
        if (!isCur) return;                       // accordion: states only under the current screen
        panel.appendChild(link(s.file, 'wf-nav-state' + (s.file === here ? ' is-current' : ''), 'Ordinary'));
        (s.states || []).forEach(function(st){
          var cls = 'wf-nav-state' + (st.file === here ? ' is-current' : '') + (st.file ? '' : ' is-planned');
          var label = st.label + (st.file ? '' : (st.deferred ? ', deferred' : ', planned'));
          panel.appendChild(link(st.file, cls, label));
        });
      });
    });

    if (cur && cur.spec) {
      panel.appendChild(link('../ia/' + cur.spec, 'wf-nav-spec', 'IA specification, node ' + cur.node));
    }
  }

  /* Closing a section or a dialog returns to the state you came from, not to the ordinary
     card. Node 2.7 puts it plainly: the back button works and the open state is a real URL
     change. The href stays as the honest fallback for a page opened cold. */
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest ? e.target.closest('a[data-wf-back]') : null;
    if (!a) return;
    var sameOrigin = document.referrer && document.referrer.indexOf(location.origin) === 0;
    if (history.length > 1 && sameOrigin) { e.preventDefault(); history.back(); }
  });

  /* B. The hub. Flow entries, then the coverage map of the whole product. */
  var flowsMount = document.getElementById('wf-flows');
  if (flowsMount) {
    (window.WF_FLOWS || []).forEach(function(f){
      var box = el('article', 'wf-flow');
      box.appendChild(el('h3', null, f.label));
      box.appendChild(el('p', 'wf-muted', f.note));
      var row = el('div', 'wf-flow-screens');
      f.nodes.forEach(function(node){
        var s = NAV.filter(function(x){ return x.node === node; })[0];
        if (!s) return;
        var chip = el('div', 'wf-flow-screen');
        chip.appendChild(link(s.file, 'wf-flow-name' + (s.file ? '' : ' is-spec'), s.node + ' ' + s.label));
        var chips = el('div', 'wf-chips');
        if (s.file) chips.appendChild(link(s.file, 'wf-chip', 'Ordinary'));
        (s.states || []).forEach(function(st){
          if (st.file) chips.appendChild(link(st.file, 'wf-chip', st.label));
          else chips.appendChild(el('span', 'wf-chip is-spec', st.label + (st.deferred ? ', deferred' : '')));
        });
        if (!chips.children.length) chips.appendChild(el('span', 'wf-chip is-spec', 'specified, not drawn'));
        chip.appendChild(chips);
        row.appendChild(chip);
      });
      box.appendChild(row);
      flowsMount.appendChild(box);
    });
  }

  var covMount = document.getElementById('wf-coverage');
  if (covMount) {
    var built = 0, spec = 0, pages = 0;
    byCluster().forEach(function(group){
      var sec = el('section', 'wf-cov-group');
      sec.appendChild(el('h3', 'wf-caps', group.cluster));
      var grid = el('div', 'wf-cov-grid');
      group.screens.forEach(function(s){
        var n = pagesOf(s);
        pages += n;
        if (n) built++; else spec++;
        var cell = el('div', 'wf-cov' + (n ? ' is-built' : ' is-spec'));
        var head = el('div', 'wf-cov-head');
        head.appendChild(el('span', 'wf-cov-node', s.node));
        head.appendChild(el('span', 'wf-cov-scope', s.scope));
        cell.appendChild(head);
        cell.appendChild(s.file ? link(s.file, 'wf-cov-name', s.label) : el('span', 'wf-cov-name', s.label));
        cell.appendChild(el('div', 'wf-cov-meta', n ? (n + (n === 1 ? ' page' : ' pages')) : 'IA only'));
        grid.appendChild(cell);
      });
      sec.appendChild(grid);
      covMount.appendChild(sec);
    });
    var count = document.getElementById('wf-count');
    if (count) count.textContent =
      built + (built === 1 ? ' screen' : ' screens') + ' built, ' +
      pages + (pages === 1 ? ' page' : ' pages') + ', ' +
      spec + ' still specification only';
  }
})();
