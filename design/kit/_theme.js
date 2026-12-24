/* The showcase of the system, loaded in <head>: theme and panel are set before the first paint. The switch itself is in _nav.js. */
(function () {
  var d = document.documentElement, get = function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } };
  if (get('plumb-kit-theme') === 'dark') d.setAttribute('data-theme', 'dark');
  d.setAttribute('data-panel', matchMedia('(min-width:1000px)').matches && get('plumb-panel') !== 'closed' ? 'open' : 'closed');
})();
