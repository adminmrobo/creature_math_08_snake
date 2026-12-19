# 7장 방향 틀기 — 각도에 b·s를 더하면 몸이 원호로 굽는다. 곡률 b = 1 ÷ 반지름 R.
# 실행: python ch07_turn.py  →  ch07_turn.png
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams["axes.unicode_minus"] = False

for b in (0.5, 1.0, 2.0):
    R = 1 / b
    print(f"곡률 b = {b}: 반지름 R = 1 ÷ {b} = {R:.2f}, 몸 길이 1이 감는 각도 = {np.degrees(b):.1f}도, 한 바퀴 둘레 2πR = {2*np.pi*R:.3f}")
# 먹이 쪽으로 틀기: b = k × (방향 차이), 한도 ±2
k = 1.5
for err in (10, 45, 120):
    b = np.clip(k * np.radians(err), -2, 2); print(f"먹이가 {err}도 옆: b = {k} × {np.radians(err):.3f} = {k*np.radians(err):.3f} → 한도 적용 {b:.3f}")

def shape(t, b, A=0.8, N=40):
    s = (np.arange(N) + 0.5) / N; th = A * np.sin(2 * np.pi * (s - t)) + b * (s - 0.5)
    p = -np.c_[np.cumsum(np.cos(th)), np.cumsum(np.sin(th))] / N
    return p - p.mean(0), np.c_[np.cos(th), np.sin(th)]
def path(b, r=10, T=6.0, dt=1 / 60):
    X = np.zeros(2); psi = 0.0; out = []
    for k in range(int(T / dt)):
        P, Tg = shape(k * dt, b); P2, _ = shape(k * dt + dt, b); U = (P2 - P) / dt
        M3 = np.zeros((3, 3)); bb = np.zeros(3)
        for p, tg, u in zip(P, Tg, U):
            nn = np.array([-tg[1], tg[0]]); M = (np.outer(tg, tg) + r * np.outer(nn, nn)) / 40
            B = np.array([[1, 0, -p[1]], [0, 1, p[0]]]); M3 += B.T @ M @ B; bb -= B.T @ M @ u
        q = np.linalg.solve(M3, bb); R = np.array([[np.cos(psi), -np.sin(psi)], [np.sin(psi), np.cos(psi)]])
        X = X + R @ q[:2] * dt; psi += q[2] * dt; out.append(X.copy())
    return np.array(out), psi
res = {}
for b in (0.0, 1.0, 2.0):
    p, psi = path(b); dist = np.sum(np.linalg.norm(np.diff(p, axis=0), axis=1)); res[b] = p
    print(f"엔진 b = {b}: 6초 동안 {abs(np.degrees(psi)):.0f}도 돌고 {dist:.2f} 이동 → 실제 길의 곡률 {abs(psi)/dist:.2f}")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3.8), dpi=110)
for b, col in ((0.5, "#7bd389"), (1.0, "#2f7fb8"), (2.0, "#e2577f")):
    s = np.linspace(0, 1, 100); a1.plot(np.sin(b * s) / b, (1 - np.cos(b * s)) / b, color=col, lw=3, label=f"b = {b}, R = {1/b:.1f}")
a1.set_aspect("equal"); a1.legend(fontsize=8); a1.set_title("Body of length 1 bent with curvature b")
for b, col in ((0.0, "#5b6878"), (1.0, "#2f7fb8"), (2.0, "#e2577f")):
    a2.plot(res[b][:, 0], res[b][:, 1], color=col, label=f"b = {b}")
a2.set_aspect("equal"); a2.legend(fontsize=8); a2.set_title("Engine paths in 6 s")
plt.tight_layout(); plt.savefig("ch07_turn.png")
