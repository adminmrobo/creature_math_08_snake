# -*- coding: utf-8 -*-
"""AI가 만든 코드 검사기 — 장 페이지의 프롬프트로 AI가 만든 코드를 실행해, 출력 숫자가 기준값과 맞는지 확인합니다.

사용법:
    python check_ai.py ch05 ai_friction.py

- AI 코드를 따로 만든 빈 폴더에서 실행하고(최대 120초), 화면에 찍힌 숫자를 모읍니다.
- 기준값(이 저장소의 python/ch0N_*.py가 낸 값)이 출력에 있는지 허용 오차 안에서 찾습니다.
- '흔한 실수 신호'에 해당하는 숫자가 보이면 따로 알려 줍니다.
- 결과는 판정을 돕는 참고입니다. 출력 형식이 다르면 숫자를 못 찾을 수 있으니, 이상하면 출력을 직접 읽어 보세요.
"""
import os, re, shutil, subprocess, sys, tempfile

# 장별 기준값: (설명, 값, 허용 오차)
EXPECT = {
    "ch01": [("x=0.125 → y", 0.0707, 0.0005), ("x=0.25 → y", 0.1, 0.0005), ("가장 가파른 기울기", 0.628, 0.002), ("기울기 각도(도)", 32.1, 0.2)],
    "ch02": [("물결 빠르기 c", 0.8, 0.001), ("t=0.25 마루 자리", 0.45, 0.002), ("t=0.5 마루 자리", 0.65, 0.002), ("박자 차이(도)", 7.5, 0.05), ("주기(초)", 1.25, 0.005)],
    "ch03": [("마디 4개 끝 x", 3.732, 0.002), ("A=0.9 곧은 거리", 0.808, 0.003), ("A=1.4 곧은 거리", 0.567, 0.003)],
    "ch04": [("4조각 길이", 1.077, 0.001), ("1000조각 길이", 1.0924, 0.0005), ("A=0.2 곡선 길이", 1.3207, 0.0005), ("A=0.3 파장", 0.618, 0.002)],
    "ch05": [("앞 몫", 0.707, 0.002), ("r=2 비율", 0.333, 0.002), ("r=10 비율", 0.818, 0.002), ("엔진 r=10 전진", 0.526, 0.01)],
    "ch06": [("r=10 30도 비율", 0.600, 0.002), ("r=10 가장 빠른 각도", 35.3, 0.2), ("r=10 가장 큰 비율", 0.612, 0.002), ("r=50 가장 빠른 각도", 24.6, 0.2)],
    "ch07": [("b=2 반지름", 0.5, 0.001), ("b=1 둘레", 6.283, 0.002), ("45도 옆 곡률", 1.178, 0.002), ("한도 적용", 2.0, 0.001)],
}
# 흔한 실수 신호: (설명, 판정 함수(숫자 목록) → 참이면 경고)
FLAGS = {
    "ch01": [("x=0.25에서 0.0247 → sin 안에 2π를 빠뜨렸을 수 있음", lambda xs: any(abs(x - 0.0247) < 5e-4 for x in xs))],
    "ch02": [("물결 빠르기가 1.25 → λ × f 대신 λ ÷ f로 계산했을 수 있음", lambda xs: any(abs(x - 1.25) < 1e-3 for x in xs) and not any(abs(x - 0.8) < 1e-3 for x in xs)),
             ("마루 자리가 0.05 → 부호를 + f·t로 써서 물결이 머리 쪽으로 갔을 수 있음", lambda xs: any(abs(x - 0.05) < 2e-3 for x in xs))],
    "ch03": [("곧은 거리 대신 몸 길이가 1보다 크게 나옴 → 각도를 더하지 않고 y = sin(…)을 썼을 수 있음", lambda xs: any(1.05 < x < 1.7 for x in xs) and not any(abs(x - 0.808) < 3e-3 for x in xs))],
    "ch04": [("길이가 0.4 근처 → 가로 몫 Δx를 빠뜨렸을 수 있음", lambda xs: any(abs(x - 0.4) < 0.01 for x in xs) and not any(abs(x - 1.0924) < 5e-4 for x in xs))],
    "ch05": [("r=1에서도 전진 → 마찰을 앞·옆으로 나누지 않았거나 몸 모양 변화 속도를 빠뜨렸을 수 있음", lambda xs: False)],
    "ch06": [("가장 빠른 각도 54.7 → 분모 (cos²θ + r·sin²θ)를 빠뜨렸을 수 있음", lambda xs: any(abs(x - 54.7) < 0.3 for x in xs))],
    "ch07": [("b=2 반지름이 2 → 1 ÷ b 대신 b를 썼을 수 있음", lambda xs: not any(abs(x - 0.5) < 1e-3 for x in xs))],
}

def numbers(text):
    return [float(m) for m in re.findall(r"-?\d+(?:\.\d+)?", text.replace(",", ""))]

def main():
    if len(sys.argv) != 3 or sys.argv[1] not in EXPECT:
        print(__doc__); print("장 이름:", ", ".join(EXPECT)); sys.exit(1)
    ch, code = sys.argv[1], os.path.abspath(sys.argv[2])
    d = tempfile.mkdtemp(); shutil.copy(code, d)
    try:
        r = subprocess.run([sys.executable, os.path.basename(code)], cwd=d, capture_output=True, text=True, timeout=120)
    except subprocess.TimeoutExpired:
        print("✗ 120초 안에 끝나지 않았습니다. 그래프 창(plt.show)을 띄우는 코드라면 닫거나 저장만 하게 바꿔 보세요."); sys.exit(2)
    out = r.stdout
    print("── AI 코드 출력 ──────────────"); print(out.strip() or "(출력 없음)")
    if r.returncode:
        print("── 오류 ──"); print(r.stderr.strip()[-800:])
    xs = numbers(out)
    print("── 기준값 대조 ──────────────")
    ok = 0
    for label, val, tol in EXPECT[ch]:
        hit = any(abs(x - val) <= tol + 1e-12 for x in xs)
        ok += hit
        print(f"{'✓' if hit else '✗'} {label}: 기준 {val}" + ("" if hit else "  ← 출력에서 찾지 못함"))
    for label, f in FLAGS.get(ch, []):
        if f(xs): print("⚠", label)
    print(f"── {ok}/{len(EXPECT[ch])} 일치 ──")
    print("숫자가 다르면 장 페이지의 'AI 판단 코너'에서 무엇을 빼먹었는지 찾아보세요.")

if __name__ == "__main__":
    main()
