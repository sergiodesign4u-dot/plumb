/* Who opened the card: the reader or the signed-in analyst. Same rule as wireframes/_nav.js, card family only. */
(function () {
  var ctx = document.body.getAttribute('data-wf-ctx') || new URLSearchParams(location.search).get('ctx') || '';
  document.querySelectorAll('[data-wf-when]').forEach(function (e) { e.hidden = e.getAttribute('data-wf-when') !== ctx; });
  if (ctx !== 'analyst') return;
  document.querySelectorAll('main a[href]').forEach(function (a) {
    var h = a.getAttribute('href');
    if (/^(number-card|source-layer|send)(-|\.)/.test(h) && h.indexOf('?') === -1) a.setAttribute('href', h + '?ctx=analyst');
  });
})();

/* Close returns to the state you came from. Same rule as wireframes/_nav.js. */
document.addEventListener('click', function (e) {
  var a = e.target.closest ? e.target.closest('a[data-wf-back]') : null;
  if (a && history.length > 1 && document.referrer.indexOf(location.origin) === 0) { e.preventDefault(); history.back(); }
});

/* The send dialog, node 2.8: focus stays inside, Escape closes, focus returns to the button that opened it. */
(function () {
  var d = document.querySelector('.wf-dialog');
  if (!d) {
    if (/\/send[^/]*$/.test(document.referrer)) {
      var b = document.querySelector('.wf-card > .wf-actions a');
      if (b) b.focus({ preventScroll: true });
    }
    return;
  }
  var links = [].slice.call(d.querySelectorAll('a[href]'));
  var close = links[links.length - 1];
  document.querySelectorAll('.wf-behind, .wf-crumb, .wf-footer').forEach(function (e) { e.inert = true; });
  links[0].focus({ preventScroll: true });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') { close.click(); return; }
    if (e.key !== 'Tab') return;
    var edge = e.shiftKey ? links[0] : close;
    if (document.activeElement === edge || links.indexOf(document.activeElement) < 0) { e.preventDefault(); (e.shiftKey ? close : links[0]).focus(); }
  });
})();
