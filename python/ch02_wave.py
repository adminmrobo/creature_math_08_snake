# 2장 진행파 — 시간 t를 넣으면 S자가 꼬리 쪽으로 흘러간다: y = A·sin(2π(x ÷ λ − f·t))
# 실행: python ch02_wave.py  →  ch02_wave.png
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams["axes.unicode_minus"] = False

A, lam, f = 0.1, 1.0, 0.8              # 진폭, 파장, 1초에 흔드는 횟수(진동수)
def y(x, t): return A * np.sin(2 * np.pi * (x / lam - f * t))
c = lam * f
print(f"물결 빠르기 c = 파장 × 진동수 = {lam} × {f} = {c:.2f} (1초에 몸 길이의 {c:.2f}배)")
for t in (0.0, 0.25, 0.5):
    crest = 0.25 + c * t               # 마루(가장 높은 곳)가 있는 자리
    print(f"t = {t}초: 마루 자리 x = 0.25 + {c} × {t} = {crest:.3f}, 그 자리 y = {y(crest, t):.4f}")
N = 48
print(f"마디 {N}개면 이웃 마디의 박자 차이 = 360 ÷ {N} = {360/N:.1f}도")
print(f"한 번 흔드는 데 걸리는 시간(주기) = 1 ÷ {f} = {1/f:.2f}초")

xs = np.linspace(0, 1, 300)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3.8), dpi=110)
for t, col in ((0, "#2f7fb8"), (0.25, "#e0952f"), (0.5, "#e2577f")):
    a1.plot(xs, y(xs, t), color=col, label=f"t = {t} s")
    a1.plot(0.25 + c * t, A, "o", color=col)
a1.set_title("The S moves toward the tail (x grows)"); a1.set_aspect("equal"); a1.set_ylim(-0.25, 0.25); a1.legend(fontsize=8); a1.set_xlabel("x (0 = head, 1 = tail)")
T = np.linspace(0, 2.5, 200); X = np.linspace(0, 1, 120); XX, TT = np.meshgrid(X, T)
a2.pcolormesh(XX, TT, y(XX, TT), cmap="coolwarm", shading="auto")
a2.plot(0.25 + c * T, T, "k--", lw=1)
a2.set_xlim(0, 1); a2.set_xlabel("x along the body"); a2.set_ylabel("time t (s)"); a2.set_title(f"Crests travel at c = {c:.2f} body/s")
plt.tight_layout(); plt.savefig("ch02_wave.png")
