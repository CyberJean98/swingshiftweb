/* Swing Shift Web: the one moving statement. Each word turns from half ink to ink as the statement
   crosses the screen; reduced motion or no script shows it in full ink. Screen readers get the plain text. */
(function () {
  var el = document.querySelector('.ssw-statement');
  if (!el || !('IntersectionObserver' in window)) return;
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var text = el.textContent.replace(/\s+/g, ' ').trim();
  var strong = el.querySelector('strong');
  var strongText = strong ? strong.textContent.trim() : '';
  var sr = document.createElement('span');
  sr.className = 'screen-reader-text';
  sr.textContent = text;
  var vis = document.createElement('span');
  vis.setAttribute('aria-hidden', 'true');
  var before = strongText ? text.slice(0, text.indexOf(strongText)) : text;
  var after = strongText ? text.slice(text.indexOf(strongText) + strongText.length) : '';
  function add(str, isStrong) {
    str.split(/(\s+)/).forEach(function (w) {
      if (!w) return;
      if (/^\s+$/.test(w)) { vis.appendChild(document.createTextNode(w)); return; }
      var s = document.createElement('span');
      s.className = 'ssw-w' + (isStrong ? ' ssw-w--strong' : '');
      s.textContent = w;
      vis.appendChild(s);
    });
  }
  add(before, false); if (strongText) add(strongText, true); add(after, false);
  el.textContent = '';
  el.appendChild(sr); el.appendChild(vis);
  el.classList.add('is-split');
  var words = vis.querySelectorAll('.ssw-w');
  var ticking = false;
  function update() {
    ticking = false;
    var r = el.getBoundingClientRect(), vh = window.innerHeight;
    var start = vh * 0.85, end = vh * 0.45;
    var t = Math.min(1, Math.max(0, (start - r.top) / Math.max(1, (start - end) + r.height)));
    var k = Math.round(t * words.length);
    for (var i = 0; i < words.length; i++) words[i].classList.toggle('is-on', i < k);
  }
  function onScroll() { if (!ticking) { ticking = true; requestAnimationFrame(update); } }
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);
  update();
})();
/* Underline the menu link of the section on screen as the page scrolls. */
(function () {
  if (!('IntersectionObserver' in window)) return;
  var links = Array.prototype.slice.call(document.querySelectorAll('.ssw-nav a[href*="#"]'));
  var byId = {};
  links.forEach(function (a) { var id = a.getAttribute('href').split('#')[1]; if (id && document.getElementById(id)) byId[id] = a; });
  var ids = Object.keys(byId);
  if (!ids.length) return;
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      var a = byId[e.target.id];
      if (e.isIntersecting) { links.forEach(function (l) { l.removeAttribute('aria-current'); }); a.setAttribute('aria-current', 'true'); }
      else if (a.getAttribute('aria-current') === 'true') a.removeAttribute('aria-current');
    });
  }, { rootMargin: '-45% 0px -50% 0px' });
  ids.forEach(function (id) { io.observe(document.getElementById(id)); });
})();
