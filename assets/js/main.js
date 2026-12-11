/* INSIDE — Dental Center · interactions */
(function () {
  'use strict';

  var CONFIG = window.INSIDE_CONFIG || {};
  var PHONE_DISPLAY = '+38 (096) 131-06-82';
  var PHONE_TEL = '+380961310682';
  var EMAIL = 'inside.center.lviv@gmail.com';
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  document.documentElement.classList.add('js');
  window.addEventListener('load', function () { document.body.classList.add('is-loaded'); });

  /* ---------------------------------------------------------------- Header */
  var header = document.querySelector('.site-header');
  var actionBar = document.querySelector('.action-bar');
  var heroEl = document.querySelector('.hero, .page-hero');
  function onScroll() {
    var y = window.scrollY || window.pageYOffset;
    if (header) header.classList.toggle('is-scrolled', y > 8);
    if (actionBar) {
      var threshold = heroEl ? heroEl.offsetHeight * 0.6 : 300;
      actionBar.classList.toggle('is-visible', y > threshold);
    }
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* ----------------------------------------------------------- Mobile menu */
  var burger = document.querySelector('.burger');
  var menu = document.getElementById('mobile-menu');
  function setMenu(open) {
    if (!burger || !menu) return;
    burger.setAttribute('aria-expanded', String(open));
    burger.setAttribute('aria-label', open ? 'Закрити меню' : 'Відкрити меню');
    menu.classList.toggle('is-open', open);
    menu.setAttribute('aria-hidden', String(!open));
    if (open) { menu.removeAttribute('inert'); } else { menu.setAttribute('inert', ''); }
    document.body.classList.toggle('menu-open', open);
    if (open) { var first = menu.querySelector('a, button'); if (first) first.focus({ preventScroll: true }); }
  }
  if (burger && menu) {
    menu.setAttribute('inert', '');
    burger.addEventListener('click', function () { setMenu(burger.getAttribute('aria-expanded') !== 'true'); });
    menu.addEventListener('click', function (e) { if (e.target.closest('a, [data-book]')) setMenu(false); });
    var overlay = document.querySelector('.mm-overlay');
    if (overlay) overlay.addEventListener('click', function () { setMenu(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && menu.classList.contains('is-open')) { setMenu(false); burger.focus(); } });
    window.addEventListener('resize', function () { if (window.innerWidth >= 1080) setMenu(false); });
  }

  /* --------------------------------------------------------------- Reveal */
  var revealEls = [].slice.call(document.querySelectorAll('[data-reveal], .brand-line.draw'));
  document.querySelectorAll('.brand-line.draw path').forEach(function (p) {
    try { p.parentNode.style.setProperty('--len', Math.ceil(p.getTotalLength() + 2)); } catch (e) {}
  });
  if ('IntersectionObserver' in window && !reduceMotion) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    revealEls.forEach(function (el) { io.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add('is-in'); });
  }

  /* ----------------------------------------------------------- Phone mask */
  function formatPhone(value) {
    var d = value.replace(/\D/g, '');
    if (d.indexOf('380') === 0) d = d.slice(3);
    else if (d.indexOf('38') === 0 && d.length > 10) d = d.slice(2);
    if (d.charAt(0) !== '0' && d.length) d = '0' + d;
    d = d.slice(0, 10);
    var out = '+38';
    if (d.length) out += ' (' + d.slice(0, 3);
    if (d.length >= 3) out += ')';
    if (d.length > 3) out += ' ' + d.slice(3, 6);
    if (d.length > 6) out += '-' + d.slice(6, 8);
    if (d.length > 8) out += '-' + d.slice(8, 10);
    return out;
  }
  function phoneDigits(v) { var d = v.replace(/\D/g, ''); if (d.indexOf('38') === 0) d = d.slice(2); return d; }

  document.addEventListener('input', function (e) {
    if (e.target.matches('input[type="tel"]')) {
      var el = e.target;
      if (e.inputType && e.inputType.indexOf('delete') === 0) return;
      el.value = formatPhone(el.value);
    }
  });
  document.addEventListener('focusin', function (e) {
    if (e.target.matches('input[type="tel"]') && !e.target.value) e.target.value = '+38 (0';
  });
  document.addEventListener('focusout', function (e) {
    if (e.target.matches('input[type="tel"]') && phoneDigits(e.target.value).length <= 1) e.target.value = '';
  });

  /* ---------------------------------------------------------------- Forms */
  function setError(field, msg) {
    if (!field) return;
    field.classList.toggle('has-error', !!msg);
    var err = field.querySelector('.error');
    var input = field.querySelector('input, select, textarea');
    if (err) err.textContent = msg || '';
    if (input) input.setAttribute('aria-invalid', msg ? 'true' : 'false');
  }

  function validate(form) {
    var ok = true; var firstBad = null;
    var name = form.querySelector('[name="name"]');
    var phone = form.querySelector('[name="phone"]');
    if (name) {
      var nv = name.value.trim();
      var bad = nv.length < 2 ? 'Вкажіть, будь ласка, ваше ім’я' : '';
      setError(name.closest('.field'), bad); if (bad) { ok = false; firstBad = firstBad || name; }
    }
    if (phone) {
      var pd = phoneDigits(phone.value);
      var badP = pd.length !== 10 ? 'Вкажіть номер у форматі +38 (0XX) XXX-XX-XX' : '';
      setError(phone.closest('.field'), badP); if (badP) { ok = false; firstBad = firstBad || phone; }
    }
    if (firstBad) firstBad.focus();
    return ok;
  }

  function serialize(form) {
    var data = {};
    new FormData(form).forEach(function (v, k) { if (k !== '_honey') data[k] = typeof v === 'string' ? v.trim() : v; });
    data.page = document.title;
    return data;
  }

  function buildMailto(d) {
    var body = 'Ім’я: ' + (d.name || '') + '\nТелефон: ' + (d.phone || '') + '\nПослуга: ' + (d.service || '—') + '\nКоментар: ' + (d.comment || '—');
    return 'mailto:' + EMAIL + '?subject=' + encodeURIComponent('Запис на прийом — ' + (d.name || '')) + '&body=' + encodeURIComponent(body);
  }

  function submitLead(data) {
    var endpoint = CONFIG.formEndpoint;
    if (!endpoint) return Promise.reject(new Error('no-endpoint'));
    var payload = Object.assign({
      _subject: 'Нова заявка з сайту INSIDE: ' + (data.name || ''),
      _template: 'table',
      _captcha: 'false'
    }, data);
    return fetch(endpoint, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
      body: JSON.stringify(payload)
    }).then(function (r) {
      return r.json().catch(function () { return {}; }).then(function (j) {
        if (!r.ok || j.success === false || j.success === 'false') throw new Error(j.message || 'send-failed');
        return j;
      });
    });
  }

  document.querySelectorAll('form[data-lead]').forEach(function (form) {
    form.setAttribute('novalidate', '');
    form.addEventListener('input', function (e) {
      var f = e.target.closest('.field'); if (f && f.classList.contains('has-error')) setError(f, '');
    });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var status = form.querySelector('.form-status');
      if (status) { status.className = 'form-status'; status.innerHTML = ''; }
      if (form.querySelector('[name="_honey"]') && form.querySelector('[name="_honey"]').value) return;
      if (!validate(form)) return;
      var btn = form.querySelector('[type="submit"]');
      var data = serialize(form);
      btn.setAttribute('aria-busy', 'true');
      submitLead(data).then(function () {
        var wrap = form.closest('.form-wrap');
        if (wrap) {
          wrap.classList.add('is-sent');
          var nm = wrap.querySelector('[data-success-name]');
          if (nm) nm.textContent = data.name ? ', ' + data.name.split(' ')[0] : '';
          var s = wrap.querySelector('.form-success'); if (s) { s.setAttribute('tabindex', '-1'); s.focus({ preventScroll: true }); if (!form.closest('dialog')) wrap.scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth', block: 'center' }); }
        }
        form.reset();
      }).catch(function () {
        if (status) {
          status.className = 'form-status is-error';
          status.innerHTML = 'Не вдалося надіслати заявку автоматично. Будь ласка, <a href="tel:' + PHONE_TEL + '">зателефонуйте ' + PHONE_DISPLAY + '</a> або <a href="' + buildMailto(data) + '">надішліть її поштою</a> — ваші дані вже підставлені.';
          status.setAttribute('role', 'alert');
        }
      }).then(function () { btn.removeAttribute('aria-busy'); });
    });
  });

  /* --------------------------------------------------------------- Dialog */
  var dialog = document.getElementById('book-dialog');
  var lastTrigger = null;
  function openDialog(service) {
    if (!dialog) return;
    var wrap = dialog.querySelector('.form-wrap');
    if (wrap) wrap.classList.remove('is-sent');
    var sel = dialog.querySelector('[name="service"]');
    if (sel && service) {
      [].forEach.call(sel.options, function (o) { if (o.value === service) sel.value = service; });
    }
    if (typeof dialog.showModal === 'function') {
      dialog.showModal();
    } else { dialog.setAttribute('open', ''); }
    document.body.classList.add('dialog-open');
    var first = dialog.querySelector('[name="name"]');
    if (first && window.matchMedia('(pointer: fine)').matches) setTimeout(function () { first.focus(); }, 60);
  }
  function closeDialog() {
    if (!dialog) return;
    if (typeof dialog.close === 'function') dialog.close(); else dialog.removeAttribute('open');
  }
  if (dialog) {
    dialog.addEventListener('close', function () {
      document.body.classList.remove('dialog-open');
      if (lastTrigger) lastTrigger.focus({ preventScroll: true });
    });
    dialog.addEventListener('click', function (e) {
      if (e.target === dialog) closeDialog(); // backdrop click
      if (e.target.closest('[data-close]')) closeDialog();
    });
  }
  document.addEventListener('click', function (e) {
    var t = e.target.closest('[data-book]');
    if (!t) return;
    e.preventDefault();
    lastTrigger = t;
    openDialog(t.getAttribute('data-book'));
  });

  /* ------------------------------------------------------------ Map facade */
  document.querySelectorAll('[data-map-load]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var box = btn.closest('.gmap');
      var src = box.getAttribute('data-src');
      var iframe = document.createElement('iframe');
      iframe.src = src; iframe.title = 'Центр стоматології INSIDE на Google Maps';
      iframe.loading = 'lazy'; iframe.referrerPolicy = 'no-referrer-when-downgrade';
      iframe.setAttribute('allowfullscreen', '');
      box.appendChild(iframe);
      var f = box.querySelector('.gmap-facade'); if (f) f.remove();
    });
  });

  /* ---------------------------------------------------------- Prices page */
  var priceRoot = document.querySelector('[data-prices]');
  if (priceRoot) {
    var cats = [].slice.call(priceRoot.querySelectorAll('.price-cat'));
    var links = [].slice.call(document.querySelectorAll('.cat-nav a'));
    var nav = document.querySelector('.cat-nav');
    var search = document.getElementById('price-search');
    var clearBtn = document.querySelector('.price-search .clear');
    var empty = priceRoot.querySelector('.price-empty');

    function setActive(id) {
      links.forEach(function (a) {
        var on = a.getAttribute('href') === '#' + id;
        a.classList.toggle('is-active', on);
        if (on) {
          a.setAttribute('aria-current', 'true');
          if (nav) {
            var nr = nav.getBoundingClientRect(), ar = a.getBoundingClientRect();
            if (ar.left < nr.left || ar.right > nr.right - 24) nav.scrollTo({ left: nav.scrollLeft + (ar.left - nr.left) - 8, behavior: reduceMotion ? 'auto' : 'smooth' });
          }
        } else { a.removeAttribute('aria-current'); }
      });
    }
    function spy() {
      var tb = document.querySelector('.price-toolbar');
      var offset = (tb ? tb.getBoundingClientRect().bottom : (header ? header.offsetHeight : 0)) + 90;
      var current = null;
      cats.forEach(function (c) { if (!c.hidden && c.getBoundingClientRect().top - offset <= 0) current = c.id; });
      if (!current) { var firstVisible = cats.filter(function (c) { return !c.hidden; })[0]; current = firstVisible && firstVisible.id; }
      if (current) setActive(current);
    }
    window.addEventListener('scroll', spy, { passive: true });
    spy();

    function norm(s) { return s.toLowerCase().replace(/[’'ʼ`]/g, '').replace(/ё/g, 'е'); }
    function escapeHtml(s) { return s.replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
    function runSearch() {
      var q = norm(search.value.trim());
      clearBtn.classList.toggle('is-visible', !!q);
      var total = 0;
      cats.forEach(function (c) {
        var catName = norm(c.getAttribute('data-name') || '');
        var rowHit = q && [].some.call(c.querySelectorAll('.price-rows .nm'), function (n) { return norm(n.getAttribute('data-raw') || n.textContent).indexOf(q) !== -1; });
        var catMatch = q && !rowHit && catName.indexOf(q) !== -1; // show whole category only if no row matches directly
        var shown = 0;
        c.querySelectorAll('.price-rows li').forEach(function (li) {
          var nmEl = li.querySelector('.nm');
          var raw = nmEl.getAttribute('data-raw') || nmEl.textContent;
          if (!nmEl.hasAttribute('data-raw')) nmEl.setAttribute('data-raw', raw);
          var hit = !q || catMatch || norm(raw).indexOf(q) !== -1;
          li.hidden = !hit;
          if (hit) shown++;
          if (q && !catMatch && hit) {
            var i = norm(raw).indexOf(q);
            nmEl.innerHTML = escapeHtml(raw.slice(0, i)) + '<mark>' + escapeHtml(raw.slice(i, i + q.length)) + '</mark>' + escapeHtml(raw.slice(i + q.length));
          } else { nmEl.textContent = raw; }
        });
        c.hidden = shown === 0;
        total += shown;
      });
      if (empty) empty.classList.toggle('is-visible', total === 0);
      var counter = document.getElementById('price-count');
      if (counter) counter.textContent = q ? ('Знайдено позицій: ' + total) : '';
      spy();
    }
    if (search) {
      search.addEventListener('input', runSearch);
      search.addEventListener('keydown', function (e) { if (e.key === 'Escape') { search.value = ''; runSearch(); } });
      clearBtn.addEventListener('click', function () { search.value = ''; runSearch(); search.focus(); });
    }
  }

  /* ----------------------------------------------------------- Year stamp */
  document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
