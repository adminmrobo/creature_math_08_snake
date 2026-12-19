# 첫 화면 목차 카드: 장마다 미니 인포그래픽 + 그 장을 이끄는 조수 얼굴
import math
from html import escape as E
from chapters import CAST, CHAPTERS

GUIDE = {1: "sia", 2: "haru", 3: "moa", 4: "sia", 5: "haru", 6: "moa", 7: "haru"}   # 장 대화에서 박사와 묻고 답하는 조수
G, GD, A, C, B, S = "#7bd389", "#2f8f63", "#f2a541", "#e2577f", "#2f7fb8", "#5b6878"


def t(x, y, s, size=12, col=GD, anchor="middle", w="700"):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}" text-anchor="{anchor}" font-weight="{w}">{s}</text>'


def arrow(i, col):
    return f'<defs><marker id="ar{i}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5 0 10z" fill="{col}"/></marker></defs>'


def sine(x0, x1, y0, amp, lam, phase=0, n=60):
    return " ".join(f"{x0 + (x1 - x0) * k / n:.1f},{y0 - amp * math.sin(2 * math.pi * ((x1 - x0) * k / n / lam) - phase):.1f}" for k in range(n + 1))


def snake(pts, col=G, w=8):
    return f'<polyline points="{pts}" fill="none" stroke="{GD}" stroke-width="{w + 3}" stroke-linecap="round"/><polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'


def art(n):
    if n == 1:   # 사인파: 진폭과 파장
        return (snake(sine(24, 216, 52, 26, 96)) + f'<circle cx="216" cy="52" r="6" fill="{GD}"/>'
                + f'<line x1="48" y1="26" x2="48" y2="52" stroke="{C}" stroke-width="2" stroke-dasharray="3 2"/>' + t(58, 22, "A", 12, C, "start")
                + f'<line x1="48" y1="94" x2="144" y2="94" stroke="{B}" stroke-width="2"/>' + t(96, 92, "λ", 12, B)
                + t(120, 112, "y = A·sin(2πx ÷ λ)"))
    if n == 2:   # 진행파: 두 시각의 물결과 화살표
        return (f'<polyline points="{sine(20, 220, 50, 22, 90)}" fill="none" stroke="{S}" stroke-width="2" stroke-dasharray="4 3" opacity=".6"/>'
                + snake(sine(20, 220, 50, 22, 90, 1.2), w=6) + arrow(2, C)
                + f'<line x1="120" y1="88" x2="190" y2="88" stroke="{C}" stroke-width="3" marker-end="url(#ar2)"/>' + t(80, 92, "물결 →", 11, C)
                + t(120, 112, "빠르기 c = λ × f", col=C))
    if n == 3:   # 각도 더하기: 마디 잇기
        pts, x, y = [(30, 60)], 30, 60
        for d in (0, 30, 50, 20, -20, -50, -30, 0):
            x += 24 * math.cos(math.radians(d)); y -= 24 * math.sin(math.radians(d)); pts.append((x, y))
        p = " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
        return (snake(p, w=6) + "".join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="3.5" fill="{A}"/>' for a, b in pts)
                + t(120, 112, "(cos θ, sin θ)를 이어 붙이기"))
    if n == 4:   # 곡선의 길이: 꺾은선과 직각삼각형
        pts = [(20 + 25 * k, 55 - 30 * math.sin(2 * math.pi * k / 8)) for k in range(9)]
        p = " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
        return (f'<polyline points="{sine(20, 220, 55, 30, 200)}" fill="none" stroke="#c9d3dd" stroke-width="7"/>'
                + f'<polyline points="{p}" fill="none" stroke="{C}" stroke-width="2.5"/>'
                + f'<path d="M45 34 L70 34 L70 25" fill="none" stroke="{B}" stroke-width="1.5"/>'
                + t(120, 112, "조각마다 √(Δx² + Δy²)", col=C))
    if n == 5:   # 마찰 비대칭: 얼음판과 홈 매트
        grooves = "".join(f'<line x1="{128 + 9 * k}" y1="30" x2="{128 + 9 * k}" y2="80" stroke="#e7cfa6"/>' for k in range(11))
        return (f'<rect x="12" y="26" width="100" height="58" rx="8" fill="#eef5fb"/><rect x="124" y="26" width="104" height="58" rx="8" fill="#fff6ea"/>' + grooves
                + snake(sine(22, 102, 55, 10, 40), w=5) + snake(sine(134, 200, 55, 10, 40), w=5) + arrow(5, GD)
                + f'<line x1="204" y1="55" x2="224" y2="55" stroke="{GD}" stroke-width="3" marker-end="url(#ar5)"/>'
                + t(62, 98, "r = 1 → 제자리", 10, B) + t(176, 98, "r = 10 → 쭉", 10, A)
                + t(120, 116, "(r − 1) ÷ (r + 1)"))
    if n == 6:   # 최댓값: 언덕 곡선과 꼭대기
        r = 10
        pts = " ".join(f"{30 + d * 2:.1f},{92 - 80 * math.cos(math.radians(d)) * (r - 1) * math.sin(math.radians(d)) ** 2 / (math.cos(math.radians(d)) ** 2 + r * math.sin(math.radians(d)) ** 2):.1f}" for d in range(0, 91, 3))
        return (f'<line x1="30" y1="92" x2="212" y2="92" stroke="{S}"/>' + f'<polyline points="{pts}" fill="none" stroke="{B}" stroke-width="3"/>'
                + f'<circle cx="{30 + 35.3 * 2:.1f}" cy="{92 - 80 * 0.612:.1f}" r="5" fill="{C}"/>' + t(140, 38, "35.3°에서 가장 빠름", 11, C)
                + t(120, 112, "너무 곧아도, 너무 굽어도 느림", col=B))
    if n == 7:   # 곡률: 원호로 굽은 몸과 먹이
        R = 46
        pts = " ".join(f"{80 + R * math.sin(a / 20):.1f},{96 - R + R * math.cos(a / 20):.1f}" for a in range(0, 41))
        return (f'<circle cx="80" cy="50" r="{R}" fill="none" stroke="#c9d3dd" stroke-dasharray="4 4"/>' + snake(pts, w=7)
                + f'<circle cx="190" cy="30" r="8" fill="{C}"/>' + arrow(7, A)
                + f'<line x1="126" y1="52" x2="178" y2="34" stroke="{A}" stroke-width="2.5" marker-end="url(#ar7)"/>'
                + t(120, 112, "곡률 b = 1 ÷ 반지름"))


def cards():
    out = []
    for c in CHAPTERS:
        q, _, concept = c["title"].partition(" — ")
        g = GUIDE[c["num"]]
        faces = "".join(f'<img src="{CAST[k][1]}" alt="{CAST[k][0]}" title="{CAST[k][0]}" width="26" height="26">' for k in ("doctor", g, "bot", "fly"))
        out.append(
            f'<a class="toc-card" href="{c["slug"]}.html">'
            f'<div class="art"><svg viewBox="0 0 240 120" role="img" aria-label="{E(concept)} 미리보기 그림">{art(c["num"])}</svg><span class="no">{c["num"]}</span></div>'
            f'<div class="body"><div class="q">{E(q)}</div><div class="concept">{E(concept)}</div>'
            f'<div class="who"><img class="guide" src="{CAST[g][1]}" alt="" width="40" height="40"><span><b>{CAST[g][0]}</b>와 함께</span><span class="faces">{faces}</span></div></div></a>')
    return "\n    ".join(out)
