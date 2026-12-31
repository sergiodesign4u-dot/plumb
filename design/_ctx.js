/* Who opened the page. Same rule as wireframes/_nav.js: the card family is shared by the reader and the signed-in analyst,
   the running and error states by a new record and a saved one. The context travels in ?ctx=. */
(function () {
  var FAMILY = { analyst: /^(number-card|source-layer|send)(-|\.)/, edit: /^(define-metric-(running|stopped|ran|error|delete|editing|offline)[a-z-]*|connect-source-(testing|connected|error|stopped|replacing)[a-z-]*)\./ };
  var ctx = document.body.getAttribute('data-wf-ctx') || new URLSearchParams(location.search).get('ctx') || '';
  if (!FAMILY.hasOwnProperty(ctx)) ctx = '';
  document.querySelectorAll('[data-wf-when]').forEach(function (e) { var w = e.getAttribute('data-wf-when'); e.hidden = w === 'new' ? ctx === 'edit' : w !== ctx; });
  if (!ctx) return;
  if (ctx === 'edit') document.querySelectorAll('[data-wf-edit-value]').forEach(function (e) { e.value = e.getAttribute('data-wf-edit-value'); });
  document.querySelectorAll('.page a[href]').forEach(function (a) {
    var h = a.getAttribute('href');
    if (FAMILY[ctx].test(h) && !/[?&]ctx=/.test(h)) a.setAttribute('href', h + (h.indexOf('?') < 0 ? '?' : '&') + 'ctx=' + ctx);
  });
  document.querySelectorAll('main form[action]').forEach(function (f) {
    if (ctx === 'edit' && f.hasAttribute('data-wf-edit-action')) f.setAttribute('action', f.getAttribute('data-wf-edit-action'));   /* a saved source goes back to the list of sources, node 3.2 */
    if (!FAMILY[ctx].test(f.getAttribute('action'))) return;
    var i = document.createElement('input'); i.type = 'hidden'; i.name = 'ctx'; i.value = ctx; f.appendChild(i);
  });
})();

/* The first source of a workspace leads to the empty registry, any other one back to the list, node 3.2. The empty list of sources says which it is. */
(function () {
  var here = location.pathname.split('/').pop(), f = document.querySelector('main form[data-wf-edit-action]'), none = '';
  try {
    if (/^sources-empty/.test(here)) sessionStorage.setItem('plumb.nosource', '1');
    if (/^(sources|sources-deleted|metric-registry|metric-registry-empty)\.html/.test(here)) sessionStorage.removeItem('plumb.nosource');
    none = sessionStorage.getItem('plumb.nosource');
  } catch (e) {}
  if (f && !none && /^connect-source-connected/.test(here)) f.setAttribute('action', f.getAttribute('data-wf-edit-action'));

  /* BigQuery is down until a person tests it and saves it, node 3.1. The list then says when it last ran, and its metrics answer when they are opened, _metrics.js. */
  if (f && /^connect-source-connected-bigquery/.test(here)) f.addEventListener('submit', function () { if (!/^sources/.test(f.getAttribute('action'))) return; try { sessionStorage.setItem('plumb.repaired', sessionStorage.getItem('plumb.repaired') || ','); } catch (e) {} });
  var q = new URLSearchParams(location.search), main = document.querySelector('main'), up = '', news = '';
  try { up = sessionStorage.getItem('plumb.repaired') || ''; } catch (e) {}
  if (here === 'sources.html' && up) main.querySelectorAll('a[href^="connect-source-existing-down"]').forEach(function (a) {
    var c = a.closest('.list-row').querySelector('.list__state'), t = c.querySelector('.tape');
    a.href = 'connect-source-connected-bigquery.html?ctx=edit';
    t.setAttribute('data-state', up.length > 1 ? '' : 'late'); if (up.length > 1) t.removeAttribute('data-state');
    c.replaceChildren('Last successful run: ' + (up.length > 1 ? '2:05 PM, 20 minutes ago' : '7:40 AM'), t);
  });
  if (here === 'sources.html' && q.get('name')) news = q.get('name') + ' is saved.';
  if (here === 'metric-registry.html' && q.get('role') === 'analyst') news = 'You are now an Analyst.';   /* node 5.1: an analyst has no way into People */
  if (news) { var p = document.createElement('p'); p.className = 'toast toast--strip'; p.setAttribute('role', 'status'); main.prepend(p); setTimeout(function () { p.textContent = news; }, 60); p.textContent = '\u00a0'; }
})();

