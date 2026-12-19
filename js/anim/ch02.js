// 2장 실험: 진행파 — 마루가 꼬리 쪽으로 c = λ × f로 흘러감, 아래는 시간 띠
import { panel, loop, C, label } from '../chapter.js';
import { frame } from './common.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'f', label: '1초에 흔드는 횟수 f', min: 0, max: 2, step: 0.05, value: 0.8 },
    { key: 'lam', label: '파장 λ', min: 0.4, max: 2, step: 0.05, value: 1 },
  ], toggles: [{ key: 'rev', label: '방향 거꾸로 (+ f·t, AI가 자주 하는 실수)', value: false }] });
  const g = p.g, F = frame(80, 120, 720), A = 0.1;
  let ph = 0; const hist = [];
  p.st.onReset = () => { ph = 0; hist.length = 0; };
  loop(p, dt => { ph += p.val.f * dt * (p.val.rev ? -1 : 1); hist.push(ph); if (hist.length > 90) hist.shift(); }, () => {
    const { lam, f } = p.val, c = lam * f;
    const y = (x, phase) => A * Math.sin(2 * Math.PI * (x / lam - phase));
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 420);
    label(g, '머리', 30, 126, C.sub, 13); label(g, '꼬리', 808, 126, C.sub, 13);
    g.lineCap = 'round'; g.strokeStyle = C.green; g.lineWidth = 12; g.beginPath();
    for (let i = 0; i <= 200; i++) { const x = i / 200; i ? g.lineTo(F.X(x), F.Y(y(x, ph))) : g.moveTo(F.X(x), F.Y(y(x, ph))); }
    g.stroke(); g.lineWidth = 1;
    // 마루 자리 (0~1 안에 있는 것)
    for (let k = -3; k <= 6; k++) { const xc = (0.25 + k + ph) * lam; if (xc >= 0 && xc <= 1) { g.fillStyle = C.amber; g.beginPath(); g.arc(F.X(xc), F.Y(A), 8, 0, 7); g.fill(); } }
    // 시간 띠: 가로 = 몸의 자리, 세로 = 지난 3초 (아래가 지금)
    const top = 210, H = 170;
    for (let j = 0; j < hist.length; j++) for (let i = 0; i < 60; i++) {
      const x = (i + 0.5) / 60, v = y(x, hist[j]) / A;
      g.fillStyle = v > 0 ? `rgba(255,122,156,${0.15 + 0.6 * v})` : `rgba(127,211,255,${0.15 - 0.6 * v})`;
      g.fillRect(F.X(i / 60), top + H - (hist.length - j) * H / 90, 720 / 60 + 1, H / 90 + 1);
    }
    g.strokeStyle = 'rgba(255,255,255,.25)'; g.strokeRect(F.X(0), top, 720, H);
    label(g, '↑ 3초 전', 12, top + 12, C.sub, 12); label(g, '지금', 30, top + H, C.sub, 12);
    label(g, '분홍 줄무늬(마루)가 오른쪽으로 기울면 물결이 꼬리 쪽으로 가는 것', F.X(0), 404, C.text, 13);
    p.read.textContent = `물결 빠르기 c = λ × f = ${lam.toFixed(2)} × ${f.toFixed(2)} = ${c.toFixed(2)}  (1초에 몸 길이의 ${c.toFixed(2)}배)\n`
      + `주기 1 ÷ f = ${f > 0 ? (1 / f).toFixed(2) + '초' : '없음(멈춤)'} · 방향: ${p.val.rev ? '머리 쪽 (뱀이 뒤로 감!)' : '꼬리 쪽'}`;
  });
}
