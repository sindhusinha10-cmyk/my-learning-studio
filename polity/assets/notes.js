/* Polity Notes — small progressive-enhancement layer.
   No dependencies, works from file:// as well as http://. */
(function () {
  'use strict';

  /* ---------- theme ---------- */
  var root = document.documentElement;
  var saved = null;
  try { saved = localStorage.getItem('polity-theme'); } catch (e) {}
  if (saved) root.setAttribute('data-theme', saved);

  function toggleTheme() {
    var next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    root.setAttribute('data-theme', next);
    try { localStorage.setItem('polity-theme', next); } catch (e) {}
    var b = document.querySelector('[data-theme-toggle]');
    if (b) b.textContent = next === 'dark' ? '☀' : '◐';
  }

  /* ---------- reading progress ---------- */
  function progress() {
    var bar = document.querySelector('.readbar');
    if (!bar) return;
    var h = document.documentElement;
    var max = h.scrollHeight - h.clientHeight;
    var pct = max > 0 ? (h.scrollTop / max) * 100 : 0;
    bar.style.width = Math.min(100, Math.max(0, pct)) + '%';
  }

  /* ---------- scrollspy ---------- */
  function scrollspy() {
    var links = [].slice.call(document.querySelectorAll('.sidebar a[data-spy]'));
    if (!links.length) return;
    var targets = links.map(function (a) {
      return document.getElementById(a.getAttribute('href').slice(1));
    });
    function update() {
      var y = window.scrollY + 110;
      var current = null;
      for (var i = 0; i < targets.length; i++) {
        var t = targets[i];
        if (t && t.offsetTop <= y) current = links[i];
      }
      links.forEach(function (l) { l.classList.remove('active'); });
      if (current) current.classList.add('active');
    }
    window.addEventListener('scroll', update, { passive: true });
    window.addEventListener('resize', update);
    update();
  }

  /* ---------- mobile sidebar ---------- */
  function mobileNav() {
    var btn = document.querySelector('[data-nav-toggle]');
    var sb = document.querySelector('.sidebar');
    if (!btn || !sb) return;
    btn.addEventListener('click', function () {
      document.body.classList.toggle('nav-open');
    });
    sb.addEventListener('click', function (e) {
      if (e.target.tagName === 'A' && window.innerWidth < 980) {
        document.body.classList.remove('nav-open');
      }
    });
  }

  /* ---------- quiz: reveal all / hide all ---------- */
  function quizTools() {
    document.querySelectorAll('[data-quiz-reveal]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var scope = document.querySelector(btn.getAttribute('data-quiz-reveal'));
        if (!scope) return;
        var open = btn.getAttribute('data-state') !== 'open';
        scope.querySelectorAll('details').forEach(function (d) { d.open = open; });
        btn.setAttribute('data-state', open ? 'open' : 'closed');
        btn.textContent = open ? 'Hide all answers' : 'Reveal all answers';
      });
    });
  }

  /* ---------- copy link to heading ---------- */
  function headingAnchors() {
    document.querySelectorAll('h2[id], h3[id]').forEach(function (h) {
      h.style.cursor = 'pointer';
      h.title = 'Click to copy a link to this section';
      h.addEventListener('click', function () {
        var url = location.origin + location.pathname + '#' + h.id;
        if (navigator.clipboard) {
          navigator.clipboard.writeText(url).then(function () {
            var old = h.dataset.flash;
            h.dataset.flash = '1';
            setTimeout(function () { if (old === undefined) delete h.dataset.flash; }, 900);
          });
        }
        history.replaceState(null, '', '#' + h.id);
      });
    });
  }

  /* ---------- hub filter ---------- */
  function hubFilter() {
    var input = document.querySelector('[data-filter]');
    if (!input) return;
    var items = [].slice.call(document.querySelectorAll('[data-filterable]'));
    input.addEventListener('input', function () {
      var q = input.value.trim().toLowerCase();
      items.forEach(function (el) {
        var hit = !q || el.textContent.toLowerCase().indexOf(q) !== -1;
        el.style.display = hit ? '' : 'none';
      });
    });
  }

  /* ---------- press "/" to search ---------- */
  function hotkeySearch() {
    var input = document.querySelector('[data-filter]');
    if (!input) return;
    document.addEventListener('keydown', function (e) {
      if (e.key === '/' && document.activeElement !== input) {
        e.preventDefault(); input.focus();
      }
    });
  }

  document.addEventListener('DOMContentLoaded', function () {
    var tb = document.querySelector('[data-theme-toggle]');
    if (tb) {
      tb.textContent = root.getAttribute('data-theme') === 'dark' ? '☀' : '◐';
      tb.addEventListener('click', toggleTheme);
    }
    var pb = document.querySelector('[data-print]');
    if (pb) pb.addEventListener('click', function () { window.print(); });

    window.addEventListener('scroll', progress, { passive: true });
    window.addEventListener('resize', progress);
    progress();
    scrollspy();
    mobileNav();
    quizTools();
    headingAnchors();
    hubFilter();
    hotkeySearch();
  });
})();

/* ---- story figures: reveal groups in reading order, once, on scroll ---- */
(function () {
  var svgs = document.querySelectorAll('svg[data-story]');
  if (!svgs.length) return;

  function play(svg) {
    svg.classList.remove('is-live');
    void svg.getBoundingClientRect();   /* force reflow so the animation restarts */
    svg.classList.add('is-live');
  }

  svgs.forEach(function (svg) {
    var fig = svg.closest('figure');
    if (fig && !fig.querySelector('.replay')) {
      var btn = document.createElement('button');
      btn.className = 'replay';
      btn.type = 'button';
      btn.textContent = '↺ replay';
      btn.addEventListener('click', function () { play(svg); });
      fig.insertBefore(btn, svg);
    }
    if (!('IntersectionObserver' in window)) { play(svg); return; }
    var seen = false;
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting && !seen) { seen = true; play(svg); io.disconnect(); }
      });
    }, { threshold: 0.25 });
    io.observe(svg);
  });

  /* ---------- automatic stage tagging ---------- */
  document.querySelectorAll('.stage').forEach(function (el) {
    var txt = el.textContent || '';
    if (txt.indexOf('Stage A') !== -1) el.setAttribute('data-stage', 'A');
    else if (txt.indexOf('Stage B') !== -1) el.setAttribute('data-stage', 'B');
    else if (txt.indexOf('Stage C') !== -1) el.setAttribute('data-stage', 'C');
  });
})();

/* wide comparison tables: drag to pan, and a vertical wheel moves them sideways */
document.querySelectorAll('.gridwrap').forEach(function (g) {
  var down = false, sx = 0, sl = 0;
  g.addEventListener('pointerdown', function (e) {
    if (e.target.closest('a')) return;
    down = true; sx = e.clientX; sl = g.scrollLeft; g.classList.add('dragging');
    try { g.setPointerCapture(e.pointerId); } catch (_) {}
  });
  g.addEventListener('pointermove', function (e) {
    if (!down) return;
    g.scrollLeft = sl - (e.clientX - sx);
  });
  ['pointerup', 'pointercancel', 'pointerleave'].forEach(function (t) {
    g.addEventListener(t, function () { down = false; g.classList.remove('dragging'); });
  });
  g.addEventListener('wheel', function (e) {
    if (e.shiftKey || Math.abs(e.deltaX) > Math.abs(e.deltaY)) {
      g.scrollLeft += e.deltaY; e.preventDefault();
    }
  }, { passive: false });
});
