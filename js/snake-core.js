// snake-core.js — 뱀 엔진 (계산만 하고 그리지는 않는다)
// creature_math_08_snake · 글 안상선 ((주)M-Robo)
//
// 이 파일 하나에 뱀을 움직이는 수학이 모두 들어 있다.
//   1장 사인파        : sineY()        — S자 몸 y = A·sin(2πx ÷ λ)
//   2장 진행파        : phaseAt()      — 시간이 흐르면 S자가 꼬리 쪽으로: 빠르기 c = λ × f
//   3장 각도 더하기   : bodyShape()    — 마디마다 각도 θ를 정하고 (cos θ, sin θ)를 이어 붙여 몸을 만듦
//   4장 곡선의 길이   : curveLength()  — 조각마다 피타고라스 √(Δx² + Δy²)를 더함
//   5장 마찰 비대칭   : solveMotion()  — 앞 마찰 μt, 옆 마찰 μn = r·μt. 힘과 돌림힘의 합이 0이 되는 속도를 품
//   6장 가장 빠른 굽힘 : speedRatio()   — cos θ·(r − 1)·sin²θ ÷ (cos²θ + r·sin²θ)의 최댓값
//   7장 방향 틀기     : Snake.step()   — 각도에 b·s를 더하면 몸이 원호로: 곡률 b = 1 ÷ 반지름

export const DEFAULTS = {
  L: 4.0,            // 몸 길이 (화면 단위)
  segs: 48,          // 마디 수
  amp: 0.9,          // 3장 최대 굽힘 A (라디안, 0.9 ≈ 52도)
  waves: 1.2,        // 2장 몸 위에 있는 물결 수 K (파장 = 몸 길이 ÷ K)
  freq: 0.8,         // 2장 1초에 흔드는 횟수 f
  ratio: 8,          // 5장 마찰 비 r = 옆 마찰 ÷ 앞 마찰
  steer: 1.5,        // 7장 먹이 쪽으로 트는 정도 k (b = k × 방향 차이)
  maxBend: 2.0,      // 7장 곡률 b 한도 (1 ÷ 몸 길이 단위)
  width: 0.17,       // 몸 반지름
  detail: 1.0,       // 표면 글자 밀도
  phaseColor: 1,     // 1이면 몸 색을 굽은 방향으로 칠함(물결이 보이게)
  fresnel: 2.0, film: 0.5, glow: 0.55,
};

// 글자 모양 번호 (그리기 쪽 글자판과 같은 순서)
// 0~9: 숫자(비늘), 10~23: 자음 ㄱ~ㅎ(등 무늬), 24~31: 모음 ㅏ~ㅠ(눈)
export const GLYPHS = '0123456789ㄱㄴㄷㄹㅁㅂㅅㅇㅈㅊㅋㅌㅍㅎㅏㅑㅓㅕㅗㅛㅜㅠ';
export const KIND = { SCALE: 0, PATTERN: 1, EYE: 2, FOOD: 3, GROUND: 4, TRAIL: 5 };