/* A control that is blocked but can be reached by the keyboard, so its reason is read out: it does nothing. */
['click', 'mousedown', 'keydown'].forEach(function (k) {
  document.addEventListener(k, function (e) {
    var c = e.target.closest ? e.target.closest('[aria-disabled=true]') : null;
    if (c && !(k === 'keydown' && e.key === 'Tab')) { e.preventDefault(); if (k === 'mousedown') c.focus(); }
  });
});
document.addEventListener('submit', function (e) { if (e.target.querySelector('[type=submit][aria-disabled=true]')) e.preventDefault(); });

/* The drawing over a form names the source that is chosen in it, after a return to the page too: the browser puts the choice back without a word. */
(function () {
  var name = document.querySelector('.connection:not(.connection--lost) b');
  if (!name) return;
  var say = function () {
    var r = document.querySelector('[name=warehouse]:checked'), s = document.querySelector('main select[name=source]');
    var t = r ? r.parentNode.textContent : s && s.selectedIndex >= 0 ? s.options[s.selectedIndex].text.split(',')[0] : '';
    if (t.trim()) name.textContent = t.trim();
  };
  document.addEventListener('change', say); window.addEventListener('pageshow', say);
})();

/* The page before this one, for the return of focus. A browser may refuse storage: then the referrer has to do. */
var back = {
  keep: function () { try { sessionStorage.setItem('plumb.back', location.pathname + location.search); } catch (e) {} },
  /* a page the browser kept in memory gets its focus back by itself, and this script does not run on it again: the note must not wait for the next page */
  take: function () { var p = ''; try { p = sessionStorage.getItem('plumb.back') || ''; sessionStorage.removeItem('plumb.back'); } catch (e) {} return p; }
};
window.addEventListener('pageshow', function (e) { if (e.persisted) back.take(); });

/* Close returns to the state you came from. Same rule as wireframes/_nav.js. */
document.addEventListener('click', function (e) {
  var a = e.target.closest ? e.target.closest('a[data-wf-back]') : null;
  if (!a) return;
  var from = '';
  if (/\/send/.test(document.referrer)) try { from = sessionStorage.getItem('plumb.from') || ''; } catch (x) {}   /* the dialog has been here: back to the page that opened the section */
  if (from) { e.preventDefault(); back.keep(); location.href = from; return; }
  if (/\/(number-card-loading\.|send)/.test(document.referrer)) return;   /* the number has come by now: the link itself leads to the right card */
  if (a && history.length > 1 && document.referrer.indexOf(location.origin) === 0) { e.preventDefault(); back.keep(); history.back(); }
});

/* The page that opened the source section, for the way back after the send dialog. Not the loading card: its number has come by then. */
document.addEventListener('click', function (e) {
  var a = e.target.closest ? e.target.closest('a[href^=source-layer]') : null;
  if (a) try { sessionStorage.setItem('plumb.from', /\/number-card-loading\./.test(location.pathname) ? '' : location.href); } catch (x) {}
});

/* The dialog closes to the open source section when it was opened from there. */
document.addEventListener('click', function (e) {
  var a = e.target.closest ? e.target.closest('a[href^=send]') : null;
  if (a && !a.closest('.dialog')) try { sessionStorage.setItem('plumb.opener', /\/source-layer/.test(location.pathname) ? location.href : ''); } catch (x) {}
});

