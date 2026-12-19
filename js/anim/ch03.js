// 3장 실험: 각도를 더해 몸 만들기 — 몸 길이는 그대로, 곧은 거리만 줄어듦
import { panel, loop, C, label } from '../chapter.js';
import { frame } from './common.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'A', label: '최대 굽힘 A (라디안)', min: 0, max: 1.6, step: 0.01, value: 0.9 },
    { key: 'N', label: '마디 수', min: 4, max: 48, step: 1, value: 48, dp: 0 },
  ], toggles: [{ key: 'yform', label: 'y = A·sin으로 그리기 겹치기 (늘어나는 몸)', value: false }] });
  const g = p.g, F = frame(130, 200, 600);
  loop(p, () => {}, () => {
    const { A, N } = p.val, t = p.st.t * 0.6;
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 420);
    // 각도로 만든 몸
    let x = 0, y = 0; const pts = [[0, 0]];
    for (let i = 0; i < N; i++) { const s = (i + 0.5) / N, th = A * Math.sin(2 * Math.PI * (s - t)); x += Math.cos(th) / N; y += Math.sin(th) / N; pts.push([x, y]); }
    // y = (A/2π) sin 꼴 (가장 가파른 기울기가 A로 같음)
    let L2 = 0, q = null;
    if (p.val.yform) {
      g.strokeStyle = 'rgba(255,255,255,.55)'; g.setLineDash([6, 5]); g.lineWidth = 3; g.beginPath();
      for (let i = 0; i <= 200; i++) { const xx = i / 200, yy = A / (2 * Math.PI) * Math.sin(2 * Math.PI * (xx - t)); if (q) L2 += Math.hypot(xx - q[0], yy - q[1]); q = [xx, yy]; i ? g.lineTo(F.X(xx), F.Y(yy)) : g.moveTo(F.X(xx), F.Y(yy)); }
      g.stroke(); g.setLineDash([]); g.lineWidth = 1;
    }
    g.lineCap = 'round'; g.strokeStyle = C.green; g.lineWidth = 10; g.beginPath(); pts.forEach(([a, b], i) => i ? g.lineTo(F.X(a), F.Y(b)) : g.moveTo(F.X(a), F.Y(b))); g.stroke(); g.lineWidth = 1;
    if (N <= 16) for (const [a, b] of pts) { g.fillStyle = C.amber; g.beginPath(); g.arc(F.X(a), F.Y(b), 5, 0, 7); g.fill(); }
    g.fillStyle = C.green; g.beginPath(); g.arc(F.X(0), F.Y(0), 11, 0, 7); g.fill();
    // 곧은 거리
    const [ex, ey] = pts[pts.length - 1], straight = Math.hypot(ex, ey);
    g.strokeStyle = C.coral; g.setLineDash([5, 4]); g.beginPath(); g.moveTo(F.X(0), F.Y(0) + 150); g.lineTo(F.X(ex), F.Y(0) + 150); g.stroke(); g.setLineDash([]);
    label(g, `머리~꼬리 곧은 거리 ${straight.toFixed(3)}`, F.X(0), F.Y(0) + 172, C.coral, 14);
    g.strokeStyle = C.cyan; g.beginPath(); g.moveTo(F.X(0), F.Y(0) + 110); g.lineTo(F.X(1), F.Y(0) + 110); g.stroke();
    label(g, '몸 길이 1 (마디 길이의 합)', F.X(0), F.Y(0) + 132, C.cyan, 14);
    p.read.textContent = `각도로 만든 몸: 몸 길이 1.000 · 곧은 거리 ${straight.toFixed(3)} · 마디 ${N}개, 마디마다 ${(1 / N).toFixed(3)}\n`
      + (p.val.yform ? `y = A·sin으로 그린 몸: 길이 ${L2.toFixed(3)} (A를 키우면 늘어남!)` : `최대 굽힘 ${A.toFixed(2)}라디안 ≈ ${(A * 180 / Math.PI).toFixed(0)}도`);
  });
}
