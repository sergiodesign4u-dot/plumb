/* Loaded in <head>: the panel of the prototype is open or folded before the first paint, so a screen does not jump.
   The choice is kept for the next screen. On a phone the list always starts closed. */
if (window.top === window) {
  var kept = null;
  try { kept = localStorage.getItem('plumb-panel'); } catch (e) {}
  document.documentElement.setAttribute('data-panel', matchMedia('(min-width:1000px)').matches && kept !== 'closed' ? 'open' : 'closed');
}
