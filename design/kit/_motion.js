/* The samples of design/kit/motion.html. Showcase only, no screen loads this file. */
(function () {
  var all = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); }, root = document.documentElement;
  var on = function (s, f) { all(s).forEach(function (b) { b.addEventListener('click', function () { f(b); }); }); };
  on('[data-mo-mode]', function (b) {
    var now = !root.classList.contains(b.getAttribute('data-mo-mode'));
    all('[data-mo-mode]').forEach(function (x) { root.classList.remove(x.getAttribute('data-mo-mode')); x.setAttribute('aria-pressed', 'false'); });
    if (now) { root.classList.add(b.getAttribute('data-mo-mode')); b.setAttribute('aria-pressed', 'true'); }
  });
  on('[data-mo-toggle]', function (b) {
    var t = document.getElementById(b.getAttribute('data-mo-toggle')); t.hidden = !t.hidden; b.setAttribute('aria-expanded', !t.hidden);
    var c = !t.hidden && t.querySelector('[data-mo-close]'); if (c) c.focus({ preventScroll: true });
  });
  on('[data-mo-close]', function (b) {
    var id = b.getAttribute('data-mo-close'), o = document.querySelector('[data-mo-toggle=' + id + ']');
    document.getElementById(id).hidden = true; o.setAttribute('aria-expanded', 'false'); o.focus({ preventScroll: true });
  });
  on('[data-mo-number]', function (b) {
    var wait = document.querySelector('[data-mo-wait]'), come = document.querySelector('[data-mo-come]'), tape = document.querySelector('[data-mo-tape]'), there = come.hidden;
    wait.hidden = there; come.hidden = !there; document.querySelector('[data-mo-words]').innerHTML = there ? '<b>Data as of 2:05 PM, 20 minutes ago</b><span>Expected hourly. Queried at 2:25 PM</span>' : '<b>Querying Snowflake</b>'; b.textContent = there ? 'Ask again' : 'Let the number come';
    if (there) { tape.removeAttribute('data-state'); tape.setAttribute('data-run', '2:05'); tape.setAttribute('data-now', '2:25'); }
    else { tape.setAttribute('data-state', 'loading'); tape.removeAttribute('data-run'); tape.removeAttribute('data-now'); }
  });
  on('[data-mo-again-page]', function () { document.querySelector('[data-mo-page]').contentWindow.location.reload(); });
  on('[data-mo-test]', function (b) {
    var to = b.getAttribute('data-mo-test'); document.querySelector('[data-mo-line]').setAttribute('data-line', to);
    all('[data-mo-say]').forEach(function (x) { x.hidden = x.getAttribute('data-mo-say') !== to; });
  });
  on('[data-mo-run]', function (b) { b.closest('.kit-sheet').querySelector('[data-mo-rails]').classList.toggle('is-there'); });
  on('[data-mo-replay]', function (b) { var p = b.closest('.kit-sheet').querySelector('[data-mo-again]'); p.hidden = true; void p.offsetWidth; p.hidden = false; });
})();
