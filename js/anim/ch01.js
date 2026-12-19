// 1장 실험: 사인파 — 진폭 A와 파장 λ로 S자 그리기
import { panel, loop, C, label } from '../chapter.js';
import { sineY, maxSlope } from '../snake-core.js';
import { frame } from './common.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'A', label: '진폭 A (옆으로 흔드는 크기)', min: 0.02, max: 0.3, step: 0.01, value: 0.1 },
    { key: 'lam', label: '파장 λ (S자 한 번의 길이)', min: 0.3, max: 2, step: 0.05, value: 1 },
  ], toggles: [{ key: 'tan', label: '가장 가파른 기울기 선 보기', value: true }] });
  const g = p.g, F = frame(60, 210, 380);
  let px = 0.25;
  p.cv.style.touchAction = 'none';
  const pick = e => { const r = p.cv.getBoundingClientRect(); px = Math.max(0, Math.min(2, F.ix((e.clientX - r.left) * 880 / r.width))); };
  let hold = false;
  p.cv.addEventListener('pointerdown', e => { hold = true; pick(e); p.cv.setPointerCapture(e.pointerId); });
  p.cv.addEventListener('pointermove', e => { if (hold) pick(e); });
  p.cv.addEventListener('pointerup', () => { hold = false; });
  loop(p, () => {}, () => {
    const { A, lam } = p.val;
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 420);
    g.strokeStyle = C.grid; for (let x = 0; x <= 2; x += 0.25) { g.beginPath(); g.moveTo(F.X(x), 40); g.lineTo(F.X(x), 380); g.stroke(); }
    g.strokeStyle = 'rgba(255,255,255,.3)'; g.beginPath(); g.moveTo(F.X(0), F.Y(0)); g.lineTo(F.X(2), F.Y(0)); g.stroke();
    // 몸 (굵은 초록) — 머리는 왼쪽
    g.lineCap = 'round'; g.strokeStyle = C.green; g.lineWidth = 14; g.beginPath();
    for (let i = 0; i <= 300; i++) { const x = 2 * i / 300; i ? g.lineTo(F.X(x), F.Y(sineY(x, A, lam))) : g.moveTo(F.X(x), F.Y(sineY(x, A, lam))); }
    g.stroke(); g.lineWidth = 1;
    g.fillStyle = C.green; g.beginPath(); g.arc(F.X(0), F.Y(0), 12, 0, 7); g.fill();
    // 진폭과 파장 표시
    const xc = lam / 4;
    g.strokeStyle = C.coral; g.setLineDash([4, 4]); g.beginPath(); g.moveTo(F.X(xc), F.Y(0)); g.lineTo(F.X(xc), F.Y(A)); g.stroke(); g.setLineDash([]);
    label(g, `A = ${A.toFixed(2)}`, F.X(xc) + 8, F.Y(A / 2), C.coral, 14);
    if (xc + lam <= 2.05) { const yb = F.Y(A) - 18; g.strokeStyle = C.cyan; g.lineWidth = 2; g.beginPath(); g.moveTo(F.X(xc), yb); g.lineTo(F.X(xc + lam), yb); g.stroke(); g.lineWidth = 1; label(g, `λ = ${lam.toFixed(2)}`, F.X(xc + lam / 2), yb - 6, C.cyan, 14, 'center'); }
    const k = maxSlope(A, lam), deg = Math.atan(k) * 180 / Math.PI;
    if (p.val.tan) { g.strokeStyle = C.amber; g.lineWidth = 2; g.beginPath(); g.moveTo(F.X(-0.1), F.Y(-0.1 * k)); g.lineTo(F.X(0.25), F.Y(0.25 * k)); g.stroke(); g.lineWidth = 1; label(g, `기울기 ${k.toFixed(3)} → ${deg.toFixed(1)}도`, F.X(0.02), F.Y(0.25 * k) - 8, C.amber, 13); }
    const py = sineY(px, A, lam);
    g.fillStyle = C.amber; g.beginPath(); g.arc(F.X(px), F.Y(py), 8, 0, 7); g.fill();
    label(g, `x = ${px.toFixed(3)} → y = ${py.toFixed(4)}`, F.X(px) + 12, F.Y(py) + 24, C.white, 13);
    label(g, '주황 점을 끌어 보세요 · 왼쪽 끝이 머리', 12, 410, C.sub, 12);
    p.read.textContent = `y = ${A.toFixed(2)} × sin(2π × x ÷ ${lam.toFixed(2)})   x = 0.25 → ${sineY(0.25, A, lam).toFixed(4)},  x = 0.75 → ${sineY(0.75, A, lam).toFixed(4)}\n`
      + `가장 가파른 기울기 2πA ÷ λ = ${k.toFixed(3)}  →  ${deg.toFixed(1)}도`;
  });
}
