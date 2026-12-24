/* Who opened the page. Same rule as wireframes/_nav.js: the card family is shared by the reader and the signed-in analyst,
   the running and error states by a new record and a saved one. The context travels in ?ctx=. */
(function () {
  var FAMILY = { analyst: /^(number-card|source-layer|send)(-|\.)/, edit: /^(define-metric-(running|ran|error|delete|editing)|connect-source-(testing|connected|error))\./ };
  var ctx = document.body.getAttribute('data-wf-ctx') || new URLSearchParams(location.search).get('ctx') || '';
  if (!FAMILY.hasOwnProperty(ctx)) ctx = '';
  document.querySelectorAll('[data-wf-when]').forEach(function (e) { var w = e.getAttribute('data-wf-when'); e.hidden = w === 'new' ? ctx === 'edit' : w !== ctx; });
  if (!ctx) return;
  document.querySelectorAll('main a[href]').forEach(function (a) {
    var h = a.getAttribute('href');
    if (FAMILY[ctx].test(h) && h.indexOf('?') === -1) a.setAttribute('href', h + '?ctx=' + ctx);
  });
  document.querySelectorAll('main form[action]').forEach(function (f) {
    if (ctx === 'edit' && f.hasAttribute('data-wf-edit-action')) f.setAttribute('action', f.getAttribute('data-wf-edit-action'));
    if (!FAMILY[ctx].test(f.getAttribute('action'))) return;
    var i = document.createElement('input'); i.type = 'hidden'; i.name = 'ctx'; i.value = ctx; f.appendChild(i);
  });
})();

/* The drawing over a form names the source that is chosen in it. */
document.querySelectorAll('[name=warehouse]').forEach(function (r) {
  r.addEventListener('change', function () { document.querySelector('.connection b').textContent = r.parentNode.textContent.trim(); });
});

/* Close returns to the state you came from. Same rule as wireframes/_nav.js. */
document.addEventListener('click', function (e) {
  var a = e.target.closest ? e.target.closest('a[data-wf-back]') : null;
  if (a && history.length > 1 && document.referrer.indexOf(location.origin) === 0) { e.preventDefault(); history.back(); }
});

/* The send dialog, node 2.8: focus stays inside, Escape closes, focus returns to the button that opened it. */
(function () {
  var d = document.querySelector('.dialog');
  if (!d) {
    if (/\/send[^/]*$/.test(document.referrer)) {
      var b = document.querySelector('.card > .actions a');
      if (b) b.focus({ preventScroll: true });
    }
    return;
  }
  var links = [].slice.call(d.querySelectorAll('a[href]'));
  var close = links[links.length - 1];
  document.querySelectorAll('.behind, .crumb, .header, .footer').forEach(function (e) { e.inert = true; });
  /* a deletion starts on Cancel */
  (d.querySelector('.btn--danger-main') ? close : links[0]).focus({ preventScroll: true });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') { close.click(); return; }
    if (e.key !== 'Tab') return;
    var edge = e.shiftKey ? links[0] : close;
    if (document.activeElement === edge || links.indexOf(document.activeElement) < 0) { e.preventDefault(); (e.shiftKey ? close : links[0]).focus(); }
  });
})();

/* Footer columns are closed on a phone and stay in the document, node 0.2. */
if (!window.matchMedia('(min-width:700px)').matches) document.querySelectorAll('.footer .disclosure').forEach(function (d) { d.open = false; });
