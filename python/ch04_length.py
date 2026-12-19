# 4장 곡선의 길이 — 잘게 자른 조각마다 피타고라스 √(Δx² + Δy²)를 더한다.
# 실행: python ch04_length.py  →  ch04_length.png
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams["axes.unicode_minus"] = False

def length(A, lam=1.0, n=1000):
    x = np.linspace(0, lam, n + 1); y = A * np.sin(2 * np.pi * x / lam)
    return np.sum(np.sqrt(np.diff(x) ** 2 + np.diff(y) ** 2))
print("한 파장(λ = 1)짜리 S자의 길이, A = 0.1:")
for n in (2, 4, 8, 16, 1000):
    print(f"  {n:>4}조각으로 자르면 {length(0.1, n=n):.4f}")
for A in (0.05, 0.1, 0.2, 0.3):
    L = length(A)
    print(f"A = {A}: 곡선 길이 {L:.4f} → 몸 길이 1인 뱀이 만드는 파장 = 1 ÷ {L:.4f} = {1/L:.3f}")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3.8), dpi=110)
xf = np.linspace(0, 1, 400); a1.plot(xf, 0.1 * np.sin(2 * np.pi * xf), color="#c9d3dd", lw=4, label="curve")
for n, col in ((4, "#e2577f"), (8, "#e0952f"), (16, "#2f7fb8")):
    x = np.linspace(0, 1, n + 1); a1.plot(x, 0.1 * np.sin(2 * np.pi * x), "-o", ms=3, color=col, label=f"{n} pieces: {length(0.1, n=n):.4f}")
a1.set_aspect("equal"); a1.set_ylim(-0.2, 0.25); a1.legend(fontsize=8, loc="upper right"); a1.set_title("More pieces, closer to the true length")
As = np.linspace(0, 0.4, 60); a2.plot(As, [length(a) for a in As], color="#2f7fb8")
a2.set_xlabel("amplitude A (wavelength 1)"); a2.set_ylabel("length of one S"); a2.set_title("Bigger swing, longer body for one S")
plt.tight_layout(); plt.savefig("ch04_length.png")
