/* The length of a number chooses its size, value.css. Signs and commas are counted, because each takes room.
   The product calls fitValue(root) again after it puts a new number on the page. With no script the number takes the largest size. */
(function () {
  var STEPS = [[7, 9, 'long'], [10, 12, 'longest'], [13, Infinity, 'most']];
  window.fitValue = function (root) {
    root.querySelectorAll('.value:not(.value--absent)').forEach(function (v) {
      if (v.querySelector('.skeleton')) return;
      var text = v.textContent.trim(), n = text.length;
      STEPS.forEach(function (s) { v.classList.toggle('value--' + s[2], n >= s[0] && n <= s[1]); });
      v.classList.toggle('value--sign', /[$€£¥]/.test(text));
    });
  };
  window.fitValue(document);
})();
