# 3장 각도를 더해 몸 만들기 — 마디마다 각도 θ = A·sin(2π(s ÷ λ − f·t))를 정하고 (cos θ, sin θ)를 이어 붙인다.
# 실행: python ch03_angles.py  →  ch03_angles.png
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams["axes.unicode_minus"] = False

# 작은 예: 길이 1인 마디 4개, 각도 0°, 30°, 0°, −30°
x = y = 0.0
for k, deg in enumerate((0, 30, 0, -30), 1):
    th = np.radians(deg); x += np.cos(th); y += np.sin(th)
    print(f"마디 {k} (각도 {deg:>3}도): 끝점 = ({x:.3f}, {y:.3f})")

def body(A, N=48, L=1.0, K=1.0, t=0.0, f=0.8):
    s = (np.arange(N) + 0.5) / N * L; ds = L / N
    th = A * np.sin(2 * np.pi * (K * s / L - f * t))
    px = np.concatenate([[0], np.cumsum(np.cos(th) * ds)]); py = np.concatenate([[0], np.cumsum(np.sin(th) * ds)])
    return px, py
for A in (0.3, 0.9, 1.4):
    px, py = body(A)
    length = np.sum(np.hypot(np.diff(px), np.diff(py)))
    print(f"최대 굽힘 A = {A} (약 {np.degrees(A):.0f}도): 몸 길이 {length:.3f}, 머리~꼬리 곧은 거리 {px[-1]:.3f}")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3.8), dpi=110)
xs = np.cumsum([0, *np.cos(np.radians([0, 30, 0, -30]))]); ys = np.cumsum([0, *np.sin(np.radians([0, 30, 0, -30]))])
a1.plot(xs, ys, "-o", color="#2f7fb8"); a1.set_aspect("equal"); a1.set_title("4 links: angles 0, 30, 0, -30 deg")
for A, col in ((0.3, "#7bd389"), (0.9, "#2f7fb8"), (1.4, "#e2577f")):
    px, py = body(A); a2.plot(px, py, color=col, lw=2, label=f"A = {A} rad")
a2.set_aspect("equal"); a2.legend(fontsize=8); a2.set_title("Same length 1, different bending A")
plt.tight_layout(); plt.savefig("ch03_angles.png")
