// La moneda amarilla del ícono viaja de sección en sección al hacer scroll.
(function () {
  var coin = document.getElementById('coin'), top = document.getElementById('top'), dots = document.getElementById('dots');
  var targets = [1, 2, 3, 4].map(function (i) { return document.querySelector('[data-coin="' + i + '"]'); });
  var sections = Array.prototype.slice.call(document.querySelectorAll('main section'));
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  function center(el) { var r = el.getBoundingClientRect(); return { x: r.left + r.width / 2, y: r.top + r.height / 2 }; }
  function frame() {
    var vh = innerHeight, cw = coin.offsetWidth, ch = coin.offsetHeight, p = 0;
    sections.forEach(function (s, i) {
      var r = s.getBoundingClientRect();
      if (r.top <= vh * 0.5) p = i + Math.min(1, Math.max(0, (vh * 0.5 - r.top) / r.height));
    });
    p = Math.min(3, Math.max(0, p - 0.5));
    var i = Math.floor(p), j = Math.min(3, i + 1), t = p - i;
    if (reduce) t = Math.round(t);
    var e = t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;
    var a = center(targets[i]), b = center(targets[j]);
    var x = a.x + (b.x - a.x) * e, y = a.y + (b.y - a.y) * e - Math.sin(Math.PI * e) * vh * 0.18;
    var sa = +(targets[i].dataset.scale || 1), sb = +(targets[j].dataset.scale || 1), s = sa + (sb - sa) * e;
    coin.style.transform = 'translate(' + (x - cw / 2) + 'px,' + (y - ch / 2) + 'px) rotate(' + (Math.sin(Math.PI * e) * -18) + 'deg) scale(' + s + ')';
    var k = Math.min(3, Math.round(p)), dark = sections[k].dataset.dark === '1';
    top.classList.toggle('dark', dark); dots.classList.toggle('dark', dark);
    Array.prototype.forEach.call(dots.children, function (d, n) { d.classList.toggle('on', n === k); });
    coin.classList.add('ready');
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);
})();
