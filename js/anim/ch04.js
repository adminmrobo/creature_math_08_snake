// 4장 실험: 곡선의 길이 — 조각마다 √(Δx² + Δy²)
import { panel, loop, C, label } from '../chapter.js';
import { sineY, curveLength } from '../snake-core.js';
import { frame } from './common.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'n', label: '조각 수 n', min: 2, max: 64, step: 1, value: 4, dp: 0 },
    { key: 'A', label: '진폭 A (파장 1)', min: 0.02, max: 0.4, step: 0.01, value: 0.1 },
  ], toggles: [{ key: 'tri', label: '조각 하나를 직각삼각형으로 보기', value: true }] });
  const g = p.g, F = frame(70, 170, 740);
  loop(p, () => {}, () => {
    const { n, A } = p.val;
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 420);
    g.strokeStyle = 'rgba(123,224,168,.35)'; g.lineWidth = 12; g.lineCap = 'round'; g.beginPath();
    for (let i = 0; i <= 300; i++) { const x = i / 300; i ? g.lineTo(F.X(x), F.Y(sineY(x, A))) : g.moveTo(F.X(x), F.Y(sineY(x, A))); }
    g.stroke(); g.lineWidth = 1;
    let L = 0; g.strokeStyle = C.coral; g.lineWidth = 2.5; g.beginPath();
    for (let k = 0; k <= n; k++) { const x = k / n, y = sineY(x, A); if (k) L += Math.hypot(1 / n, y - sineY((k - 1) / n, A)); k ? g.lineTo(F.X(x), F.Y(y)) : g.moveTo(F.X(x), F.Y(y)); }
    g.stroke(); g.lineWidth = 1;
    if (n <= 32) for (let k = 0; k <= n; k++) { g.fillStyle = C.coral; g.beginPath(); g.arc(F.X(k / n), F.Y(sineY(k / n, A)), 4, 0, 7); g.fill(); }
    if (p.val.tri) {
      const k = 0, x0 = F.X(k / n), y0 = F.Y(sineY(0, A)), x1 = F.X(1 / n), y1 = F.Y(sineY(1 / n, A));
      g.strokeStyle = C.cyan; g.beginPath(); g.moveTo(x0, y0); g.lineTo(x1, y0); g.stroke(); g.strokeStyle = C.amber; g.beginPath(); g.moveTo(x1, y0); g.lineTo(x1, y1); g.stroke();
      label(g, 'Δx', (x0 + x1) / 2 - 8, y0 + 18, C.cyan, 13); label(g, 'Δy', x1 + 6, (y0 + y1) / 2, C.amber, 13);
    }
    const Ltrue = curveLength(A);
    // 아래 막대: 몸 길이 1인 뱀이면 S자 한 번은 1 ÷ 곡선 길이
    const by = 340; g.fillStyle = 'rgba(255,255,255,.12)'; g.fillRect(F.X(0), by, 740, 18);
    g.fillStyle = C.green; g.fillRect(F.X(0), by, 740 / Ltrue, 18);
    label(g, `몸 길이 1인 뱀이 이 진폭으로 흔들면 S자 한 번 = 1 ÷ ${Ltrue.toFixed(4)} = ${(1 / Ltrue).toFixed(3)}`, F.X(0), by - 8, C.text, 13);
    label(g, '흐린 초록 = 진짜 곡선, 분홍 = 조각 길이의 합', 12, 410, C.sub, 12);
    p.read.textContent = `${n}조각 길이 합 = ${L.toFixed(4)}   진짜 곡선 길이(1000조각) = ${Ltrue.toFixed(4)}   차이 ${(Ltrue - L).toFixed(4)}\n`
      + `조각 하나: Δx = ${(1 / n).toFixed(4)}, 빗변 = √(Δx² + Δy²)`;
  });
}