/* The send dialog, node 2.8: focus stays inside, Escape closes, focus returns to the button that opened it. */
(function () {
  var d = document.querySelector('.dialog');
  if (!d) {
    var from = back.take() || document.referrer, b;   /* after history.back() the referrer is an older page */
    if (/\/send[^/]*$/.test(from)) b = document.querySelector('.card > .actions a');
    if (/\/source-layer[^/]*$/.test(from)) b = document.querySelector('.card .source-line a');
    if (/\/(define-metric|connect-source)-delete[^/]*$/.test(from)) b = document.querySelector('.btn--danger');
    if (/\/workspace-remove.*role=analyst/.test(from)) b = document.querySelector('.members__role select');   /* the first row is the person who is signed in */
    else if (/\/workspace-remove[^/]*$/.test(from)) { var gone = /person=([\w-]+)/.exec(from); b = [].filter.call(document.querySelectorAll('.members__act a'), function (a) { return gone && a.href.indexOf('person=' + gone[1] + '&') > 0; })[0]; }
    if (b) { b.focus({ preventScroll: true }); setTimeout(function () { var q = b.getBoundingClientRect(); if (q.top < 8 || q.bottom > innerHeight - 8) b.scrollIntoView({ block: 'center' }); }, 60); }   /* after the browser has put the page back */
    return;
  }
  var links = [].slice.call(d.querySelectorAll('a[href], [tabindex="0"]'));
  var close = links[links.length - 1], opener = '';
  if (/\/(source-layer|send)/.test(document.referrer)) try { opener = sessionStorage.getItem('plumb.opener') || ''; } catch (e) {}   /* only when this dialog came from there */
  if (opener && /\/send/.test(location.pathname)) close.href = opener;
  window.addEventListener('hashchange', function () { links[0].focus({ preventScroll: true }); });   /* "Link copied" appears, the focus stays on Copy link */
  d.addEventListener('click', function (e) {   /* pressed again: the address is the same and hashchange says nothing. Firefox would still walk to the message and drop the focus, so it does not go */
    var a = e.target.closest('a[href^="#"]'); if (!a) return;
    if (a.hash === location.hash) e.preventDefault();
    setTimeout(function () { links[0].focus({ preventScroll: true }); }, 0);
  });
  document.querySelectorAll('.behind, .crumb, .skip, .header, .footer').forEach(function (e) { e.inert = true; });
  /* a deletion starts on Cancel */
  (d.querySelector('.btn--danger-main, [data-asks]') ? close : links[0]).focus({ preventScroll: true });
  if (!links[0].href) getSelection().selectAllChildren(links[0]);   /* the button cannot copy: the link is selected, so one key copies it */
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') { close.click(); return; }
    if (e.key !== 'Tab') return;
    var edge = e.shiftKey ? links[0] : close;
    if (document.activeElement === edge || links.indexOf(document.activeElement) < 0) { e.preventDefault(); (e.shiftKey ? close : links[0]).focus(); }
  });
})();

/* The source section opens under the card: the page moves until the section is on the screen, and its heading takes the focus. */
(function () {
  var s = document.getElementById('source'), h = s && s.querySelector('h2');
  if (!h || !/\/(number-card|product-page)[^/]*$/.test(document.referrer)) return;
  var show = function () {
    var q = s.getBoundingClientRect(), on = new DOMMatrix(getComputedStyle(s).transform).m42;   /* it is still on its way: count from where it will stand */
    window.scrollTo(0, scrollY + Math.max(0, Math.min(q.bottom - on - innerHeight + 12, q.top - on - 120)));
  };
  h.tabIndex = -1; h.focus({ preventScroll: true }); show();
  if (document.fonts) document.fonts.ready.then(show);
})();

/* A form that came back with an error starts on the control to repair, unless the focus has just been given back to a button. The banner is read out as an alert. */
(function () {
  var bad = document.querySelector('main [aria-invalid=true], main .secret--error .btn');
  if (!bad || document.querySelector('.dialog') || document.activeElement !== document.body) return;
  bad.focus({ preventScroll: true });
  var row = bad.closest('.field-row') || bad, why = document.querySelector('main .banner[role=alert]');
  /* the reason and the control on one screen where they fit, below the header and above the row of buttons that may hold to the bottom. Otherwise the control: its own message names the reason too */
  var bar = document.querySelector('.header'), top = (bar ? bar.offsetHeight : 0) + 12, end = document.querySelector('main .actions--sticky');
  var room = innerHeight - top - 12 - (end && getComputedStyle(end).position === 'sticky' ? end.offsetHeight : 0);
  if (why && row.getBoundingClientRect().bottom - why.getBoundingClientRect().top <= room) window.scrollTo(0, scrollY + why.getBoundingClientRect().top - top);
  else row.scrollIntoView({ block: 'center' });
})();

