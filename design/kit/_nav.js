/* design/kit/_nav.js : the one registry of the showcase and the panel of its pages. Own namespace: KIT_NAV, kit-*.
   The hub, overview.html, reads the same registry and carries the project menu, as the hub of UI + Visual does.
   Components join at step 5, in the group of their level. A page lists its parts in window.KIT_SECTIONS. */
window.KIT_NAV = [
  { group: 'Foundations', pages: [
    { file: 'why.html', label: 'System guide', blurb: 'Why it looks like this, how to use it, how to grow it' },
    { file: 'architecture.html', label: 'Rules', blurb: 'Two ladders, names of roles, what a component reads' },
    { file: 'color.html', label: 'Colour', blurb: 'Both themes on real screens, every role, every contrast' },
    { file: 'typography.html', label: 'Typography', blurb: 'Two fonts and the scale of sizes' },
    { file: 'geometry.html', label: 'Geometry', blurb: 'Spaces, corners, controls, the frame of a page' },
    { file: 'responsive.html', label: 'Responsive', blurb: 'Two points, thresholds, what each component does at width' },
    { file: 'motion.html', label: 'Motion', blurb: 'Three jobs, three speeds, every moment that moves' },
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
  { group: 'Molecules', pages: [
    { file: 'actions.html', label: 'Action row', blurb: 'In a form, in a dialog, held at the bottom of a window' },
    { file: 'attribution.html', label: 'Attribution', blurb: 'Who declared it, when, whom to ask' },
    { file: 'banner.html', label: 'Banner', blurb: 'A fact and the next step' },
    { file: 'breadcrumb.html', label: 'Breadcrumb', blurb: 'One step back' },
    { file: 'compare.html', label: 'Comparison table', blurb: 'Two sides, row by row' },
    { file: 'connection.html', label: 'Connection', blurb: 'The line from the source' },
    { file: 'definition.html', label: 'Definition block', blurb: 'What the number counts' },
    { file: 'empty.html', label: 'Empty list message', blurb: 'A blank tape and a sentence' },
    { file: 'field-row.html', label: 'Field row', blurb: 'Name, control, help' },
    { file: 'holds.html', label: 'Kept and not kept', blurb: 'Full sheet, empty outline' },
    { file: 'rows.html', label: 'Key and value rows', blurb: 'On paper, on black' },
    { file: 'list-head.html', label: 'List head', blurb: 'Name, count, search, button' },
    { file: 'list-row.html', label: 'List row', blurb: 'A metric or a source' },
    { file: 'page-heading.html', label: 'Page heading', blurb: 'The name of the page' },
    { file: 'panel.html', label: 'Panel', blurb: 'Quiet, paper, gone' },
    { file: 'seats.html', label: 'Seats used', blurb: '3 of 5' },
    { file: 'side-list.html', label: 'Side list', blurb: 'A column or a line' },
    { file: 'slips.html', label: 'Slips', blurb: 'One thing counted twice' },
    { file: 'source-line.html', label: 'Source line', blurb: 'From where, and the way in' },
    { file: 'state.html', label: 'State line', blurb: 'What is known right now' },
    { file: 'tiles.html', label: 'Tiles', blurb: 'A drawing and a sentence' },
    { file: 'toast.html', label: 'Toast', blurb: 'It is done' },
    { file: 'transfer.html', label: 'Transfer', blurb: 'Rows stay, words move' },
    { file: 'crowd.html', label: 'Seats and readers', blurb: 'Few pay, any number read' }
  ] },
  { group: 'Organisms', pages: [
    { file: 'source-section.html', label: 'Source section', blurb: 'Where the number came from' },
    { file: 'footer.html', label: 'Footer', blurb: 'Minimal, in the product, full' },
    { file: 'header.html', label: 'Analyst header', blurb: 'Two places, search, account' },
    { file: 'bar.html', label: 'Public bar', blurb: 'The name and one way in' },
    { file: 'dialog.html', label: 'Dialog', blurb: 'Send, confirm a deletion' },
    { file: 'listing.html', label: 'Listing', blurb: 'Metrics, sources, empty' },
    { file: 'members.html', label: 'Members table', blurb: 'A person, a role, Remove' },
    { file: 'form.html', label: 'Form', blurb: 'On its own page, in one line' },
    { file: 'section.html', label: 'Page section', blurb: 'Paper, grey, black, yellow' },
    { file: 'system.html', label: 'System page', blurb: 'No number at this link' },
    { file: 'gate.html', label: 'Sign-in gate', blurb: 'One field on a yellow page' },
    { file: 'notice.html', label: 'Cookie notice', blurb: 'One sentence, two equal answers' },
    { file: 'card.html', label: 'Number card', blurb: 'The number and all about it' },
    { file: 'document.html', label: 'Document shell', blurb: 'A long text and its neighbours' },
    { file: 'settings.html', label: 'Settings shell', blurb: 'People, plan and seats' },
    { file: 'hero.html', label: 'Hero', blurb: 'The promise and a real card' }
  ] },
  { group: 'Patterns', pages: [
    { file: 'patterns.html', label: 'Patterns', blurb: 'When a pattern, when components, and what waits' },
    { file: 'page-frame.html', label: 'Frame of a page', blurb: 'Reader, analyst, public' },
    { file: 'way-back.html', label: 'Heading with a way back', blurb: 'Where I came from, where I am' },
    { file: 'side-page.html', label: 'Page with a side list', blurb: 'Neighbours beside the content' }
  ] },
  { group: 'Checks', pages: [
    { file: 'pixel-proof.html', label: 'The facts before', blurb: 'Step 1: what the kit held before it was split' },
    { file: 'consolidation.html', label: 'The family, folded', blurb: 'Step 2: 50 components and what was merged' },
    { file: 'reconcile.html', label: 'System and product', blurb: 'Step 6: what is missing, what is old, what nobody wears' },
    { file: 'dark-test.html', label: 'The dark theme, tested', blurb: 'Step 7: two repairs, before and after' },
    { file: 'move.html', label: 'Screens on the system', blurb: 'Step 8: every screen before and after' },
    { file: 'audit.html', label: 'The system, audited', blurb: 'Step 9: findings, four grey screens, the contract' },
    { file: 'candidates.html', label: 'Patterns and rules, chosen', blurb: 'Stage 09, step 1: what was proposed and what was taken' }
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
/* A frame may show a real screen of the product in the dark theme (data-dark) or at a part of it (data-to). */
document.querySelectorAll('iframe[data-dark],iframe[data-to]').forEach(function (f) {
  function put() {
    var d = f.contentDocument;
    if (!d || !d.body) return;
    if (f.dataset.to) setTimeout(function () { var e = d.querySelector(f.dataset.to), w = f.contentWindow; if (e) w.scrollTo(0, e.getBoundingClientRect().top + w.scrollY - 24); }, 400);
    if ('dark' in f.dataset) d.documentElement.setAttribute('data-theme', 'dark');
  }
  f.addEventListener('load', put);
  if (f.contentDocument && f.contentDocument.readyState === 'complete') put();
});
/* A window with a part of the system in it: as high as its content, and drawn smaller where the page is narrower, down to half its size. */
document.querySelectorAll('.kit-frame iframe').forEach(function (f) {
  var w = +f.getAttribute('width'), fixed = 'fixed' in f.dataset;
  function fit() {
    var d = f.contentDocument, box = f.parentNode, k = Math.min(1, Math.max(.5, box.clientWidth / w));
    if (!d || !d.body) return;
    var h = fixed ? +f.getAttribute('height') : Math.ceil(d.body.getBoundingClientRect().height);
    f.style.width = w + 'px'; f.style.height = h + 'px'; f.style.transform = k < 1 ? 'scale(' + k + ')' : ''; f.style.marginRight = -w * (1 - k) + 'px'; f.style.marginBottom = -h * (1 - k) + 'px';
  }
  function put() {
    fit();
    var d = f.contentDocument;
    if (!d) return;   /* opened as a file, the browser keeps the window closed to this script */
    if (d.fonts) d.fonts.ready.then(fit);
    d.addEventListener('toggle', fit, true);
    d.addEventListener('click', function (e) { var a = e.target.closest('a'); if (a) e.preventDefault(); });
    d.addEventListener('submit', function (e) { e.preventDefault(); });
  }
  f.addEventListener('load', put); addEventListener('resize', fit);
  new ResizeObserver(fit).observe(f.parentNode);
  if (f.contentDocument && f.contentDocument.readyState === 'complete' && f.contentDocument.body.children.length) put();
});
