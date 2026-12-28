/* Stands in the head of a public page with a show: the first screen waits for its entrance, so nothing is seen, taken away and brought in again.
   public-motion.js takes the class off. When it never comes, the clock below does. Less motion asked for: nothing waits. */
(function (r) {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  r.classList.add('show-waits');
  setTimeout(function () { r.classList.remove('show-waits'); }, 2000);
})(document.documentElement);
