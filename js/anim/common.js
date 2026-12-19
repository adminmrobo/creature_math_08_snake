// 장 실험 공통: 위에서 본 작은 뱀(몸 길이 1) 시뮬레이션과 그리기
import { bodyShape, solveMotion, wrap } from '../snake-core.js';
import { C } from '../chapter.js';

// 화면 좌표 (px) ↔ 수학 좌표: 가운데 (cx, cy), 1 = S 픽셀
export function frame(cx, cy, S) { return { X: x => cx + x * S, Y: y => cy - y * S, ix: px => (px - cx) / S, iy: py => (cy - py) / S, S }; }

export class MiniSnake {
  constructor(o = {}) {
    this.p = { L: 1, segs: 32, amp: 0.8, waves: 1, freq: 1, ratio: 10, steer: 1.5, maxBend: 2, ...o };
    this.reset();
  }
  reset(x = 0, y = 0, psi = 0) { this.X = x; this.Y = y; this.psi = psi; this.t = 0; this.b = 0; this.vx = 0; this.vy = 0; this.trail = []; this.dist = 0; this.turned = 0; this.sh = null; this.s1 = null; this.w = null; this.target = null; this.stepOnce(0); }
  stepOnce(dt) {
    const p = this.p;
    if (dt > 0 && this.target && this.w) {
      const want = Math.atan2(this.target.y - this.w.y[0], this.target.x - this.w.x[0]);
      const move = Math.hypot(this.vx, this.vy) > 1e-4 ? Math.atan2(this.vy, this.vx) : this.psi;
      this.err = wrap(want - move);
      const goal = Math.max(-p.maxBend, Math.min(p.maxBend, -p.steer * this.err));
      this.b += (goal - this.b) * Math.min(1, dt * 2.5);
    }
    this.sh = bodyShape(this.t, p, this.b, this.sh);
    if (dt > 0) {
      this.s1 = bodyShape(this.t + dt, p, this.b, this.s1);
      const [Vx, Vy, W] = solveMotion(this.sh, this.s1, dt, p.ratio);
      const c = Math.cos(this.psi), s = Math.sin(this.psi);
      this.vx = c * Vx - s * Vy; this.vy = s * Vx + c * Vy;
      this.X += this.vx * dt; this.Y += this.vy * dt; this.psi += W * dt; this.t += dt; this.turned += W * dt;
      this.dist += Math.hypot(this.vx, this.vy) * dt;
      this.sh = bodyShape(this.t, p, this.b, this.sh);
    }
    const N = this.sh.x.length, c = Math.cos(this.psi), s = Math.sin(this.psi);
    const w = this.w || (this.w = { x: new Float64Array(N), y: new Float64Array(N), th: new Float64Array(N) });
    for (let i = 0; i < N; i++) { w.x[i] = this.X + c * this.sh.x[i] - s * this.sh.y[i]; w.y[i] = this.Y + s * this.sh.x[i] + c * this.sh.y[i]; w.th[i] = this.sh.th[i] + this.psi; }
    if (dt > 0) { const L = this.trail[this.trail.length - 1]; if (!L || Math.hypot(L[0] - w.x[0], L[1] - w.y[0]) > 0.02) { this.trail.push([w.x[0], w.y[0]]); if (this.trail.length > 600) this.trail.shift(); } }
  }
  step(dt, sub = 2) { for (let k = 0; k < sub; k++) this.stepOnce(dt / sub); }
  get speed() { return Math.hypot(this.vx, this.vy); }
}

// 굵은 몸 그리기: 굽은 방향으로 색칠(분홍/파랑), 머리에 눈
export function drawSnake(g, F, sn, { width = 10, phase = true } = {}) {
  const w = sn.w, N = w.x.length, p = sn.p;
  g.lineCap = 'round';
  for (let i = N - 1; i > 0; i--) {
    const s = (i + 0.5) / N, bend = Math.sin(2 * Math.PI * (p.waves * s - p.freq * sn.t));
    const col = !phase ? C.green : bend > 0 ? `rgb(${125 + 130 * bend | 0},${224 - 120 * bend | 0},${168 - 10 * bend | 0})` : `rgb(${125 + 2 * bend | 0},${224 + 30 * bend | 0},${168 - 87 * bend | 0})`;
    g.strokeStyle = col; g.lineWidth = width * (s > 0.6 ? Math.max(0.25, 1 - (s - 0.6) / 0.4 * 0.75) : 1);
    g.beginPath(); g.moveTo(F.X(w.x[i]), F.Y(w.y[i])); g.lineTo(F.X(w.x[i - 1]), F.Y(w.y[i - 1])); g.stroke();
  }
  const hx = F.X(w.x[0]), hy = F.Y(w.y[0]), th = w.th[0];
  g.fillStyle = C.green; g.beginPath(); g.arc(hx, hy, width * 0.75, 0, 7); g.fill();
  g.fillStyle = '#10202c';
  for (const sd of [-1, 1]) { g.beginPath(); g.arc(hx + Math.cos(th) * width * 0.25 - Math.sin(th) * sd * width * 0.35, hy - Math.sin(th) * width * 0.25 - Math.cos(th) * sd * width * 0.35, 2, 0, 7); g.fill(); }
  g.lineWidth = 1;
}
export function drawTrail(g, F, tr, col = 'rgba(123,224,168,.5)') {
  g.strokeStyle = col; g.beginPath(); tr.forEach((q, i) => i ? g.lineTo(F.X(q[0]), F.Y(q[1])) : g.moveTo(F.X(q[0]), F.Y(q[1]))); g.stroke();
}
export function grid(g, F, w, h, step = 0.5) {
  g.strokeStyle = C.grid;
  const x0 = Math.floor(F.ix(0) / step) * step, y0 = Math.floor(F.iy(h) / step) * step;
  for (let x = x0; x <= F.ix(w); x += step) { g.beginPath(); g.moveTo(F.X(x), 0); g.lineTo(F.X(x), h); g.stroke(); }
  for (let y = y0; y <= F.iy(0); y += step) { g.beginPath(); g.moveTo(0, F.Y(y)); g.lineTo(w, F.Y(y)); g.stroke(); }
}