export function rng(seed) {                        // 같은 씨앗이면 늘 같은 난수 (영상 재현용)
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6D2B79F5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
function hash(a, b = 0) {
  let h = Math.imul(a ^ 0x9e3779b9, 0x85ebca6b) ^ Math.imul(b + 0x632be5ab, 0xc2b2ae35);
  h ^= h >>> 15; h = Math.imul(h, 0x2c1b3c6d); h ^= h >>> 12; h = Math.imul(h, 0x297a2d39); h ^= h >>> 15;
  return (h >>> 0) / 4294967296;
}
const TAU = Math.PI * 2;

// ── 1장. 사인파: 옆으로 흔드는 크기 A, S자 한 번의 길이 λ ────────────────
export const sineY = (x, A = 0.1, lam = 1) => A * Math.sin(TAU * x / lam);
export const maxSlope = (A, lam) => TAU * A / lam;                  // x = 0에서 가장 가파름

// ── 2장. 진행파: x ÷ λ − f·t 를 사인에 넣으면 마루가 꼬리 쪽으로 c = λ·f 만큼 간다 ──
export const phaseAt = (s, t, K, f) => TAU * (K * s - f * t);       // s: 머리 0 ~ 꼬리 1
export const waveSpeed = (lam, f) => lam * f;

// ── 3장. 각도를 더해 몸 만들기 ─────────────────────────────────────────
// 마디 i의 방향 θᵢ = A·sin(2π(K·sᵢ − f·t)) + b·(sᵢ − ½). 머리에서 꼬리로 (cos θ, sin θ)를 이어 붙인다.
// y = A·sin(…) 꼴과 달리, A를 바꿔도 몸 길이가 늘 L로 그대로다.
export function bodyShape(t, p, b = 0, out) {
  const N = p.segs, ds = p.L / N;
  const o = out || { x: new Float64Array(N), y: new Float64Array(N), th: new Float64Array(N), ds };
  let x = 0, y = 0, mx = 0, my = 0;
  for (let i = 0; i < N; i++) {
    const s = (i + 0.5) / N;
    const th = p.amp * Math.sin(phaseAt(s, t, p.waves, p.freq)) + b * (s - 0.5);   // b: 곡률 (몸 길이 1 기준)
    o.th[i] = th;
    x -= Math.cos(th) * ds * 0.5; y -= Math.sin(th) * ds * 0.5;                              // 마디 가운데
    o.x[i] = x; o.y[i] = y; mx += x; my += y;
    x -= Math.cos(th) * ds * 0.5; y -= Math.sin(th) * ds * 0.5;
  }
  mx /= N; my /= N;
  for (let i = 0; i < N; i++) { o.x[i] -= mx; o.y[i] -= my; }                                // 무게중심을 원점으로
  return o;
}

// ── 4장. 곡선의 길이: 조각마다 √(Δx² + Δy²) ───────────────────────────
export function curveLength(A, lam = 1, n = 1000) {
  let L = 0, px = 0, py = 0;
  for (let k = 1; k <= n; k++) { const x = lam * k / n, y = sineY(x, A, lam); L += Math.hypot(x - px, y - py); px = x; py = y; }
  return L;
}

// ── 5장. 마찰 비대칭으로 움직임 풀기 ────────────────────────────────────
// 몸 마디가 땅에 대해 속도 v로 미끄러지면 마찰 f = −(μt·(v·t)t + μn·(v·n)n)·ds  (t: 몸 방향, n: 옆 방향)
// 몸 전체의 속도 (Vx, Vy)와 도는 빠르기 Ω를 몰라서, 힘의 합 = 0, 돌림힘의 합 = 0 이라는 식 3개로 푼다.
// r = 1(앞뒤옆 마찰이 같음)이면 아무리 흔들어도 제자리 — 옆이 더 미끄러지지 않아야 앞으로 간다.
export function solveMotion(A0, A1, dt, ratio) {
  const N = A0.x.length, M = [0, 0, 0, 0, 0, 0, 0, 0, 0], B = [0, 0, 0];
  for (let i = 0; i < N; i++) {
    const px = A0.x[i], py = A0.y[i], ux = (A1.x[i] - px) / dt, uy = (A1.y[i] - py) / dt;
    const tx = Math.cos(A0.th[i]), ty = Math.sin(A0.th[i]), nx = -ty, ny = tx, w = A0.ds;
    const m00 = (tx * tx + ratio * nx * nx) * w, m01 = (tx * ty + ratio * nx * ny) * w, m11 = (ty * ty + ratio * ny * ny) * w;
    // 속도 = (Vx − Ω·py, Vy + Ω·px) + (ux, uy)  →  열 벡터 (1,0), (0,1), (−py, px)
    const c = [[1, 0], [0, 1], [-py, px]];
    const Mc = c.map(([a, b]) => [m00 * a + m01 * b, m01 * a + m11 * b]);
    for (let r = 0; r < 3; r++) {
      for (let k = 0; k < 3; k++) M[r * 3 + k] += c[r][0] * Mc[k][0] + c[r][1] * Mc[k][1];
      B[r] -= Mc[r][0] * ux + Mc[r][1] * uy;
    }
  }
  return solve3(M, B);
}
function solve3(m, b) {
  const det = m[0] * (m[4] * m[8] - m[5] * m[7]) - m[1] * (m[3] * m[8] - m[5] * m[6]) + m[2] * (m[3] * m[7] - m[4] * m[6]);
  if (Math.abs(det) < 1e-12) return [0, 0, 0];
  const inv = [
    m[4] * m[8] - m[5] * m[7], m[2] * m[7] - m[1] * m[8], m[1] * m[5] - m[2] * m[4],
    m[5] * m[6] - m[3] * m[8], m[0] * m[8] - m[2] * m[6], m[2] * m[3] - m[0] * m[5],
    m[3] * m[7] - m[4] * m[6], m[1] * m[6] - m[0] * m[7], m[0] * m[4] - m[1] * m[3]];
  return [0, 1, 2].map(r => (inv[r * 3] * b[0] + inv[r * 3 + 1] * b[1] + inv[r * 3 + 2] * b[2]) / det);
}
export const efficiency45 = r => (r - 1) / (r + 1);                    // 45도로 놓인 몸

// ── 6장. 가장 빠른 굽힘: 굽힘 각도 θ에서의 속도 비율 ───────────────────
export function speedRatio(th, r) {
  const c = Math.cos(th), s = Math.sin(th);
  return c * (r - 1) * s * s / (c * c + r * s * s);
}
export function bestAngle(r) {                                          // 0.1도 간격으로 훑어 최댓값 찾기
  let best = 0, bv = -1;
  for (let d = 0; d <= 900; d++) { const v = speedRatio(d / 10 * Math.PI / 180, r); if (v > bv) { bv = v; best = d / 10; } }
  return { deg: best, v: bv };
}

// ── 7장. 방향 틀기: 곡률 b = 1 ÷ 반지름 ────────────────────────────────
export const turnRadius = b => 1 / b;
export const wrap = a => Math.atan2(Math.sin(a), Math.cos(a));

// ── 뱀 한 마리 ─────────────────────────────────────────────────────────
export class Snake {
  constructor(pit, x, z, heading, seed) {
    this.pit = pit; this.X = x; this.Z = z; this.psi = heading; this.t = seed * 0.37; this.b = 0;
    this.vx = 0; this.vz = 0; this.speed = 0; this.travelled = 0; this.seed = seed;
    this.s0 = null; this.s1 = null; this.world = null; this.target = null; this.tongue = 0;
  }
  // 몸 좌표(무게중심 원점) → 땅 좌표
  toWorld(sh) {
    const N = sh.x.length, c = Math.cos(this.psi), s = Math.sin(this.psi);
    const w = this.world || (this.world = { x: new Float64Array(N), z: new Float64Array(N), th: new Float64Array(N) });
    for (let i = 0; i < N; i++) { w.x[i] = this.X + c * sh.x[i] - s * sh.y[i]; w.z[i] = this.Z + s * sh.x[i] + c * sh.y[i]; w.th[i] = sh.th[i] + this.psi; }
    return w;
  }
  step(dt) {
    const p = this.pit.p;
    // 7장: 먹이 쪽으로 틀기 — 머리 방향과 먹이 방향의 차이 × k = 곡률 b (한도 ±maxBend)
    if (this.world && this.target) {
      const hx = this.world.x[0], hz = this.world.z[0];
      const want = Math.atan2(this.target.z - hz, this.target.x - hx);
      const move = Math.hypot(this.vx, this.vz) > 1e-4 ? Math.atan2(this.vz, this.vx) : this.psi;
      const err = wrap(want - move);
      const goal = Math.max(-p.maxBend, Math.min(p.maxBend, -p.steer * err));
      this.b += (goal - this.b) * Math.min(1, dt * 2.5);
    } else this.b += (0 - this.b) * Math.min(1, dt * 2.5);
    const s0 = this.s0 = bodyShape(this.t, p, this.b, this.s0);
    this.s1 = bodyShape(this.t + dt, p, this.b, this.s1);
    const [Vx, Vy, W] = solveMotion(s0, this.s1, dt, p.ratio);
    const c = Math.cos(this.psi), s = Math.sin(this.psi);
    this.vx = c * Vx - s * Vy; this.vz = s * Vx + c * Vy;
    this.X += this.vx * dt; this.Z += this.vz * dt; this.psi += W * dt; this.t += dt;
    this.speed = Math.hypot(this.vx, this.vz); this.travelled += this.speed * dt;
    this.toWorld(bodyShape(this.t, p, this.b, this.s0));
    this.tongue = Math.max(0, Math.sin(this.t * 2.3 + this.seed) - 0.6) * 2.5;      // 혀를 가끔 날름
  }
}

// ── 뱀 마당: 뱀 여럿 + 먹이 + 땅 + 지나간 자국 ─────────────────────────
export class Pit {
  constructor(params = {}, opt = {}) {
    this.p = { ...DEFAULTS, ...params };
    this.seed = opt.seed ?? 3; this.rand = rng(this.seed);
    this.count = opt.count ?? 1; this.foodCount = opt.food ?? 2; this.arena = opt.arena ?? 16;
    this.show = { ground: 1, trail: 1, food: 1 };
    this.time = 0; this.eaten = 0;
    const MAX = 60000;
    this.position = new Float32Array(MAX * 3); this.normal = new Float32Array(MAX * 3); this.color = new Float32Array(MAX * 3);
    this.size = new Float32Array(MAX); this.glyph = new Float32Array(MAX); this.kind = new Float32Array(MAX);
    this.max = MAX; this.n = 0;
    this.rebuild();
  }
  rebuild() {
    this.rand = rng(this.seed); this.snakes = []; this.foods = []; this.trails = []; this.time = 0; this.eaten = 0;
    for (let k = 0; k < this.count; k++) {
      const a = k === 0 ? 0 : this.rand() * TAU, r = k === 0 ? 0 : 3 + this.rand() * (this.arena * 0.55);
      const sn = new Snake(this, Math.cos(a) * r, Math.sin(a) * r, this.rand() * TAU * (k > 0) , k + 1);
      sn.step(1 / 30); this.snakes.push(sn); this.trails.push([]);
    }
    for (let i = 0; i < this.foodCount; i++) this.addFood();
    this.assign();
  }
  get main() { return this.snakes[0]; }
  addFood(x, z) {
    if (x === undefined) { const a = this.rand() * TAU, r = 4 + this.rand() * (this.arena * 0.6); x = Math.cos(a) * r; z = Math.sin(a) * r; }
    this.foods.push({ x, z, id: Math.floor(this.rand() * 1e9) });
  }
  assign() {
    for (const s of this.snakes) {
      let best = null, bd = 1e9;
      for (const f of this.foods) { const d = Math.hypot(f.x - s.X, f.z - s.Z); if (d < bd) { bd = d; best = f; } }
      s.target = best;
    }
  }
  step(dt) {
    this.time += dt;
    while (this.foods.length < this.foodCount) this.addFood();
    while (this.foods.length > this.foodCount) this.foods.pop();
    this.assign();
    this.snakes.forEach((s, k) => {
      s.step(dt);
      const tr = this.trails[k], hx = s.world.x[0], hz = s.world.z[0], last = tr[tr.length - 1];
      if (!last || Math.hypot(hx - last[0], hz - last[1]) > 0.08) { tr.push([hx, hz]); if (tr.length > 700) tr.shift(); }
      for (let i = this.foods.length - 1; i >= 0; i--) {
        const f = this.foods[i];
        if (Math.hypot(f.x - hx, f.z - hz) < 0.45) { this.foods.splice(i, 1); this.eaten++; }
      }
      const R = this.arena;                                     // 마당 밖으로 나가면 가운데로 돌려 보냄
      if (Math.hypot(s.X, s.Z) > R) s.target = { x: 0, z: 0 };
    });
    this.fill();
  }
  // 그리기용 점 채우기: 비늘(숫자) · 등 무늬(자음) · 눈(모음) · 먹이 · 땅 · 자국
  fill() {
    const p = this.p, P = this.position, Nn = this.normal, Cc = this.color, S = this.size, G = this.glyph, K = this.kind;
    let n = 0;
    const put = (x, y, z, nx, ny, nz, r, g, b, size, glyph, kind) => {
      if (n >= this.max) return;
      P[n * 3] = x; P[n * 3 + 1] = y; P[n * 3 + 2] = z; Nn[n * 3] = nx; Nn[n * 3 + 1] = ny; Nn[n * 3 + 2] = nz;
      Cc[n * 3] = r; Cc[n * 3 + 1] = g; Cc[n * 3 + 2] = b; S[n] = size; G[n] = glyph; K[n] = kind; n++;
    };
    const ring = Math.max(5, Math.round(6 + 10 * p.detail));
    this.snakes.forEach((sn, k) => {
      const w = sn.world, N = w.x.length;
      for (let i = 0; i < N; i++) {
        const s = (i + 0.5) / N;
        const taper = s < 0.06 ? 0.75 + 0.25 * Math.sin(s / 0.06 * Math.PI / 2) : s > 0.6 ? Math.max(0.12, 1 - (s - 0.6) / 0.4 * 0.88) : 1;
        const rad = p.width * taper * (i === 0 ? 1.15 : 1), tx = Math.cos(w.th[i]), tz = Math.sin(w.th[i]), nx = -tz, nz = tx;
        const bend = Math.sin(phaseAt(s, sn.t, p.waves, p.freq));             // 굽은 방향: +1 왼쪽, −1 오른쪽
        const hue = p.phaseColor ? bend : 0;
        const G0 = [0.45, 0.95, 0.55], PK = [1.0, 0.42, 0.62], BL = [0.38, 0.7, 1.0];     // 곧음 = 초록, 한쪽 = 분홍, 반대쪽 = 파랑
        const to = hue > 0 ? PK : BL, m = Math.min(1, Math.abs(hue) * 1.2);
        const base = G0.map((v, q) => v + (to[q] - v) * m);
        const stripe = ((i + k * 3) % 6) < 2;
        for (let j = 0; j < ring; j++) {
          const a = (j / ring) * Math.PI * 1.25 - Math.PI * 0.125;              // 등과 옆구리만 (배는 땅에 닿아 안 보임)
          const ox = Math.cos(a) * nx * rad, oz = Math.cos(a) * nz * rad, oy = Math.sin(a) * rad;
          const top = Math.sin(a) > 0.75;
          const pat = stripe && top;
          const h = hash(i * 31 + j, k * 7 + 1);
          put(w.x[i] + ox, p.width + oy, w.z[i] + oz, Math.cos(a) * nx, Math.sin(a), Math.cos(a) * nz,
            pat ? 0.98 : base[0], pat ? 0.72 : base[1], pat ? 0.32 : base[2], pat ? 1.25 : 1, pat ? 10 + Math.floor(h * 14) : Math.floor(h * 10), pat ? KIND.PATTERN : KIND.SCALE);
        }
        if (i === 0) {                                                          // 눈 두 개(모음)와 혀
          for (const side of [-1, 1]) put(w.x[0] + tx * rad * 0.2 + nx * rad * 0.75 * side, p.width + rad * 0.65, w.z[0] + tz * rad * 0.2 + nz * rad * 0.75 * side, 0, 1, 0, 1, 0.95, 0.6, 1.5, 24 + (k + (side > 0)) % 8, KIND.EYE);
          if (sn.tongue > 0) {
            const hx = tx, hz = tz;                                             // 머리 앞쪽 = 마디 방향(몸은 머리에서 뒤쪽으로 쌓임)
            for (let q = 1; q <= 4; q++) put(w.x[0] + hx * (rad + q * 0.07 * sn.tongue), p.width * 0.9, w.z[0] + hz * (rad + q * 0.07 * sn.tongue), 0, 1, 0, 1, 0.35, 0.5, 0.8, 13, KIND.FOOD);
          }
        }
      }
    });
    if (this.show.food) for (const f of this.foods) {
      for (let q = 0; q < 14; q++) { const a = q / 14 * TAU, rr = 0.16; put(f.x + Math.cos(a) * rr, 0.16 + 0.08 * Math.sin(this.time * 3 + q), f.z + Math.sin(a) * rr, Math.cos(a), 0, Math.sin(a), 1, 0.55, 0.62, 0.9, 24 + q % 8, KIND.FOOD); }
      put(f.x, 0.22, f.z, 0, 1, 0, 1, 0.8, 0.5, 1.4, 27, KIND.FOOD);
    }
    if (this.show.trail) this.trails.forEach(tr => { for (let i = 0; i < tr.length; i += 1) put(tr[i][0], 0.02, tr[i][1], 0, 1, 0, 0.55, 0.8, 0.7, 0.55, 10 + (i % 14), KIND.TRAIL); });
    if (this.show.ground) {
      const R = this.arena + 4, step = 1.0, cx = Math.round(this.main ? this.main.X : 0), cz = Math.round(this.main ? this.main.Z : 0);
      for (let gx = -R; gx <= R; gx += step) for (let gz = -R; gz <= R; gz += step) {
        const x = gx + cx * 0, z = gz + cz * 0;
        if (Math.hypot(x, z) > R) continue;
        put(x, 0, z, 0, 1, 0, 0.55, 0.7, 0.62, 0.6, Math.floor(hash(gx * 13 + 500, gz * 7 + 500) * 10), KIND.GROUND);
      }
    }
    this.n = n;
  }
}
