# 1장 사인파 — 뱀의 S자 몸을 y = A·sin(2πx ÷ λ)로 그린다.
# 실행: python ch01_sine.py  →  ch01_sine.png
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams["axes.unicode_minus"] = False

A, lam = 0.1, 1.0                      # 진폭(옆으로 흔드는 크기), 파장(S자 한 번의 길이)
def y(x, A=A, lam=lam): return A * np.sin(2 * np.pi * x / lam)
for x in (0.125, 0.25, 0.5, 0.75):
    print(f"x = {x}: y = 0.1 × sin(2π × {x}) = {y(x):.4f}")
slope = 2 * np.pi * A / lam            # 가장 가파른 기울기 (x = 0에서)
print(f"가장 가파른 기울기 = 2π × A ÷ λ = {slope:.3f} → 각도 {np.degrees(np.arctan(slope)):.1f}도")
print(f"파장을 0.5로 줄이면 기울기 = {2*np.pi*A/0.5:.3f} → 각도 {np.degrees(np.arctan(2*np.pi*A/0.5)):.1f}도")

xs = np.linspace(0, 2, 400)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3.6), dpi=110)
for AA, col in ((0.05, "#7bd389"), (0.1, "#2f7fb8"), (0.2, "#e2577f")):
    a1.plot(xs, y(xs, AA), color=col, label=f"A = {AA}")
a1.set_title("Amplitude A: how far the body swings"); a1.set_aspect("equal"); a1.legend(fontsize=8, loc="upper right"); a1.set_ylim(-0.35, 0.35)
for LL, col in ((0.5, "#e0952f"), (1.0, "#2f7fb8"), (2.0, "#7a5cc7")):
    a2.plot(xs, y(xs, 0.1, LL), color=col, label=f"wavelength = {LL}")
a2.set_title("Wavelength: length of one S"); a2.set_aspect("equal"); a2.legend(fontsize=8, loc="upper right"); a2.set_ylim(-0.35, 0.35)
for a in (a1, a2): a.set_xlabel("x (along the body)")
plt.tight_layout(); plt.savefig("ch01_sine.png")
