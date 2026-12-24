/* design/kit/_nav.js : the one registry of the showcase and the panel of its pages. Own namespace: KIT_NAV, kit-*.
   The hub, overview.html, reads the same registry and carries the project menu, as the hub of UI + Visual does.
   Components join at step 5, in the group of their level. A page lists its parts in window.KIT_SECTIONS. */
window.KIT_NAV = [
  { group: 'Foundations', pages: [
    { file: 'architecture.html', label: 'Rules', blurb: 'Two ladders, names of roles, what a component reads' },
    { file: 'color.html', label: 'Colour', blurb: 'Both themes on real screens, every role, every contrast' },
    { file: 'typography.html', label: 'Typography', blurb: 'Two fonts and the scale of sizes' },
    { file: 'geometry.html', label: 'Geometry', blurb: 'Spaces, corners, controls, the frame of a page' },
    { file: 'signs.html', label: 'Drawn signs', blurb: 'The tape and the signs. Plumb has no icons' }
  ] },
  { group: 'Atoms', pages: [
    { file: 'button.html', label: 'Button', blurb: 'Five looks, three sizes, four states' },
    { file: 'caption.html', label: 'Caption', blurb: 'Names the block under it' },
    { file: 'disclosure.html', label: 'Disclosure', blurb: 'A question that opens in place' },
    { file: 'field.html', label: 'Field', blurb: 'One line, a number, text, a definition, a query' },
    { file: 'label.html', label: 'Field label', blurb: 'The name above a field' },
    { file: 'hint.html', label: 'Hint', blurb: 'Help or an error under a field' },
    { file: 'link.html', label: 'Link', blurb: 'In a sentence or on its own line' },
    { file: 'mark.html', label: 'Mark', blurb: 'Changed, found, late' },
    { file: 'owner-mark.html', label: 'Owner&rsquo;s mark', blurb: 'Initials in three sizes' },
    { file: 'radio.html', label: 'Radio', blurb: 'One of two or three' },
    { file: 'select.html', label: 'Select', blurb: 'One of four or more' },
    { file: 'tape.html', label: 'Tape', blurb: 'The age of a number, drawn' },
    { file: 'value.html', label: 'Value', blurb: 'The number, or why there is none' },
    { file: 'wordmark.html', label: 'Wordmark', blurb: 'Plumb' }
  ] },
  { group: 'Checks', pages: [
    { file: 'pixel-proof.html', label: 'The facts before', blurb: 'Step 1: what the kit held before it was split' },
    { file: 'consolidation.html', label: 'The family, folded', blurb: 'Step 2: 50 components and what was merged' },
    { file: 'kit.html', label: 'Kit of stage 07', blurb: 'The flat kit the coloured screens still use' }
  ] }
];
(function () {
  var host = document.getElementById('kit-panel'), root = document.documentElement;
  if (!host || window.top !== window) return;
  var here = location.pathname.split('/').pop(), wide = matchMedia('(min-width:1000px)');
  function save(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  var h = '<div class="kit-bar"><a class="kit-out" href="overview.html" aria-label="Whole system">←&nbsp;<span>Whole system</span></a><button class="kit-fold" type="button" aria-controls="kit-tree"></button></div>' +
    '<div class="kit-tree" id="kit-tree"><button class="kit-theme" type="button"></button>';
  window.KIT_NAV.forEach(function (g) {
    h += '<p class="kit-group">' + g.group + '</p><ul>';
    g.pages.forEach(function (p) {
      h += '<li><a href="' + p.file + '"' + (p.file === here ? ' aria-current="page"' : '') + '>' + p.label + '</a>';
      if (p.file === here && window.KIT_SECTIONS) h += '<ul>' + window.KIT_SECTIONS.map(function (s) { return '<li><a class="kit-part" href="#' + s[0] + '">' + s[1] + '</a></li>'; }).join('') + '</ul>';
      h += '</li>';
    });
    h += '</ul>';
  });
  host.innerHTML = h + '<p class="kit-foot"><a href="../overview.html">All screens of the product</a><a href="../concept/concept.html">Visual language (Concept)</a><a href="../../index.html">Design process</a></p></div>';
  var fold = host.querySelector('.kit-fold'), theme = host.querySelector('.kit-theme');
  function show(open, keep) {
    root.setAttribute('data-panel', open ? 'open' : 'closed');
    fold.textContent = wide.matches ? (open ? '«' : '»') : (open ? '×' : '≡');
    fold.setAttribute('aria-expanded', open); fold.setAttribute('aria-label', open ? 'Hide the list of pages' : 'Show the list of pages');
    if (keep && wide.matches) save('plumb-panel', open ? 'open' : 'closed');
  }
  function flip() { show(root.getAttribute('data-panel') !== 'open', true); }
  function paint() { var dark = root.getAttribute('data-theme') === 'dark'; theme.textContent = dark ? 'Theme: dark' : 'Theme: light'; theme.setAttribute('aria-pressed', dark); }
  fold.addEventListener('click', flip);
  document.addEventListener('keydown', function (e) { if (e.key === '\\' && !e.metaKey && !e.ctrlKey && !e.altKey && !e.target.closest('input,textarea,select')) { e.preventDefault(); flip(); } });
  theme.addEventListener('click', function () { var dark = root.getAttribute('data-theme') !== 'dark'; if (dark) root.setAttribute('data-theme', 'dark'); else root.removeAttribute('data-theme'); save('plumb-kit-theme', dark ? 'dark' : 'light'); paint(); });
  wide.addEventListener('change', function () { show(wide.matches); });
  show(root.getAttribute('data-panel') === 'open'); paint();
})();
/* A frame may show a real screen of the product with a trial stylesheet in place of the kit: data-css, data-dark, data-to (the part to scroll to). */
document.querySelectorAll('iframe[data-css],iframe[data-dark],iframe[data-to]').forEach(function (f) {
  function put() {
    var d = f.contentDocument, l = d && d.querySelector('link[href*="kit.css"]');
    if (!l) return;
    if (f.dataset.css) l.href = 'kit/trial/' + f.dataset.css + '.css';
    if (f.dataset.to) setTimeout(function () { var e = d.querySelector(f.dataset.to), w = f.contentWindow; if (e) w.scrollTo(0, e.getBoundingClientRect().top + w.scrollY - 24); }, 400);
    if ('dark' in f.dataset) d.documentElement.setAttribute('data-theme', 'dark');
  }
  f.addEventListener('load', put);
  if (f.contentDocument && f.contentDocument.readyState === 'complete') put();
});