/* A tried form goes stale when what was tried changes: Save waits for a new run or a new test, nodes 3.3 and 4.7.
   A saved source has nothing to save yet: there only its line goes back to dashes, because nobody tested what is typed now. */
(function () {
  var f = document.querySelector('main form.form'), why = document.querySelector('.actions__why[hidden]');
  var save = why && why.parentNode.querySelector('[type=submit]');
  var line = document.querySelector('.connection:is([data-line=on],[data-line=off]):not(.connection--lost)');
  if (!f || !save && !line) return;
  var run = save && [].filter.call(why.parentNode.querySelectorAll('a.btn'), function (b) { return !b.classList.contains('btn--danger'); })[0];
  var tried = [].filter.call(f.elements, function (i) { return /^(query|source|warehouse|user|account|host|port|database|key)$/.test(i.name); });
  var same = function (i) {
    if (i.type === 'radio') return i.checked === i.defaultChecked;
    if (i.options) return [].every.call(i.options, function (o) { return o.selected === o.defaultSelected; }) || !i.querySelector('[selected]') && i.selectedIndex === 0;
    return i.value === i.defaultValue;
  };
  var was = null, live = function () { return tried.every(function (i) { return f.contains(i) && same(i); }) && !f.querySelector('[name=key]'); };
  var undo = function () {   /* everything is again as it was tried: the answer holds */
    if (!was) return;
    if (line) { line.setAttribute('data-line', was.line); line.className = was.look; if (was.slot !== null) line.querySelector('.connection__value').innerHTML = was.slot; }
    if (was.save) { why.hidden = true; save.removeAttribute('aria-disabled'); save.removeAttribute('aria-describedby'); if (run) run.classList.toggle('btn--main', was.run); }
    was.said.forEach(function (b) { b.hidden = false; }); was = null;
  };
  var stale = function () {
    if (!was) { var v = line && line.querySelector('.connection__value');
      was = { line: line && line.getAttribute('data-line'), look: line && line.className, slot: v ? v.innerHTML : null, save: save && why.hidden, run: run && run.classList.contains('btn--main'), said: [].filter.call(document.querySelectorAll('main .banner[role=status]'), function (b) { return !b.hidden; }) }; }
    var at = document.activeElement, y = f.contains(at) ? at.getBoundingClientRect().top : null;
    if (line) { line.setAttribute('data-line', 'none'); line.classList.remove('connection--empty'); }   /* a dashed line: nobody asked what is chosen now */
    var slot = line && line.querySelector('.connection__value');
    if (slot) slot.innerHTML = '<span class="skeleton"></span>';
    var hold = function () { if (y !== null) window.scrollBy(0, at.getBoundingClientRect().top - y); };   /* the field stays under the hand: Safari does not hold the page by itself */
    if (!save || !why.hidden) { hold(); return; }
    if (run) run.classList.add('btn--main');   /* the next step carries the weight, node 3.2 */
    why.hidden = false; save.setAttribute('aria-disabled', 'true'); save.setAttribute('aria-describedby', why.id);
    document.querySelectorAll('main .banner[role=status]').forEach(function (b) { b.hidden = true; });   /* the answer belonged to the old query */
    hold();
  };
  f.addEventListener('input', function (e) { if (tried.indexOf(e.target) >= 0 || e.target.name === 'key') live() ? undo() : stale(); });
  document.addEventListener('plumb:key', function () { if (live()) undo(); });   /* the field of a new key arrives later */
  window.addEventListener('pageshow', function () { if (!tried.every(same)) stale(); });   /* the browser puts the typed text back, and nobody ran it */
})();

/* Replace opens the field for a new key in place of "Set, not shown", and Cancel puts the saved key back, node 3.2. */
document.addEventListener('click', function (e) {
  var b = e.target.closest ? e.target.closest('.secret:not(.secret--open) button') : null;
  if (!b) return;
  var row = b.closest('.field-row'), saved = [].slice.call(row.childNodes), name = row.querySelector('.label').textContent;
  var word = /password/i.test(name) ? 'password' : 'key';
  row.innerHTML = '<label class="label" for="key"></label><div class="secret secret--open"><input class="field" id="key" name="key" type="password" autocomplete="off" required aria-describedby="key-hint"><button class="btn btn--small" type="button">Cancel</button></div><p class="hint" id="key-hint">Nobody can read this ' + word + ' back. Plumb never shows it again.</p>';
  row.firstChild.textContent = name; row.querySelector('input').focus();
  row.querySelector('button').addEventListener('click', function () { row.replaceChildren.apply(row, saved); b.focus(); document.dispatchEvent(new Event('plumb:key')); });
});

