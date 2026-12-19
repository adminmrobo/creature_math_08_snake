# 6장 가장 빠른 굽힘 — 너무 곧으면 밀 곳이 없고, 너무 굽으면 옆으로 헛힘. 가운데에 최댓값이 있다.
# 몸이 각도 θ로 놓일 때 속도 비율 v = cos θ · (r − 1)·sin²θ ÷ (cos²θ + r·sin²θ)
# 실행: python ch06_best.py  →  ch06_best.png
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams["axes.unicode_minus"] = False

def v(deg, r):
    th = np.radians(deg); return np.cos(th) * (r - 1) * np.sin(th) ** 2 / (np.cos(th) ** 2 + r * np.sin(th) ** 2)
for deg in (10, 30, 45, 70):
    print(f"r = 10, 각도 {deg}도: 속도 비율 {v(deg, 10):.3f}")
degs = np.arange(0, 90.01, 0.1)
for r in (2, 10, 50):
    k = np.argmax(v(degs, r)); print(f"r = {r:>2}: 가장 빠른 각도 {degs[k]:.1f}도, 속도 비율 {v(degs[k], r):.3f}")
# 엔진(사인파 몸)으로 최대 굽힘 A를 바꿔 가며 재기, r = 10
def shape(t, A, N=40):
    s = (np.arange(N) + 0.5) / N; th = A * np.sin(2 * np.pi * (s - t))
    p = -np.c_[np.cumsum(np.cos(th)), np.cumsum(np.sin(th))] / N
    return p - p.mean(0), np.c_[np.cos(th), np.sin(th)]
def travel(A, r=10, T=3.0, dt=1 / 60):
    X = np.zeros(2); psi = 0.0; xs = []
    for k in range(int(T / dt)):
        P, Tg = shape(k * dt, A); P2, _ = shape(k * dt + dt, A); U = (P2 - P) / dt
        M3 = np.zeros((3, 3)); b = np.zeros(3)
        for p, tg, u in zip(P, Tg, U):
            nn = np.array([-tg[1], tg[0]]); M = (np.outer(tg, tg) + r * np.outer(nn, nn)) / 40
            B = np.array([[1, 0, -p[1]], [0, 1, p[0]]]); M3 += B.T @ M @ B; b -= B.T @ M @ u
        q = np.linalg.solve(M3, b); R = np.array([[np.cos(psi), -np.sin(psi)], [np.sin(psi), np.cos(psi)]])
        X = X + R @ q[:2] * dt; psi += q[2] * dt; xs.append(X[0])
    return (xs[-1] - xs[len(xs) // 3]) / 2
As = [0.2, 0.6, 1.0, 1.4]; ds = [travel(a) for a in As]
for a, d in zip(As, ds): print(f"엔진 사인파 몸, 최대 굽힘 A = {a} ({np.degrees(a):.0f}도): 물결 한 번에 {d:.3f} 전진")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3.8), dpi=110)
for r, col in ((2, "#7bd389"), (10, "#2f7fb8"), (50, "#e2577f")):
    vv = v(degs, r); k = np.argmax(vv); a1.plot(degs, vv, color=col, label=f"r = {r}"); a1.plot(degs[k], vv[k], "o", color=col)
a1.set_xlabel("body angle (deg)"); a1.set_ylabel("speed ratio"); a1.legend(fontsize=8); a1.set_title("Too straight or too bent: both slow")
a2.plot(np.degrees(As), ds, "o-", color="#e0952f"); a2.set_xlabel("max bend A (deg)"); a2.set_ylabel("advance per wave"); a2.set_title("Engine, sine body, r = 10")
plt.tight_layout(); plt.savefig("ch06_best.png")
