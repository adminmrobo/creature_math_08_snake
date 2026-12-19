// 5장 실험: 마찰 비대칭 — 옆 ÷ 앞 = r. r = 1이면 제자리
import { panel, loop, C, label } from '../chapter.js';
import { efficiency45 } from '../snake-core.js';
import { frame, MiniSnake, drawSnake, drawTrail, grid } from './common.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'r', label: '마찰 비 r = 옆 ÷ 앞', min: 1, max: 40, step: 0.5, value: 8, dp: 1 },
    { key: 'A', label: '최대 굽힘 A', min: 0, max: 1.4, step: 0.02, value: 0.8 },
  ], toggles: [{ key: 'arrows', label: '마디마다 마찰 화살표 보기', value: true }] });
  const g = p.g, sn = new MiniSnake({ freq: 0.8 });
  let cam = 0; const hist = [];
  p.st.onReset = () => { sn.reset(); cam = 0; hist.length = 0; };
  loop(p, dt => { sn.p.ratio = p.val.r; sn.p.amp = p.val.A; sn.step(dt); hist.push(sn.speed); if (hist.length > 60) hist.shift(); }, () => {
    cam += (sn.X - cam) * 0.08;
    const F = frame(300 - cam * 200, 220, 200);
    g.fillStyle = C.bg; g.fillRect(0, 0, 560, 420); g.save(); g.beginPath(); g.rect(0, 0, 560, 420); g.clip();
    grid(g, F, 560, 420, 0.25); drawTrail(g, F, sn.trail);
    drawSnake(g, F, sn, { width: 14 });
    if (p.val.arrows) {
      const w = sn.w, N = w.x.length;
      for (let i = 2; i < N; i += 4) {
        const tx = Math.cos(w.th[i]), ty = Math.sin(w.th[i]), nx = -ty, ny = tx;
        const side = 22 * Math.min(1, p.val.r / 10), fwd = 14 / Math.max(1, p.val.r / 3);
        const x0 = F.X(w.x[i]), y0 = F.Y(w.y[i]), bend = Math.sin(2 * Math.PI * ((i + 0.5) / N - sn.p.freq * sn.t)) >= 0 ? 1 : -1;
        g.strokeStyle = C.coral; g.lineWidth = 2; g.beginPath(); g.moveTo(x0, y0); g.lineTo(x0 + nx * side * bend, y0 - ny * side * bend); g.stroke();
        g.strokeStyle = C.cyan; g.beginPath(); g.moveTo(x0, y0); g.lineTo(x0 + tx * fwd, y0 - ty * fwd); g.stroke(); g.lineWidth = 1;
      }
    }
    g.restore();
    // 오른쪽: 45도 몸의 앞으로 가는 비율 (r − 1) ÷ (r + 1)
    const gx = 590, gy = 40, gw = 270, gh = 300;
    g.fillStyle = '#0e2536'; g.fillRect(560, 0, 320, 420);
    g.strokeStyle = 'rgba(255,255,255,.3)'; g.strokeRect(gx, gy, gw, gh);
    g.strokeStyle = C.amber; g.lineWidth = 2; g.beginPath();
    for (let i = 0; i <= 100; i++) { const r = 1 + 39 * i / 100, x = gx + gw * i / 100, y = gy + gh * (1 - efficiency45(r)); i ? g.lineTo(x, y) : g.moveTo(x, y); }
    g.stroke(); g.lineWidth = 1;
    const cx = gx + gw * (p.val.r - 1) / 39, cy = gy + gh * (1 - efficiency45(p.val.r));
    g.fillStyle = C.coral; g.beginPath(); g.arc(cx, cy, 6, 0, 7); g.fill();
    label(g, '(r − 1) ÷ (r + 1)  (45도로 놓인 몸)', gx, gy - 12, C.text, 12);
    label(g, 'r = 1', gx, gy + gh + 18, C.sub, 12); label(g, 'r = 40', gx + gw - 36, gy + gh + 18, C.sub, 12);
    const v = hist.reduce((a, b) => a + b, 0) / Math.max(1, hist.length);
    label(g, '분홍 = 옆 마찰, 파랑 = 앞 마찰', 12, 410, C.text, 12);
    p.read.textContent = `r = ${p.val.r.toFixed(1)} → 45도 몸의 앞으로 가는 비율 ${efficiency45(p.val.r).toFixed(3)}\n`
      + `엔진으로 잰 지금 빠르기 ${v.toFixed(3)} (1초에 몸 길이 배) · 지금까지 ${sn.dist.toFixed(2)} 이동`;
  });
}
