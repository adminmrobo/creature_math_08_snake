# 5장 마찰의 비대칭 — 옆 마찰(μn)이 앞 마찰(μt)보다 커야 앞으로 간다.
# 45도로 놓인 몸: 앞으로 가는 비율 η = (r − 1) ÷ (r + 1),  r = μn ÷ μt
# 실행: python ch05_friction.py  →  ch05_friction.png
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams["axes.unicode_minus"] = False

v = np.array([1.0, 0.0])                                   # 땅에 대해 미끄러지는 속도
t = np.array([np.cos(np.pi / 4), np.sin(np.pi / 4)])        # 몸 방향(45도)
n = np.array([-t[1], t[0]])                                # 몸에 수직인 방향
print(f"속도 (1, 0)을 몸 방향과 옆 방향으로 나누면: 앞 {v@t:.3f}, 옆 {v@n:.3f}")
for r in (1, 2, 3, 10):
    print(f"r = {r:>2}: 앞으로 가는 비율 η = ({r} − 1) ÷ ({r} + 1) = {(r-1)/(r+1):.3f}")

# 엔진과 같은 계산: 몸 길이 1, 마디 40개, 최대 굽힘 0.8, 몸 위 물결 1개, 1초에 1번
def shape(t, N=40, A=0.8):
    s = (np.arange(N) + 0.5) / N; th = A * np.sin(2 * np.pi * (s - t))
    p = -np.c_[np.cumsum(np.cos(th)), np.cumsum(np.sin(th))] / N
    return p - p.mean(0), np.c_[np.cos(th), np.sin(th)]
def travel(r, T=3.0, dt=1 / 120):
    X = np.zeros(2); psi = 0.0; xs = []
    for k in range(int(T / dt)):
        P, Tg = shape(k * dt); P2, _ = shape(k * dt + dt); U = (P2 - P) / dt
        M3 = np.zeros((3, 3)); b = np.zeros(3)
        for p, tg, u in zip(P, Tg, U):
            nn = np.array([-tg[1], tg[0]]); M = (np.outer(tg, tg) + r * np.outer(nn, nn)) / 40
            B = np.array([[1, 0, -p[1]], [0, 1, p[0]]]); M3 += B.T @ M @ B; b -= B.T @ M @ u
        q = np.linalg.solve(M3, b); R = np.array([[np.cos(psi), -np.sin(psi)], [np.sin(psi), np.cos(psi)]])
        X = X + R @ q[:2] * dt; psi += q[2] * dt; xs.append(X[0])
    return (xs[-1] - xs[len(xs) // 3]) / 2                 # 1초(물결 한 번)에 나아간 거리
res = {r: travel(r) for r in (1, 2, 5, 10, 50)}
for r, d in res.items(): print(f"엔진 계산 r = {r:>2}: 물결 한 번에 몸 길이의 {abs(d) if abs(d) < 5e-4 else d:.3f}배 전진")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3.8), dpi=110)
rs = np.linspace(1, 20, 200); a1.plot(rs, (rs - 1) / (rs + 1), color="#2f7fb8"); a1.axhline(1, color="#c9d3dd", ls="--")
a1.set_xlabel("friction ratio r = side / forward"); a1.set_ylabel("efficiency"); a1.set_title("45-degree body: (r - 1) / (r + 1)")
a2.plot(list(res), list(res.values()), "o-", color="#e2577f"); a2.set_xscale("log")
a2.set_xlabel("friction ratio r (log)"); a2.set_ylabel("advance per wave (body lengths)"); a2.set_title("Simulated snake (engine)")
plt.tight_layout(); plt.savefig("ch05_friction.png")
