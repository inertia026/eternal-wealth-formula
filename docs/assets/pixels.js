/* Pixel scenes, drawn on small canvases and scaled up. No images, no libraries. */
(() => {
const C = {ink:'#1d1633', cream:'#fff6dc', gold:'#ffb400', pink:'#ff3d81', leaf:'#2fc46b', teal:'#00a7b5', red:'#e0313a', white:'#ffffff', grey:'#8d87a3', wood:'#b9713a', wood2:'#8a4b22'};
const BODY = {v8:['#2a52d8','#1b3796'], efc:['#e0531f','#a8380f'], novel:['#a3309c','#6f1d6b'], kse:['#0f8a5f','#0a5f42']};
// 3x5 letters, each row 3 bits
const G = {A:[2,5,7,5,5],B:[6,5,6,5,6],C:[3,4,4,4,3],D:[6,5,5,5,6],E:[7,4,6,4,7],F:[7,4,6,4,4],G:[3,4,5,5,3],H:[5,5,7,5,5],I:[7,2,2,2,7],J:[1,1,1,5,2],K:[5,5,6,5,5],L:[4,4,4,4,7],M:[5,7,7,5,5],N:[6,5,5,5,5],O:[2,5,5,5,2],P:[6,5,6,4,4],Q:[2,5,5,6,3],R:[6,5,6,5,5],S:[3,4,2,1,6],T:[7,2,2,2,2],U:[5,5,5,5,7],V:[5,5,5,5,2],W:[5,5,7,7,5],X:[5,5,2,5,5],Y:[5,5,2,2,2],Z:[7,1,2,4,7],0:[7,5,5,5,7],1:[2,6,2,2,7],2:[6,1,2,4,7],3:[6,1,2,1,6],4:[5,5,7,1,1],5:[7,4,6,1,6],6:[3,4,7,5,7],7:[7,1,2,2,2],8:[7,5,7,5,7],9:[7,5,7,1,6],'-':[0,0,7,0,0],' ':[0,0,0,0,0]};
const box = (g, c, x, y, w, h) => { g.fillStyle = c; g.fillRect(Math.round(x), Math.round(y), w, h); };
function text(g, s, x, y, c) { for (const ch of s) { const m = G[ch] || G[' ']; m.forEach((r, j) => { for (let i = 0; i < 3; i++) if (r >> (2 - i) & 1) box(g, c, x + i, y + j, 1, 1); }); x += 4; } }
function wheel(g, x, y, t) {
  box(g, C.ink, x + 2, y, 7, 11); box(g, C.ink, x, y + 2, 11, 7); box(g, C.ink, x + 1, y + 1, 9, 9);
  box(g, C.gold, x + 3, y + 3, 5, 5); box(g, C.red, x + 4, y + 4, 3, 3);
  const p = [[5,2],[7,3],[8,5],[7,7],[5,8],[3,7],[2,5],[3,3]][Math.floor(t * 9) % 8]; box(g, C.white, x + p[0], y + p[1], 1, 1);
}
const NAME = {v8:'VERSION 8', efc:'EFC-5', novel:'NOVEL', kse:'KSE-100'};
/* the painted truck, 92 wide and 52 high, driving right */
function truck(g, k, x, y, t) {
  const [a, b] = BODY[k], j = Math.floor(t * 6) % 7 === 0 ? 1 : 0; y += j;
  // crates
  const cr = [C.gold, C.leaf, C.pink, C.teal, C.red];
  for (let i = 0; i < 5; i++) { const cx = x + 5 + i * 10, cy = y + (i % 2 ? 8 : 6); box(g, C.ink, cx - 1, cy - 1, 11, 11); box(g, C.wood, cx, cy, 9, 9); box(g, cr[i], cx + 1, cy + 1, 7, 7); box(g, C.wood, cx + 1, cy + 4, 7, 1); box(g, C.cream, cx + 3, cy + 2, 3, 2); }
  // body
  box(g, C.ink, x, y + 15, 60, 27); box(g, a, x + 1, y + 16, 58, 25); box(g, b, x + 1, y + 36, 58, 5);
  box(g, C.gold, x + 1, y + 16, 58, 1); box(g, C.gold, x + 1, y + 35, 58, 1);
  for (let i = 0; i < 14; i++) { const c = [C.gold, C.pink, C.leaf, C.cream][i % 4]; box(g, c, x + 3 + i * 4, y + 18, 2, 1); box(g, c, x + 3 + i * 4, y + 33, 2, 1); }
  box(g, C.cream, x + 9, y + 21, 42, 10); box(g, C.ink, x + 10, y + 22, 40, 8); const n = NAME[k]; text(g, n, x + 30 - n.length * 2 + 1, y + 24, C.gold);
  for (const px of [4, 54]) { box(g, C.gold, px + x, y + 23, 2, 6); box(g, C.pink, px + x - 1, y + 25, 4, 2); }
  // chains
  for (let i = 0; i < 15; i++) { box(g, C.ink, x + 2 + i * 4, y + 42, 1, 2 + (i + Math.floor(t * 4)) % 2); }
  // crown
  box(g, C.ink, x + 59, y + 1, 27, 14); box(g, C.red, x + 60, y + 2, 25, 12);
  for (let i = 0; i < 6; i++) { box(g, C.gold, x + 61 + i * 4, y - 1, 3, 3); box(g, [C.leaf, C.cream][i % 2], x + 61 + i * 4, y + 11, 3, 2); }
  box(g, C.gold, x + 70, y + 4, 5, 5); box(g, C.teal, x + 71, y + 5, 3, 3); box(g, C.cream, x + 63, y + 6, 4, 1); box(g, C.cream, x + 78, y + 6, 4, 1);
  // cab
  box(g, C.ink, x + 61, y + 14, 27, 28); box(g, a, x + 62, y + 15, 25, 26); box(g, C.gold, x + 62, y + 27, 25, 1);
  box(g, C.ink, x + 70, y + 17, 16, 9); box(g, '#aee9f2', x + 71, y + 18, 14, 7); box(g, C.white, x + 73, y + 19, 2, 4); box(g, C.wood2, x + 78, y + 21, 4, 4); box(g, C.ink, x + 78, y + 20, 4, 1);
  box(g, C.leaf, x + 64, y + 30, 6, 6); box(g, C.pink, x + 66, y + 32, 2, 2); box(g, C.gold, x + 85, y + 31, 3, 4); box(g, C.red, x + 74, y + 31, 8, 2); box(g, C.cream, x + 74, y + 34, 8, 1);
  box(g, C.ink, x + 58, y + 40, 34, 3); box(g, C.grey, x + 86, y + 39, 6, 3);
  wheel(g, x + 7, y + 40 - j, t); wheel(g, x + 20, y + 40 - j, t + .3); wheel(g, x + 69, y + 40 - j, t + .5);
}
/* the KSE-100 bus, same size */
function bus(g, x, y, t) {
  const [a, b] = BODY.kse, j = Math.floor(t * 6 + 3) % 9 === 0 ? 1 : 0; y += j;
  box(g, C.ink, x, y + 10, 90, 32); box(g, a, x + 1, y + 11, 88, 30); box(g, b, x + 1, y + 34, 88, 7); box(g, C.cream, x + 1, y + 27, 88, 1);
  for (let i = 0; i < 6; i++) { box(g, C.ink, x + 5 + i * 12, y + 14, 10, 10); box(g, '#aee9f2', x + 6 + i * 12, y + 15, 8, 8); box(g, C.white, x + 7 + i * 12, y + 16, 2, 4); }
  box(g, C.ink, x + 78, y + 14, 11, 14); box(g, '#aee9f2', x + 79, y + 15, 9, 12); text(g, 'KSE-100', x + 24, y + 29, C.cream);
  box(g, C.gold, x + 86, y + 33, 3, 4); box(g, C.red, x + 1, y + 32, 2, 4); box(g, C.ink, x + 10, y + 6, 50, 4); for (let i = 0; i < 5; i++) box(g, cr2[i], x + 12 + i * 9, y + 3, 8, 6);
  wheel(g, x + 12, y + 40 - j, t); wheel(g, x + 66, y + 40 - j, t + .4);
}
const cr2 = [C.wood, C.red, C.gold, C.teal, C.pink];
const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
const rnd = s => () => (s = (s * 16807) % 2147483647) / 2147483647;

function hero(cv) {
  const bad = cv.dataset.weather === 'bad', g = cv.getContext('2d'); let W, H = 118, R, far, near, lamps;
  const sky = bad ? ['#2b2a55','#3d3d70','#56588c','#7577a6','#9a9abd'] : ['#1fa3d8','#49bde3','#7fd4ea','#b9e8ec','#ffe9b0'];
  function size() {
    const s = innerWidth < 700 ? 2 : 3; W = Math.ceil(cv.parentElement.clientWidth / s); cv.width = W; cv.height = H; cv.style.height = H * s + 'px';
    const r = rnd(77), ridge = (base, amp, step) => { const p = []; let h = base; for (let x = 0; x < W * 2 + 80; x++) { if (x % step === 0) h += Math.round((r() - .5) * amp); h = Math.max(base - 22, Math.min(base + 14, h)); p.push(h); } return p; };
    far = ridge(38, 11, 3); near = ridge(17, 6, 4); R = Array.from({length: Math.round(W * .55)}, () => [r() * W, r() * H, 3 + r() * 3]); lamps = W > 300 ? 3 : 2;
  }
  function draw(ms) {
    const t = still ? 1 : ms / 1000, road = H - 36;
    sky.forEach((c, i) => { const y = i * 17; box(g, c, 0, y, W, 17); if (i) for (let x = 0; x < W; x += 4) { box(g, c, x, y - 2, 2, 1); box(g, sky[i - 1], x + 2, y, 2, 1); } });
    if (!bad) { box(g, C.gold, W - 60, 12, 14, 18); box(g, C.gold, W - 62, 14, 18, 14); box(g, '#ffe27a', W - 57, 16, 6, 4); }
    const cl = bad ? ['#1f1d42', '#34335f'] : ['#ffffff', '#d9f3f7'];
    for (let i = 0; i < (bad ? 9 : 4); i++) { const x = ((i * 83 + t * (bad ? 5 : 2)) % (W + 70)) - 60, y = 4 + (i * 13) % 24; box(g, cl[0], x, y + 4, 44, 6); box(g, cl[0], x + 8, y, 22, 5); box(g, cl[1], x + 4, y + 10, 34, 2); }
    if (bad && !still && Math.floor(t * 10) % 67 < 2) { const x = W * .7; for (let i = 0; i < 6; i++) box(g, C.gold, x + (i % 2 ? 3 : 0) - i, 16 + i * 6, 2, 6); }
    const o = Math.floor(t * 3) % W;
    for (let x = 0; x < W; x++) { const h = far[x + (o >> 1) % 80]; box(g, bad ? '#2a2850' : '#5d6bb0', x, road - h, 1, h); if (h > 38) box(g, bad ? '#8c8db3' : C.white, x, road - h, 1, Math.min(6, h - 37)); }
    for (let x = 0; x < W; x++) { const h = near[x + o % 80]; box(g, bad ? '#1f4b45' : '#2c9a56', x, road - h, 1, h); }
    // road
    box(g, '#3a3350', 0, road, W, 36); box(g, C.gold, 0, road, W, 1); box(g, '#2a2440', 0, H - 4, W, 4);
    for (let x = -((t * 40) % 24); x < W; x += 24) box(g, C.cream, x, road + 21, 12, 2);
    const n = 3, tw = 92, span = Math.max(W + tw + 10, n * (tw + 16)), gap = span / n;
    ['novel', 'efc', 'v8'].forEach((k, i) => truck(g, k, ((i * gap + (still ? 60 : t * 11) + gap * .35) % span) - tw, road - 34 + 3, t));
    if (bad) R.forEach(([x, y, v], i) => { const yy = still ? y : (y + t * 40 * v) % H, xx = ((x - (still ? 0 : t * 9 * v)) % W + W) % W; box(g, i % 3 ? '#9fb6e6' : '#d7e4ff', xx, yy, 1, 4); });
    if (!still) requestAnimationFrame(draw);
  }
  size(); addEventListener('resize', () => { size(); if (still) draw(0); }); requestAnimationFrame(draw);
}
/* the editor's checkpost: three trucks wait, five crates carry the names of the chosen shares */
function desk(cv) {
  const g = cv.getContext('2d'), names = cv.dataset.desk.split(' '), H = 118; let W;
  const size = () => { const s = innerWidth < 700 ? 2 : 3; W = Math.ceil(cv.parentElement.clientWidth / s); cv.width = W; cv.height = H; cv.style.height = H * s + 'px'; };
  function man(x, y, t) {
    const n = Math.floor(t * 2) % 8 === 0 ? 1 : 0;
    box(g, C.ink, x - 1, y - 1, 12, 13); box(g, '#c98b5a', x, y + 2, 10, 9); box(g, '#5a4636', x, y, 10, 3); box(g, '#5a4636', x + 1, y - 2, 8, 3); box(g, C.ink, x + 2, y + 5, 3, n ? 1 : 3); box(g, C.ink, x + 7, y + 5, 3, n ? 1 : 3); box(g, '#aee9f2', x + 3, y + 6, 1, n ? 0 : 1); box(g, '#aee9f2', x + 8, y + 6, 1, n ? 0 : 1); box(g, C.ink, x + 4, y + 9, 5, 1);
    box(g, C.ink, x - 3, y + 11, 16, 25); box(g, C.cream, x - 2, y + 12, 14, 23); box(g, C.teal, x - 2, y + 12, 4, 17); box(g, C.teal, x + 8, y + 12, 4, 17); box(g, C.gold, x + 4, y + 15, 1, 1); box(g, C.gold, x + 4, y + 19, 1, 1);
    box(g, C.ink, x - 1, y + 35, 5, 8); box(g, C.ink, x + 6, y + 35, 5, 8);
    const l = Math.round(Math.sin(t * 2) * 2); box(g, C.cream, x + 12, y + 16 + l, 8, 4); box(g, '#c98b5a', x + 20, y + 16 + l, 3, 4); box(g, C.ink, x + 22, y + 12 + l, 2, 5); box(g, C.ink, x + 21, y + 2 + l, 11, 11); box(g, '#d6f6fb', x + 23, y + 4 + l, 7, 7); box(g, C.white, x + 24, y + 5 + l, 2, 2);
  }
  function crate(a, x, y, i) { const c = [C.gold, C.leaf, C.pink, C.teal, C.red][i]; box(g, C.ink, x, y, 38, 15); box(g, C.wood, x + 1, y + 1, 36, 13); box(g, C.wood2, x + 1, y + 11, 36, 1); box(g, c, x + 1, y + 1, 3, 13); box(g, c, x + 34, y + 1, 3, 13); box(g, C.cream, x + 5, y + 3, 28, 7); text(g, a.slice(0, 6), x + 19 - Math.min(a.length, 6) * 2 + 1, y + 4, C.ink); }
  function draw(ms) {
    const t = still ? 1 : ms / 1000, road = H - 34, wide = W > 300, post = wide ? Math.round(W * .52) : W - 136;
    ['#ffcf6b', '#ffb98a', '#f79a9a', '#c98bb8', '#8e84c4'].reverse().forEach((c, i) => { box(g, c, 0, i * 17, W, 17); });
    box(g, '#fff0b8', W - 70, 40, 22, 26); box(g, '#fff0b8', W - 72, 43, 26, 20);
    for (let x = 0; x < W; x++) { const h = 24 + Math.round(9 * Math.sin(x / 21) + 5 * Math.sin(x / 8.3)); box(g, '#7a5d9c', x, road - h, 1, h); const k = 9 + Math.round(4 * Math.sin(x / 13 + 2)); box(g, '#3f7d57', x, road - k, 1, k); }
    box(g, '#3a3350', 0, road, W, 34); box(g, C.gold, 0, road, W, 1); for (let x = 6; x < W; x += 24) box(g, C.cream, x, road + 21, 12, 2);
    ['novel', 'efc', 'v8'].forEach((k, i) => truck(g, k, post - 100 * (i + 1) + 2, road - 32, t));
    // checkpost with a striped barrier
    box(g, C.ink, post, road - 58, 5, 72); box(g, C.ink, post + 78, road - 58, 5, 72); box(g, C.ink, post - 6, road - 70, 95, 15); box(g, C.red, post - 5, road - 69, 93, 13); text(g, 'EDITOR CHECKPOST', post + 10, road - 65, C.cream);
    for (let i = 0; i < 9; i++) box(g, i % 2 ? C.cream : C.red, post + 5 + i * 3, road - 6 - i * 4, 4, 4);
    man(post + 42, road - 28, t);
    const cx = post + 92, up = Math.floor(t / 1.1) % 14; names.forEach((a, i) => { const n = names.length - 1 - i, lift = !still && up === n ? 2 : 0; crate(a, cx + (n % 2 ? 3 : 0), road - 4 - n * 15 - lift + (wide ? 0 : 2), i); });
    if (!still) setTimeout(() => requestAnimationFrame(draw), 70);
  }
  size(); addEventListener('resize', () => { size(); if (still) draw(0); }); requestAnimationFrame(draw);
}
function small(cv) {
  const g = cv.getContext('2d'); cv.width = 94; cv.height = 54; const k = cv.dataset.truck;
  const draw = ms => { g.clearRect(0, 0, 94, 54); const t = still ? 1 : ms / 1000; k === 'kse' ? bus(g, 1, 2, t) : truck(g, k, 1, 2, t); if (!still) setTimeout(() => requestAnimationFrame(draw), 90); };
  requestAnimationFrame(draw);
}
document.querySelectorAll('canvas[data-weather]').forEach(hero); document.querySelectorAll('canvas[data-desk]').forEach(desk); document.querySelectorAll('canvas[data-truck]').forEach(small);

/* countdown */
document.querySelectorAll('[data-until]').forEach(e => { const d = Math.ceil((new Date(e.dataset.until) - Date.now()) / 864e5); if (d > 0) e.textContent = d === 1 ? '1 day to go' : d + ' days to go'; });

/* line chart with a crosshair */
document.querySelectorAll('[data-chart]').forEach(async box => {
  const D = await (await fetch('data/history.json')).json(), S = [['v8', 'Version 8'], ['efc', 'EFC-5'], ['novel', 'Novel'], ['kse', 'KSE-100']], NS = 'http://www.w3.org/2000/svg';
  let from = '2022-09-01'; box.innerHTML = '<div class="switch" role="group" aria-label="Years"><button data-f="2022-09-01">Since September 2022</button><button data-f="2015-01-01">Since 2015</button></div><div class="keys">' + S.map(([k, t]) => `<span><i class="${k}"></i>${t}</span>`).join('') + '</div><div class="plot"></div>';
  const plot = box.querySelector('.plot'), el = (n, a, p, t) => { const e = document.createElementNS(NS, n); for (const k in a) e.setAttribute(k, a[k]); if (t != null) e.textContent = t; p.append(e); return e; };
  function draw() {
    plot.innerHTML = ''; box.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', b.dataset.f === from));
    const W = Math.max(320, plot.clientWidth), H = 340, a = D.dates.findIndex(d => d >= from), X = D.dates.slice(a), L = 70, Rr = W < 560 ? 14 : 96, T = 14, B = 28;
    const Y = S.map(([k]) => D[k].slice(a).map(v => v / D[k][a] * 100)), top = Math.max(...Y.flat()), raw = top / 5, mag = 10 ** Math.floor(Math.log10(raw)), step = [1, 2, 2.5, 5, 10].map(m => m * mag).find(m => m >= raw), max = Math.ceil(top / step) * step;
    const x = i => L + i / (X.length - 1) * (W - L - Rr), y = v => T + (1 - v / max) * (H - T - B), s = el('svg', {viewBox: `0 0 ${W} ${H}`, width: '100%', height: H, role: 'img', 'aria-label': 'What Rs 100 became with each formula and with the KSE-100'}, plot);
    for (let v = 0; v <= max + 1; v += step) { el('line', {x1: L, x2: W - Rr, y1: y(v), y2: y(v), class: 'grid'}, s); el('text', {x: L - 8, y: y(v) + 4, 'text-anchor': 'end'}, s, 'Rs ' + Math.round(v).toLocaleString('en')); }
    let lastX = -99; X.forEach((d, i) => { if (i && d.slice(0, 4) !== X[i - 1].slice(0, 4) && x(i) - lastX > 44) { el('text', {x: x(i), y: H - 8, 'text-anchor': 'middle'}, s, d.slice(0, 4)); lastX = x(i); } });
    // pixel steps
    S.forEach(([k], n) => { let p = `M${x(0)},${y(100)}`; Y[n].forEach((v, i) => { if (i) p += `H${x(i).toFixed(1)}V${y(v).toFixed(1)}`; }); el('path', {d: p, class: 'ln ' + k}, s); });
    if (Rr > 50) { const e = S.map(([k, t], n) => [y(Y[n].at(-1)), t, k]).sort((p, q) => p[0] - q[0]); e.forEach((q, i) => { if (i) q[0] = Math.max(q[0], e[i - 1][0] + 16); el('rect', {x: W - Rr + 6, y: q[0] - 4, width: 8, height: 8, class: 'dot ' + q[2]}, s); el('text', {x: W - Rr + 18, y: q[0] + 4, class: 'end'}, s, q[1]); }); }
    const cross = el('line', {y1: T, y2: H - B, class: 'cross', visibility: 'hidden'}, s), tip = document.createElement('div'); tip.className = 'tip'; tip.hidden = true; plot.append(tip);
    const show = px => { const i = Math.max(0, Math.min(X.length - 1, Math.round((px - L) / (W - L - Rr) * (X.length - 1)))); cross.setAttribute('x1', x(i)); cross.setAttribute('x2', x(i)); cross.setAttribute('visibility', 'visible'); tip.hidden = false; tip.replaceChildren(Object.assign(document.createElement('b'), {textContent: new Date(X[i]).toLocaleDateString('en-GB', {day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC'})}), ...S.map(([k, t], n) => { const r = document.createElement('div'); r.innerHTML = `<i class="${k}"></i><span></span><strong></strong>`; r.children[1].textContent = t; r.children[2].textContent = 'Rs ' + Math.round(Y[n][i]).toLocaleString('en'); return r; })); tip.style.left = Math.min(x(i) + 12, W - 190) + 'px'; };
    s.addEventListener('pointermove', e => show((e.clientX - s.getBoundingClientRect().left) / s.getBoundingClientRect().width * W)); s.addEventListener('pointerleave', () => { tip.hidden = true; cross.setAttribute('visibility', 'hidden'); });
  }
  box.addEventListener('click', e => { if (e.target.dataset.f) { from = e.target.dataset.f; draw(); } }); draw(); let w = innerWidth; addEventListener('resize', () => { if (w !== innerWidth) { w = innerWidth; draw(); } });
});
})();
