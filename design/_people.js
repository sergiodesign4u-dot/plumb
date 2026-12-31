/* The prototype of People, node 5.1, and of signing in. The people of the workspace travel in the address, ?in=, so a removal, an invitation
   and a role lead to a page that agrees with them. The product does this on its server. The words are those of voice/docs/microcopy.md. */
(function () {
  var q = new URLSearchParams(location.search), here = location.pathname.split('/').pop(), main = document.querySelector('main');

  /* an address of another domain never reaches the provider */
  if (/^sign-in/.test(here)) {
    var form = main.querySelector('form'), typed = q.get('email') || '', at = typed.split('@')[1];
    if (/-error-domain/.test(here) && at) {
      main.querySelector('.banner b').textContent = at + ' is not set up with Plumb yet.'; form.elements.email.value = typed;
    }
    if (form && !form.elements.email.value) form.elements.email.value = (history.state && history.state.email) || '';   /* back to this page: the address is still there */
    if (form) form.addEventListener('submit', function () { history.replaceState(Object.assign({}, history.state, { email: form.elements.email.value }), ''); form.action = /@northwind\.com$/i.test(form.elements.email.value.trim()) ? 'sign-in-loading.html' : 'sign-in-error-domain.html'; });
    return;
  }

  /* Plan and seats counts the same people, and leads back to them */
  if (/^plan-and-seats/.test(here)) {
    var there = q.get('in'), n = there ? there.split(',').length : 0;
    if (n) { main.querySelectorAll('.seats__count').forEach(function (c) { c.textContent = n + ' of 5 seats used'; });
      main.querySelectorAll('a[href^=workspace]').forEach(function (a) { a.href = (n >= 5 ? 'workspace-no-seats.html' : 'workspace.html') + '?' + new URLSearchParams({ in: there }); }); }
    return;
  }

  var SEATS = 5, OWNS = { 'Dana Reyes': 5, 'Priya Raman': 7 }, body = main.querySelector('.members tbody');
  var id = function (n) { return n.toLowerCase().replace(/ /g, '-'); };
  var rows = function () { return [].filter.call(body.querySelectorAll('.member-row:not(.member-row--why)'), function (r) { return !r.hidden; }); };
  var name = function (r) { var c = r.querySelector('.members__person').cloneNode(true), m = c.querySelector('.owner-mark'); if (m) m.remove(); return c.textContent.trim(); };
  var role = function (r) { var s = r.querySelector('select'); return s.options[s.selectedIndex].text; };
  var list = function (but) { return rows().filter(function (r) { return name(r) !== but; }).map(function (r) { return name(r) + ':' + role(r); }).join(','); };
  var url = function (page, o) { return page + '?' + new URLSearchParams(o); };
  var escape = function (s) { return s.replace(/[&<>"]/g, function (c) { return '&#' + c.charCodeAt(0) + ';'; }); };

  function row(n, r) {
    var mail = n.indexOf('@') > 0, e = escape(n), t = document.createElement('tbody');
    var mark = mail ? '<span class="owner-mark owner-mark--small owner-mark--waits" aria-hidden="true"></span>' : '<span class="owner-mark owner-mark--small" aria-hidden="true">' + n.replace(/(\w)\w* (\w)\w*/, '$1$2') + '</span>';
    t.innerHTML = '<tr role="row" class="member-row' + (mail ? ' member-row--invited' : '') + '"><td role="cell" class="members__person">' + mark + e + '</td><td role="cell" class="members__role"><select class="field field--small select" aria-label="Role of ' + e + '"><option>Admin</option><option>Analyst</option></select></td><td role="cell" class="members__status">' + (mail ? 'Invited August 12' : 'Active') + '</td><td role="cell" class="members__act"><a class="btn btn--small" href="#" aria-label="' + (mail ? 'Cancel the invitation for ' : 'Remove ') + e + '">' + (mail ? 'Cancel' : 'Remove') + '</a></td></tr>';
    t.querySelector('select').selectedIndex = r === 'Admin' ? 0 : 1;
    return t.firstChild;
  }

  /* the links, the seats and the refusal of the last admin agree with the rows */
  function agree() {
    var all = rows(), admins = all.filter(function (r) { return role(r) === 'Admin' && name(r).indexOf('@') < 0; }), used = all.length + ' of ' + SEATS + ' seats used';
    main.querySelectorAll('.seats__count').forEach(function (c, i) { c.textContent = used; c.hidden = i > 0; });
    main.querySelectorAll('a[href^=plan-and-seats]').forEach(function (a) { a.href = url('plan-and-seats.html', { in: list() }); });
    var say = main.querySelector('.form--line + .hint span'); if (say) say.textContent = used + '.';
    body.querySelectorAll('.member-row--why').forEach(function (w) { if (admins.length !== 1 || w.previousElementSibling !== admins[0]) w.remove(); });
    all.forEach(function (r) {
      var n = name(r), a = r.querySelector('.members__act .btn'), s = r.querySelector('select'), last = admins.length === 1 && r === admins[0];
      r.classList.toggle('member-row--refused', last);
      [a, s].forEach(function (c) { if (last) { c.setAttribute('aria-disabled', 'true'); c.setAttribute('aria-describedby', 'last-admin'); } else { c.removeAttribute('aria-disabled'); c.removeAttribute('aria-describedby'); } });
      if (last && !body.querySelector('.member-row--why')) {
        var w = document.createElement('tbody');
        w.innerHTML = '<tr role="row" class="member-row member-row--why"><td role="cell" colspan="4"><div class="banner banner--blocked" id="last-admin"><p><b>' + escape(n) + ' has to stay an admin.</b></p><p>A workspace needs at least one admin, and ' + escape(n) + ' is the only one. Make another person an admin first.</p></div></td></tr>';
        r.after(w.firstChild);
      }
      if (a.tagName === 'A') a.href = n.indexOf('@') > 0 ? url('workspace.html', { canceled: n, in: list(n) }) : url(OWNS[n] ? 'workspace-remove-owner.html' : 'workspace-remove.html', { person: id(n), in: list() });
    });
  }

  var who = '';
  if (q.get('in')) {
    var keep = q.get('in').split(',').map(function (p) { return p.split(':'); }).filter(function (p) { return p[0]; });
    body.replaceChildren.apply(body, keep.map(function (p) { return row(p[0], p[1]); }));
  }
  rows().forEach(function (r) { if (id(name(r)) === q.get('person')) who = name(r); });

  /* the question names the person whose button was pressed */
  var d = document.querySelector('.dialog');
  if (d) {
    var drawn = d.querySelector('h2').textContent.slice(7, -1), n = who || drawn, go = d.querySelector('.btn--danger-main');
    var walk = document.createTreeWalker(d, NodeFilter.SHOW_TEXT), x;
    while ((x = walk.nextNode())) x.data = x.data.split(drawn).join(n).replace('own 7 metrics', 'own ' + (OWNS[n] || 7) + ' metrics');
    if (q.get('role') === 'analyst') {   /* the person who is signed in gives up their own rights: the same question, and nothing is deleted, so nothing is red */
      d.querySelector('h2').textContent = 'Make yourself an Analyst?';
      d.querySelector('.dialog__text').textContent = 'You will not be able to manage people or seats. Only another admin can make you an admin again.';
      d.querySelectorAll('.dialog__text ~ :not(.actions)').forEach(function (o) { o.remove(); });
      go.textContent = 'Make me an Analyst'; go.className = go.className.replace('btn--danger-main', 'btn--main'); go.setAttribute('data-asks', ''); go.href = 'metric-registry.html?role=analyst';
    } else go.href = n === 'Dana Reyes' ? 'sign-in-signed-out.html' : url('workspace-removed.html', { gone: n, in: list(n) });   /* a person who removes themselves is signed out */
  }
  var toast = main.querySelector('.toast');
  if (/-removed/.test(here) && q.get('gone')) toast.textContent = q.get('gone') + ' is removed. 1 more seat is free.';
  if (/-pending/.test(here) && q.get('email')) toast.textContent = 'Invitation sent to ' + q.get('email') + '.';
  var news = here === 'workspace-no-seats.html' && q.get('email') ? 'Invitation sent to ' + q.get('email') + '.' : here === 'workspace.html' && q.get('canceled') ? 'Invitation to ' + q.get('canceled') + ' is canceled.' : '';
  if (news && !toast) {   /* an invitation is always answered, the last seat or not */
    toast = document.createElement('p'); toast.className = 'toast toast--strip'; toast.setAttribute('role', 'status'); toast.textContent = news; toast.tabIndex = -1; main.prepend(toast);
    if (q.get('canceled')) toast.focus({ preventScroll: true });   /* the button that was pressed is gone with its row */
  }
  agree(); window.addEventListener('pageshow', agree);   /* the browser puts the chosen roles back after this script */

  /* a role changes in its row, and the answer stands over the table */
  body.addEventListener('change', function (e) {
    var r = e.target.closest('.member-row');
    if (name(r) === 'Dana Reyes' && role(r) === 'Analyst') {   /* the way back needs another admin, so it is asked first. The role stays until the answer */
      e.target.selectedIndex = 0; typedHere(); location.href = url('workspace-remove.html', { person: 'dana-reyes', role: 'analyst', in: list() }); return;
    }
    var t = main.querySelector('.members').previousElementSibling, text = name(r) + ' is now an ' + role(r) + '.';
    main.querySelectorAll('.toast').forEach(function (o) { if (o !== t) o.remove(); });   /* one message at a time, rule of use 9 */
    if (!t.classList.contains('toast')) { t = document.createElement('p'); t.className = 'toast'; t.setAttribute('role', 'status'); main.querySelector('.members').before(t); }
    var y = r.getBoundingClientRect().top; t.textContent = '\u00a0'; agree();
    history.replaceState(history.state, '', here + '?' + new URLSearchParams({ in: list() }));   /* a reload keeps the role */
    window.scrollBy(0, r.getBoundingClientRect().top - y);   /* the row stays under the hand */
    setTimeout(function () { t.textContent = text; }, 60);   /* the live region is there before its words */
  });

  /* the address is checked when it is sent, and the reason stands under the field */
  var f = main.querySelector('.form--line'), mail = f.elements.email, msg = document.getElementById('invite-msg');
  function wrong(v) {
    var low = v.toLowerCase(), found = rows().filter(function (r) { var n = name(r).toLowerCase(); return n === low || n.split(' ')[0] + '@northwind.com' === low; })[0];
    if (!v) return 'Enter the email address of the person you invite.';
    if (!/^[^\s@,:]+@[^\s@,:]+\.[^\s@,:]+$/.test(v)) return 'This address is not complete. Write it like sam@northwind.com.';
    if (found && name(found).indexOf('@') > 0) return v + ' was invited on August 12. The invitation is still waiting.';
    return found ? v + ' belongs to ' + name(found) + ', who is already in this workspace.' : '';
  }
  f.addEventListener('submit', function (e) {
    if (e.defaultPrevented || f.querySelector('[type=submit][aria-disabled=true]')) return;
    e.preventDefault();
    var v = mail.value.trim(), why = wrong(v);
    if (!why) {
      var all = list() + ',' + v + ':' + f.elements.role.value;
      location.href = url(rows().length + 1 >= SEATS ? 'workspace-no-seats.html' : 'workspace-invitation-pending.html', { email: v, in: all }); return;
    }
    main.querySelectorAll('.toast').forEach(function (o) { o.remove(); });
    if (!msg) { msg = document.createElement('span'); msg.id = 'invite-msg'; msg.className = 'hint hint--error'; mail.after(msg); }
    msg.textContent = why; mail.classList.add('field--error'); mail.setAttribute('aria-invalid', 'true'); mail.setAttribute('aria-describedby', 'invite-msg'); mail.focus();
  });
  /* what was typed survives the question about another person */
  var hold = 'plumb.invite';
  if (!d) window.addEventListener('pageshow', function () { try { var h = JSON.parse(sessionStorage.getItem(hold) || 'null'); if (h && !mail.value) mail.value = h[0]; if (h) f.elements.role.value = h[1]; sessionStorage.removeItem(hold); } catch (e) {} });
  function typedHere() { try { sessionStorage.setItem('plumb.invite', JSON.stringify([mail.value, f.elements.role.value])); } catch (x) {} }
  body.addEventListener('click', function (e) { if (e.target.closest('.members__act a')) typedHere(); });
  mail.addEventListener('input', function () { if (!msg) return; msg.remove(); msg = null; mail.classList.remove('field--error'); mail.removeAttribute('aria-invalid'); mail.removeAttribute('aria-describedby'); });
})();
