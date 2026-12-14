/* SH-TECH – shared script (all pages). No dependencies. */
(function () {
  window.SHT = true;
  var d = document, html = d.documentElement, body = d.body;
  var PHONE = '213797539054';
  var $$ = function (s, r) { return [].slice.call((r || d).querySelectorAll(s)); };

  /* ---- toast + copy ---- */
  var toastEl = d.getElementById('toast'), tt;
  function toast(m) {
    if (!toastEl) return;
    toastEl.textContent = m; toastEl.classList.add('on');
    clearTimeout(tt); tt = setTimeout(function () { toastEl.classList.remove('on'); }, 2200);
  }
  function copy(t) {
    if (navigator.clipboard && window.isSecureContext) return navigator.clipboard.writeText(t);
    return new Promise(function (ok, ko) {
      var a = d.createElement('textarea'); a.value = t; a.style.position = 'fixed'; a.style.opacity = '0';
      body.appendChild(a); a.select();
      try { d.execCommand('copy'); ok(); } catch (e) { ko(e); }
      body.removeChild(a);
    });
  }
  $$('[data-copy]').forEach(function (b) {
    b.addEventListener('click', function () {
      copy(b.getAttribute('data-copy')).then(function () { toast(body.getAttribute('data-t-copied')); });
    });
  });

  /* ---- current year ---- */
  $$('.yr').forEach(function (e) { e.textContent = new Date().getFullYear(); });

  /* ---- language preference (used by the QR page to open the right language) ---- */
  $$('.lang a').forEach(function (a) {
    a.addEventListener('click', function () { try { localStorage.setItem('sht-lang', a.getAttribute('hreflang')); } catch (e) {} });
  });

  /* ---- quote form -> WhatsApp ---- */
  var f = d.getElementById('rq');
  if (f) {
    var w = d.getElementById('rq-warn');
    var pick = function (k) { $$('input[name=s]', f).forEach(function (i) { if (i.getAttribute('data-k') === k) i.checked = true; }); };
    var pre = f.getAttribute('data-pre'); if (pre) pick(pre);
    var q = new URLSearchParams(location.search).get('service'); if (q) pick(q);
    $$('[data-svc]').forEach(function (a) { a.addEventListener('click', function () { pick(a.getAttribute('data-svc')); }); });
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var s = $$('input[name=s]:checked', f).map(function (i) { return i.value; });
      var n = d.getElementById('rq-name').value.trim(), c = d.getElementById('rq-city').value.trim(), t = d.getElementById('rq-note').value.trim();
      if (!s.length && !t) { w.classList.add('on'); d.getElementById('rq-note').focus(); return; }
      w.classList.remove('on');
      var g = function (k) { return f.getAttribute('data-' + k); };
      var sp = g('sep') || ' : ';
      var msg = g('intro') + (s.length ? '\n• ' + g('svc') + sp + s.join(', ') : '') + (n ? '\n• ' + g('name') + sp + n : '') +
        (c ? '\n• ' + g('city') + sp + c : '') + (t ? '\n• ' + g('need') + sp + t : '');
      var u = 'https://wa.me/' + PHONE + '?text=' + encodeURIComponent(msg), win = window.open(u, '_blank');
      if (win) { win.opener = null; } else { location.href = u; }
    });
    f.addEventListener('change', function () { w.classList.remove('on'); });
  }

  /* ---- share (QR card) ---- */
  var sh = d.getElementById('share');
  if (sh) sh.addEventListener('click', function () {
    var data = { title: 'SH-TECH – Network & IT Services', text: sh.getAttribute('data-text'), url: sh.getAttribute('data-url') };
    if (navigator.share) { navigator.share(data).catch(function () {}); }
    else { copy(data.url).then(function () { toast(body.getAttribute('data-t-link')); }, function () { toast(data.url); }); }
  });

  /* ---- floating WhatsApp, active menu, reveal ---- */
  var fab = d.getElementById('fab'), hero = d.querySelector('.hero,.dhero'), devis = d.getElementById('devis');
  if (!('IntersectionObserver' in window)) {
    html.classList.remove('js'); if (fab) fab.classList.add('on'); return;
  }
  if (fab && hero) {
    var heroVis = true, devisVis = false;
    var upd = function () { fab.classList.toggle('on', !heroVis && !devisVis); };
    new IntersectionObserver(function (e) { heroVis = e[0].isIntersecting; upd(); }).observe(hero);
    if (devis) new IntersectionObserver(function (e) { devisVis = e[0].isIntersecting; upd(); }, { threshold: .2 }).observe(devis);
  }
  var links = {};
  $$('.menu a').forEach(function (a) { var h = a.getAttribute('href'); if (h.charAt(0) === '#') links[h.slice(1)] = a; });
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      var a = links[e.target.id];
      if (a && e.isIntersecting) { for (var k in links) links[k].classList.remove('on'); a.classList.add('on'); }
    });
  }, { rootMargin: '-45% 0px -50% 0px' });
  Object.keys(links).forEach(function (id) { var el = d.getElementById(id); if (el) io.observe(el); });
  var rv = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); rv.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px' });
  $$('.rv').forEach(function (el) { rv.observe(el); });
})();
