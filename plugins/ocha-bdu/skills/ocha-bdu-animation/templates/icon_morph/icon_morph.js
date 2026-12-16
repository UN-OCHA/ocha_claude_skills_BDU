/* Icon morph player (ocha-bdu-animation, templates/icon_morph). Plays every [data-icon-morph] block on the page.
   Timing constants below; see references/icon-morph.md for what each does and why. */
[].forEach.call(document.querySelectorAll('[data-icon-morph]'), function (root) {
  var svg = root.querySelector('svg'), body = svg.querySelector('.im-body');
  var STEP = 3, MORPH = 0.38, SETTLE = 0.28, TILT = 1.5, PREP_SIZE = 0.06, TURN_UP = 0.2, RETURN = 0.7, DIP = 0.2, IN_AT = 0.24, IN = 0.5, OUT = 0.18, SPREAD_IN = 0.5, SPREAD_OUT = 0.12;

  var clamp = function (v) { return v < 0 ? 0 : v > 1 ? 1 : v; };
  var inOut = function (p) { return p < 0.5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2; };
  var easeIn = function (p) { return p * p * p; };
  // Ease-out that passes the target by a little and comes back (c sets how far).
  var back = function (p, c) { var q = p - 1; return 1 + (c + 1) * q * q * q + c * q * q; };
  var settle = function (p) { var c = 1.0, q = p - 1; return 1 + (c + 1) * q * q * q + c * q * q; };

  // The main shape: a rounded rectangle (optionally narrowed at the top and turned), drawn from its numbers.
  // Blending the numbers of two of them always gives another clean geometric shape, never a blob.
  function shape(c) {
    var cx = c[0], cy = c[1], w = c[2] / 2, h = c[3] / 2, a = c[4] * Math.PI / 180, t = c[5];
    var P = [[-w * (1 - t), -h], [w * (1 - t), -h], [w, h], [-w, h]], cut = [], i;
    for (i = 0; i < 4; i++) {
      var A = P[(i + 3) % 4], B = P[i], C = P[(i + 1) % 4];
      var u = [A[0] - B[0], A[1] - B[1]], v = [C[0] - B[0], C[1] - B[1]], lu = Math.hypot(u[0], u[1]), lv = Math.hypot(v[0], v[1]);
      var half = Math.acos(Math.max(-1, Math.min(1, (u[0] * v[0] + u[1] * v[1]) / lu / lv))) / 2;
      cut.push({ B: B, u: [u[0] / lu, u[1] / lu], v: [v[0] / lv, v[1] / lv], d: Math.max(0, c[6 + i]) / Math.tan(half), tan: Math.tan(half), lu: lu, lv: lv });
    }
    for (i = 0; i < 4; i++) {                                  // two corners can't use more than their side
      var k = cut[i], nx = cut[(i + 1) % 4], f = k.lv / Math.max(k.lv, k.d + nx.d);
      k.f = Math.min(k.f || 1, f); nx.f = Math.min(nx.f || 1, f);
    }
    var cs = Math.cos(a), sn = Math.sin(a), pt = function (x, y) { return (cx + x * cs - y * sn).toFixed(3) + ' ' + (cy + x * sn + y * cs).toFixed(3); };
    var d = '';
    cut.forEach(function (k, n) {
      var dd = k.d * k.f, rr = dd * k.tan;
      var p1 = pt(k.B[0] + k.u[0] * dd, k.B[1] + k.u[1] * dd), p2 = pt(k.B[0] + k.v[0] * dd, k.B[1] + k.v[1] * dd);
      d += (n ? 'L' : 'M') + p1 + (rr > 0.01 ? 'A' + rr.toFixed(3) + ' ' + rr.toFixed(3) + ' 0 0 1 ' + p2 : '');
    });
    return d + 'Z';
  }
  function blend(a, b, e) {
    return a.map(function (v, i) {
      var to = b[i];
      if (i === 4) { var dA = ((to - v + 540) % 360) - 180; return v + dA * e; }   // turn the short way
      return v + (to - v) * e;
    });
  }

  var sets = [].map.call(svg.querySelectorAll('.im-set'), function (g) {
    var turn = 0, f = g.getAttribute('data-fit').split(' ').map(Number), c = g.getAttribute('data-core').split(' ').map(Number);
    return {
      g: g, tf: g.getAttribute('transform'),
      core: [c[0] * f[0] + f[1], c[1] * f[0] + f[2], c[2] * f[0], c[3] * f[0], c[4], c[5]].concat(c.slice(6).map(function (r) { return r * f[0]; })),
      parts: [].map.call(g.children, function (el, i) {
        turn = i ? turn + Number(el.getAttribute('data-s')) : 0;
        var o = el.getAttribute('data-o').split(' ').map(Number);
        return { el: el, m: el.getAttribute('data-m'), x: o[0], y: o[1], k: turn };
      })
    };
  });
  sets.forEach(function (s, i) { s.n = s.parts[s.parts.length - 1].k + 1; s.from = sets[(i + sets.length - 1) % sets.length].core; });

  // v: 0 = absent, 1 = in place (a little more while settling); out: true when leaving.
  function pose(p, v, out) {
    var sx = v, sy = v, r = 0, ty = 0;
    if (p.m === 'x') sy = v > 0.02 ? Math.min(1, 0.55 + 0.45 * v) : 0;
    if (p.m === 'y') sx = v > 0.02 ? Math.min(1, 0.55 + 0.45 * v) : 0;
    if (p.m === 'up') sx = v > 0.02 ? 1 : 0;
    if (p.m === 'drop') { ty = -9 * (1 - v); sx = sy = Math.min(1.02, Math.max(0, v)); if (out) ty = 4 * (1 - v); }
    if (p.m === 'drip') { ty = out ? 8 * (1 - v) : -4 * (1 - v); }
    if (p.m === 'swing') r = 38 * (1 - v);
    if (p.m === 'swing-') r = -38 * (1 - v);
    if (v < 0.01) { p.el.setAttribute('visibility', 'hidden'); return; }
    p.el.removeAttribute('visibility');
    p.el.setAttribute('transform', 'translate(' + p.x.toFixed(3) + ' ' + (p.y + ty).toFixed(3) + ') rotate(' + r.toFixed(2) + ') scale(' + sx.toFixed(4) + ' ' + sy.toFixed(4) + ') translate(' + -p.x + ' ' + -p.y + ')');
  }

  function render(t) {
    var total = sets.length * STEP; t = ((t % total) + total) % total;
    var cur = Math.floor(t / STEP), u = t - cur * STEP, s = sets[cur], n = s.n;
    sets.forEach(function (o, i) { if (i !== cur) o.g.setAttribute('visibility', 'hidden'); else o.g.removeAttribute('visibility'); });
    // While the shape changes it shrinks a little and turns away, so the in-between shapes are hard to read;
    // the new shape turns back the other way, lands with a small bounce and settles.
    var half = MORPH / 2, sc = 1;
    if (u < half) sc = 1 - DIP * inOut(u / half);
    else if (u < MORPH + SETTLE) sc = 1 - DIP + DIP * back(clamp((u - half) / (half + SETTLE)), 2.2);
    var gi = Math.min(0.08, SPREAD_IN / Math.max(n - 1, 1)), go = Math.min(0.05, SPREAD_OUT / Math.max(n - 1, 1));
    // Like pressing a button: the icon is pressed in (shrinks a little, turns a touch), and letting go sets
    // off the change at once: it comes apart while springing back, past full size and past straight the other
    // way, and settles as the next icon takes shape.
    var firstOut = STEP - OUT - (n - 1) * go, rot = 0, size = 1, q = -1;
    var swing = function (q) { return TILT * (1 - back(clamp(q), 4)); };
    if (u >= firstOut - TURN_UP && u < firstOut) { var a = inOut((u - firstOut + TURN_UP) / TURN_UP); rot = TILT * a; size = 1 - PREP_SIZE * a; }
    else if (u >= firstOut) q = (u - firstOut) / RETURN;
    else { var pn = sets[(cur + sets.length - 1) % sets.length].n, pgo = Math.min(0.05, SPREAD_OUT / Math.max(pn - 1, 1)); q = (u + OUT + (pn - 1) * pgo) / RETURN; }
    if (q >= 0 && q < 1) { rot = swing(q); size = 1 - PREP_SIZE * (1 - back(Math.min(1, q * 1.6), 2.5)); }
    var whole = rot || size !== 1 ? 'translate(24 24) rotate(' + rot.toFixed(2) + ') scale(' + size.toFixed(4) + ') translate(-24 -24) ' : '';
    s.g.setAttribute('transform', whole + s.tf);
    var outer = whole + (sc === 1 ? '' : 'translate(24 24) scale(' + sc.toFixed(4) + ') translate(-24 -24) ');
    body.setAttribute('d', shape(u < MORPH ? blend(s.from, s.core, inOut(u / MORPH)) : s.core));
    outer ? body.setAttribute('transform', outer) : body.removeAttribute('transform');
    s.parts.forEach(function (p) {
      var k = p.k;
      var outAt = STEP - OUT - k * go;                       // last in, first out
      if (u >= outAt) pose(p, 1 - easeIn(clamp((u - outAt) / OUT)), true);
      else { var q = clamp((u - IN_AT - k * gi) / IN); pose(p, q <= 0 ? 0 : settle(q), false); }
    });
  }
  root.morphRender = render;            // for checks: draw any moment of the loop

  var START = 1.5;                                           // begin with the first icon complete
  render(START);
  if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var clock = START, last = null, raf = null;
  function tick(now) { if (last !== null) clock += Math.min(0.1, (now - last) / 1000); last = now; render(clock); raf = requestAnimationFrame(tick); }
  function play() { if (raf === null) { last = null; raf = requestAnimationFrame(tick); } }
  function stop() { if (raf !== null) { cancelAnimationFrame(raf); raf = null; } }
  root.morphStop = stop;
  if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { es[es.length - 1].isIntersecting ? play() : stop(); }).observe(root);
  else play();
});