/* On a phone the line of documents scrolls sideways: the one that is open is seen whole. */
(function () {
  var a = document.querySelector('.side-list--line [aria-current]'), l = a && a.parentNode;
  if (l && l.scrollWidth > l.clientWidth) l.scrollLeft = a.offsetLeft - l.offsetLeft - 20;
})();

/* A field of spaces is an empty field: the browser then asks for it by itself. */
document.addEventListener('change', function (e) { if (e.target.matches('main [required]') && !e.target.value.trim()) e.target.value = ''; });

/* Another source in the form, node 3.2: its fields come in place of the old ones. The name and the cadence are ours, so they stay as typed. */
(function () {
  var f = document.querySelector('main form'), r = f && f.querySelector('[name=warehouse]:checked');
  if (!r || /-(testing|delete)/.test(location.pathname)) return;
  var shown = f.querySelector('[name=warehouse][checked]').value;
  function swap() {
    var pick = f.querySelector('[name=warehouse]:checked');
    if (pick.value === shown) return;
    shown = pick.value;
    var page = 'connect-source' + (shown === 'snowflake' ? '' : '-' + shown) + '.html';
    fetch(page).then(function (x) { return x.text(); }).then(function (html) {
      if (shown !== pick.value) return;   /* chosen again while this one was on its way */
      var from = new DOMParser().parseFromString(html, 'text/html'), y = pick.getBoundingClientRect().top;
      var rows = function (d) { return [].filter.call(d.querySelectorAll('.form__body > .field-row'), function (q) { return !q.querySelector('#name, #cadence'); }); };
      var name = f.querySelector('#name').closest('.field-row');
      rows(f).forEach(function (q) { q.remove(); });
      rows(from).forEach(function (q) { name.parentNode.insertBefore(document.importNode(q, true), name); });
      f.querySelector('.panel').innerHTML = from.querySelector('.panel').innerHTML;
      document.querySelectorAll('main .banner[role]').forEach(function (b) { b.hidden = true; });   /* the answer belonged to the other source */
      var line = document.querySelector('.connection'), test = f.querySelector('.actions a.btn');
      if (line) line.setAttribute('data-line', 'none');
      if (test) test.setAttribute('href', from.querySelector('form .actions a.btn').getAttribute('href') + (test.getAttribute('href').split('?')[1] ? '?' + test.getAttribute('href').split('?')[1] : ''));
      window.scrollBy(0, pick.getBoundingClientRect().top - y);
    }).catch(function () { location.href = page; });   /* opened as a file: the page of that source */
  }
  f.addEventListener('change', function (e) { if (e.target.name === 'warehouse') swap(); });
  window.addEventListener('pageshow', swap);   /* the browser puts the choice back without a word */
})();

/* Search in the header leads to the field of the registry and puts the cursor in it. */
document.querySelectorAll('.header__route').forEach(function (a) {
  var f = document.querySelector('[type=search]');
  if (!f) { a.hash = 'search'; return; }
  a.addEventListener('click', function (e) { e.preventDefault(); f.focus(); });
  if (location.hash === '#search') f.focus();
});

/* Footer columns are closed on a phone and stay in the document, node 0.2. */
(function () {
  var wide = window.matchMedia('(min-width:43.75rem)');   /* --bp-shell-wide */
  function fold() { document.querySelectorAll('.footer .disclosure').forEach(function (d) { d.open = wide.matches; }); }
  fold(); wide.addEventListener('change', fold);
})();

/* Escape closes the account menu and gives the focus back to its button, node 0.1. */
document.addEventListener('keydown', function (e) {
  var m = e.key === 'Escape' && document.querySelector('.header__account[open]');
  if (m) { m.open = false; m.querySelector('summary').focus(); }
});
