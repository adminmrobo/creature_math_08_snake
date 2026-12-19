// 6장 실험: 가장 빠른 굽힘 — 굽힘 A에 따른 빠르기 곡선에서 꼭대기 찾기
import { panel, loop, C, label } from '../chapter.js';
import { bodyShape, solveMotion, bestAngle } from '../snake-core.js';
import { frame, MiniSnake, drawSnake, drawTrail, grid } from './common.js';
function measure(A, r) {                                   // 짧게 돌려 물결 한 번(1초)에 나아간 거리 재기
  const p = { L: 1, segs: 24, amp: A, waves: 1, freq: 1 }, dt = 1 / 30;
  let X = 0, Y = 0, psi = 0, s0, s1, x1 = 0;
  for (let k = 0; k < 60; k++) {
    s0 = bodyShape(k * dt, p, 0, s0); s1 = bodyShape(k * dt + dt, p, 0, s1);
    const [Vx, Vy, W] = solveMotion(s0, s1, dt, r);
    X += (Math.cos(psi) * Vx - Math.sin(psi) * Vy) * dt; Y += (Math.sin(psi) * Vx + Math.cos(psi) * Vy) * dt; psi += W * dt;
    if (k === 29) x1 = X;
  }
  return Math.hypot(X - x1, Y);
}
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'A', label: '최대 굽힘 A (라디안)', min: 0.1, max: 1.6, step: 0.02, value: 1.0 },
    { key: 'r', label: '마찰 비 r', min: 2, max: 50, step: 1, value: 10, dp: 0 },
  ] });
  const g = p.g, sn = new MiniSnake({ freq: 1 });
  let curve = null, key = '', cam = 0;
  p.st.onReset = () => { sn.reset(); cam = 0; };
  loop(p, dt => { sn.p.amp = p.val.A; sn.p.ratio = p.val.r; sn.step(dt); }, () => {
    if (key !== String(p.val.r)) { key = String(p.val.r); curve = []; for (let i = 0; i <= 15; i++) { const A = 0.1 + 1.5 * i / 15; curve.push([A, measure(A, p.val.r)]); } }
    cam += (sn.X - cam) * 0.08;
    const F = frame(260 - cam * 180, 220, 180);
    g.fillStyle = C.bg; g.fillRect(0, 0, 520, 420); g.save(); g.beginPath(); g.rect(0, 0, 520, 420); g.clip();
    grid(g, F, 520, 420, 0.25); drawTrail(g, F, sn.trail); drawSnake(g, F, sn, { width: 13 }); g.restore();
    const gx = 555, gy = 40, gw = 300, gh = 300, vmax = Math.max(...curve.map(c => c[1])) * 1.15 || 1;
    g.fillStyle = '#0e2536'; g.fillRect(520, 0, 360, 420); g.strokeStyle = 'rgba(255,255,255,.3)'; g.strokeRect(gx, gy, gw, gh);
    const X = A => gx + gw * (A - 0.1) / 1.5, Y = v => gy + gh * (1 - v / vmax);
    g.strokeStyle = C.cyan; g.lineWidth = 2; g.beginPath(); curve.forEach(([A, v], i) => i ? g.lineTo(X(A), Y(v)) : g.moveTo(X(A), Y(v))); g.stroke(); g.lineWidth = 1;
    const top = curve.reduce((a, b) => (b[1] > a[1] ? b : a));
    g.fillStyle = C.amber; g.beginPath(); g.arc(X(top[0]), Y(top[1]), 6, 0, 7); g.fill();
    label(g, `꼭대기 A ≈ ${top[0].toFixed(1)}`, X(top[0]) - 30, Y(top[1]) - 12, C.amber, 12);
    let i = 0; while (i < curve.length - 2 && curve[i + 1][0] < p.val.A) i++;
    const [a0, v0] = curve[i], [a1, v1] = curve[i + 1], vNow = v0 + (v1 - v0) * (p.val.A - a0) / (a1 - a0);
    g.fillStyle = C.coral; g.beginPath(); g.arc(X(p.val.A), Y(vNow), 6, 0, 7); g.fill();
    label(g, '굽힘 A →', gx + gw - 60, gy + gh + 18, C.sub, 12); label(g, '물결 한 번에 전진', gx, gy - 12, C.text, 12);
    const b = bestAngle(p.val.r);
    label(g, '분홍 점 = 지금 굽힘, 주황 = 가장 빠른 굽힘', 12, 410, C.text, 12);
    p.read.textContent = `지금 굽힘 A = ${p.val.A.toFixed(2)} (${(p.val.A * 180 / Math.PI).toFixed(0)}도) → 물결 한 번에 ${vNow.toFixed(3)} 전진 · 엔진 곡선의 꼭대기 A ≈ ${top[0].toFixed(1)}\n`
      + `지그재그 몸 식으로는 r = ${p.val.r}에서 ${b.deg.toFixed(1)}도일 때 가장 빠름 (속도 비율 ${b.v.toFixed(3)})`;
  });
}
