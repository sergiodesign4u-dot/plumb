/* The show of a public page. GSAP. Owner, 2026-12-28. Why and what: design/kit/docs/motion.md, "Public pages".
   Only the product page loads it. The card a reader opens by a link never does.
   Everything is on the page without this file. It hides a thing only to bring it in, and does nothing for a person who asked for less motion. */
(function () {
  var g = window.gsap, ST = window.ScrollTrigger, Split = window.SplitText;
  var waits = document.documentElement.classList.contains('show-waits');   /* false: the clock has shown the page already */
  var ready = function () { document.documentElement.classList.remove('show-waits'); };   /* public-motion-first.js */
  if (!g || !ST || !Split) return ready();
  g.registerPlugin(ST, Split);
  var T = { text: .7, block: .8, tape: .9, step: .08 }, EASE = 'power3.out';   /* the only place of these numbers: seconds of the show, not of the product */
  var $ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };

  g.matchMedia().add('(prefers-reduced-motion: no-preference)', function (ctx) {
    var waiting = [], off = [], dead = false;
    var listen = function (t, e, f, o) { t.addEventListener(e, f, o); off.push(function () { t.removeEventListener(e, f, o); }); };

    /* a heading comes line by line from under its own edge, then the page gets its plain text back */
    function lines(h) {
      h.style.minHeight = h.offsetHeight + 'px';   /* while the words are taken out and put back the page keeps its height: Safari stopped a line short of the end */
      var plain = breaks(h), s = Split.create(h, { type: 'lines', mask: 'lines' });
      s.masks.forEach(function (m) { m.style.overflow = 'visible'; m.style.clipPath = 'inset(-.14em -.1em)'; });   /* the edge of the mask stands a little outside the line, so it cuts no comma and no tail and takes no room */
      var back = function () { if (!s) return; s.revert(); s = null; plain(); h.style.minHeight = ''; };
      off.push(back);
      return g.from(s.lines, { yPercent: 130, duration: T.text, stagger: T.step, ease: EASE, onComplete: back });
    }
    /* SplitText measures words one by one and may break a heading elsewhere than the browser did, and the page below jumps. So the breaks of the browser are written in first */
    function breaks(h) {
      if (h.children.length) return function () {};
      var n = h.firstChild, text = h.textContent, r = document.createRange(), rows = [], top = null;
      text.replace(/\S+/g, function (w, i) {
        r.setStart(n, i); r.setEnd(n, i + w.length); var y = r.getClientRects()[0].top;
        if (top === null || Math.abs(y - top) > 4) { rows.push([]); top = y; }
        rows[rows.length - 1].push(w);
      });
      h.textContent = '';
      rows.forEach(function (x, i) { if (i) h.appendChild(document.createElement('br')); h.appendChild(document.createTextNode(x.join(' '))); });
      h.style.whiteSpace = 'nowrap';
      return function () { h.textContent = text; h.style.whiteSpace = ''; };
    }
    /* a tape is pulled out from its left end */
    function pull(t, more) { return g.fromTo(t, { clipPath: 'inset(0 100% 0 0)' }, Object.assign({ clipPath: 'inset(0 0% 0 0)', duration: T.tape, ease: 'power2.inOut', clearProps: 'clipPath' }, more)); }
    function rise(e, y, more) { return g.from(e, Object.assign({ y: y, opacity: 0, duration: T.block, ease: EASE, clearProps: 'transform,opacity' }, more)); }

    /* brings a part in when it is reached: by scrolling, by the keyboard or by printing. What is already above the edge is left alone */
    function reach(e, play) {
      if (!e || e.getBoundingClientRect().top < innerHeight * .88) return;
      g.set(e, { opacity: 0 });
      var w = { e: e, go: function () { if (w.done) return; w.done = true; g.set(e, { clearProps: 'opacity' }); ctx.add(play); } };
      waiting.push(w); seen.observe(e);
    }
    /* the browser itself says when a part is reached, so nothing is counted ahead and nothing goes stale when the page changes its height: a tablet is turned, a question opens */
    var seen = new IntersectionObserver(function (list) {
      list.forEach(function (x) { if (x.isIntersecting) { seen.unobserve(x.target); waiting.forEach(function (w) { if (w.e === x.target) w.go(); }); } });
    }, { rootMargin: '0px 0px -12% 0px' });
    off.push(function () { seen.disconnect(); });
    listen(window, 'scroll', function () { if (scrollY + innerHeight > document.documentElement.scrollHeight - 4) waiting.forEach(function (w) { w.go(); }); }, { passive: true });   /* the end of the page: nothing is left to wait for */

    /* the plumb bob: a weight on a string. It answers to scrolling and to a pointer that goes past, and always comes to rest upright */
    function bob(b) {
      var a = 0, v = 0, on = false, MAX = 2.6, last = null;   /* degrees. At 2.6 the point is 10px away from the card */
      var pivot = -(b.getBoundingClientRect().top + scrollY); g.set(b, { transformOrigin: '45px ' + pivot + 'px' });
      function tick(t, ms) {
        var d = Math.min(ms, 40) / 1000; v += (-10.9 * a - 2.6 * v) * d; a = g.utils.clamp(-MAX, MAX, a + v * d);   /* a swing of 1.9s that dies in about 3.5 */
        if (Math.abs(a) < .02 && Math.abs(v) < .05) { a = v = 0; g.ticker.remove(tick); on = false; }
        g.set(b, { rotation: a });
      }
      function push(x) { v = g.utils.clamp(-13, 13, v + x); if (!on) { on = true; g.ticker.add(tick); } }
      off.push(function () { g.ticker.remove(tick); });
      ST.create({ trigger: '.hero', start: 'top top', end: 'bottom top', onUpdate: function (s) { push(g.utils.clamp(-3, 3, s.getVelocity() / 500)); } });
      listen(document.querySelector('.hero'), 'pointermove', function (e) {
        var r = b.getBoundingClientRect(), near = e.clientX > r.left - 8 && e.clientX < r.right + 8 && e.clientY > r.top && e.clientY < r.bottom;
        if (near && last !== null) push(g.utils.clamp(-4, 4, (e.clientX - last) * .35));
        last = near ? e.clientX : null;
      }, { passive: true });
      return push;
    }

    var h1 = $('.hero__claim h1')[0], lede = $('.hero__claim .lede')[0], strip = $('.hero__strip')[0], card = $('.hero .card')[0], b = $('.bob')[0];
    var first = [h1, lede, strip, card, b].filter(Boolean);

    function start() {
      if (dead) return;
      g.set(first, { clearProps: 'opacity' });
      var tl = g.timeline();
      tl.add(lines(h1), 0).add(rise(card, 40), .15).add(rise(lede, 16), .35).add(rise(strip, 16), .5);
      $('.hero .tape').forEach(function (t) { tl.add(pull(t), .45); });
      if (b && getComputedStyle(b).display !== 'none') {
        var push = bob(b);
        tl.add(g.from(b, { y: -b.getBoundingClientRect().bottom - scrollY, duration: T.tape, ease: 'power2.out', onComplete: function () { push(-11); } }), .2);
      }
    }

    $('.band').forEach(function (s) {
      $(':scope > h2', s).forEach(function (h) { reach(h, function () { lines(h); }); });
      $(':scope > p', s).forEach(function (p) { reach(p, function () { rise(p, 16); }); });
      $('.faq .disclosure', s).forEach(function (d) { reach(d, function () { rise(d, 16); }); });
    });
    /* two numbers for one thing are put on the table from two sides */
    $('.slips').forEach(function (s) { reach(s, function () {
      var far = Math.min(160, innerWidth * .2);
      $(':scope > span', s).forEach(function (e, i) { g.from(e, { x: i ? far : -far, rotation: i ? 8 : -8, opacity: 0, duration: T.block, delay: i * .18, ease: EASE, clearProps: 'transform,opacity' }); });
    }); });
    $('.tile').forEach(function (t) { reach(t, function () {
      rise(t, 32);
      $('.tape', t).forEach(function (x, i) { pull(x, { delay: .25 + i * .15 }); });
      $('.owner-mark', t).forEach(function (m) { g.from(m, { scale: .6, duration: T.text, delay: .2, ease: EASE, clearProps: 'transform' }); });
    }); });
    /* the rows stay where they are, only words cross over */
    $('.transfer').forEach(function (t) { reach(t, function () {
      var tl = g.timeline();
      tl.add(rise($('.transfer__rows', t), 0)).fromTo($('.transfer__way', t), { clipPath: 'inset(-10px 100% -10px 0)' }, { clipPath: 'inset(-10px -10px -10px 0)', duration: T.text, ease: 'power2.inOut', clearProps: 'clipPath' }, .35)
        .add(g.from($('.transfer__words', t), { x: -40, opacity: 0, duration: T.block, ease: EASE, clearProps: 'transform,opacity' }), .8);
    }); });
    listen(document, 'focusin', function (e) { waiting.forEach(function (w) { if (w.e.contains(e.target)) w.go(); }); });
    listen(window, 'beforeprint', function () {
      begin(); g.globalTimeline.getChildren(true, true, true).forEach(function (t) { t.progress(1); });   /* what is on its way arrives */
      waiting.forEach(function (w) { w.done = true; g.set(w.e, { clearProps: 'opacity' }); });
    });

    var once = true, begin = function () { if (once) return; once = true; ctx.add(start); };
    if (h1 && waits && scrollY < 80) {   /* a page that comes back in the middle, or has been shown already, keeps its first screen as it is */
      g.set(first, { opacity: 0 }); ready(); once = false;
      if (document.fonts) document.fonts.ready.then(begin);
      setTimeout(begin, 600);   /* the lines are cut by the real font, but nobody waits for it longer than this */
    } else { ready(); if (b && getComputedStyle(b).display !== 'none') bob(b); }

    return function () { dead = true; off.forEach(function (f) { f(); }); };
  });
})();
