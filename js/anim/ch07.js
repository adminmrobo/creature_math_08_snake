// 7장 실험: 곡률로 방향 틀기 — b = k × 방향 차이, 반지름 = 1 ÷ b
import { panel, loop, C, label } from '../chapter.js';
import { frame, MiniSnake, drawSnake, drawTrail, grid } from './common.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'k', label: '먹이 쪽으로 트는 정도 k', min: 0, max: 4, step: 0.05, value: 1.5 },
    { key: 'max', label: '곡률 한도', min: 0, max: 4, step: 0.05, value: 2 },
  ], toggles: [{ key: 'circle', label: '지금 곡률의 원 보기', value: true }] });
  const g = p.g, F = frame(440, 200, 88), sn = new MiniSnake({ freq: 1, ratio: 12 });
  let food, eaten;
  const reset = () => { sn.reset(-2.5, -0.8, 0); food = { x: 2.6, y: 1.4 }; eaten = 0; sn.target = food; };
  reset(); p.st.onReset = reset;
  p.cv.style.touchAction = 'none';
  p.cv.addEventListener('pointerdown', e => { const r = p.cv.getBoundingClientRect(); food.x = F.ix((e.clientX - r.left) * 880 / r.width); food.y = F.iy((e.clientY - r.top) * 420 / r.height); });
  loop(p, dt => {
    sn.p.steer = p.val.k; sn.p.maxBend = p.val.max; sn.target = food; sn.step(dt);
    if (Math.hypot(sn.w.x[0] - food.x, sn.w.y[0] - food.y) < 0.25) { eaten++; const s = Math.sin(eaten * 12.9898) * 43758.5, u = s - Math.floor(s); food.x = -4 + 8 * u; food.y = -1.8 + 3.6 * ((u * 7) % 1); }
    if (Math.abs(sn.X) > 4.6 || Math.abs(sn.Y) > 2.1) sn.target = { x: 0, y: 0 };
  }, () => {
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 420); grid(g, F, 880, 420, 0.5);
    drawTrail(g, F, sn.trail);
    const hx = sn.w.x[0], hy = sn.w.y[0], b = sn.b;
    if (p.val.circle && Math.abs(b) > 0.05) {                   // 몸 가운데에서 곡률 원 (반지름 = 1 ÷ |b|, 몸 길이 1 기준)
      const R = 1 / Math.abs(b), mv = Math.atan2(sn.vy, sn.vx), side = b < 0 ? 1 : -1;
      const cx = sn.X + Math.cos(mv + side * Math.PI / 2) * R, cy = sn.Y + Math.sin(mv + side * Math.PI / 2) * R;
      g.strokeStyle = 'rgba(255,255,255,.35)'; g.setLineDash([5, 5]); g.beginPath(); g.arc(F.X(cx), F.Y(cy), R * F.S, 0, 7); g.stroke(); g.setLineDash([]);
    }
    g.fillStyle = C.coral; g.beginPath(); g.arc(F.X(food.x), F.Y(food.y), 9, 0, 7); g.fill();
    drawSnake(g, F, sn, { width: 13 });
    const mv = Math.atan2(sn.vy, sn.vx);
    g.lineWidth = 2.5; g.strokeStyle = C.green; g.beginPath(); g.moveTo(F.X(hx), F.Y(hy)); g.lineTo(F.X(hx + Math.cos(mv) * 0.9), F.Y(hy + Math.sin(mv) * 0.9)); g.stroke();
    const fa = Math.atan2(food.y - hy, food.x - hx);
    g.strokeStyle = C.amber; g.beginPath(); g.moveTo(F.X(hx), F.Y(hy)); g.lineTo(F.X(hx + Math.cos(fa) * 0.9), F.Y(hy + Math.sin(fa) * 0.9)); g.stroke(); g.lineWidth = 1;
    label(g, '캔버스를 누르면 먹이가 그 자리로 옮겨집니다', 12, 410, C.text, 12);
    const err = (sn.err || 0) * 180 / Math.PI;
    p.read.textContent = `방향 차이 ${Math.abs(err).toFixed(0)}도 → 곡률 b = ${Math.abs(b).toFixed(2)} (한도 ${p.val.max.toFixed(2)}) → 반지름 ${Math.abs(b) > 0.01 ? (1 / Math.abs(b)).toFixed(2) : '∞(곧게)'}\n`
      + `먹은 먹이 ${eaten}개 · 지금까지 ${(Math.abs(sn.turned) * 180 / Math.PI).toFixed(0)}도 돎`;
  });
}
