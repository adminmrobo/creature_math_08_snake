# -*- coding: utf-8 -*-
"""뱀 봇 설계도 설정(공통 틀 build/blueprint.py가 읽음). 부품 k번 = k장."""
import math
from blueprint import INK, LINE, AMB, COR, LIL, GRN, CYN, BG, arrow, dim, rep

CONF = dict(
    creature="뱀 봇", code="SN-08", view="평면도", scale="1 : 3 (놀이용 값)", date="2026-12-21",
    designer="bot", reviewer="doctor", helper="haru",
    note="주판봇이 계산해 가며 그린 평면도입니다. 값은 놀이터와 같습니다(마찰 비 r = 10). 부품 번호를 누르면 아래 원리 카드로, 카드를 누르면 그 장으로 갑니다.",
    parts=[
        ("S자 몸 틀", "y = A sin(2πx ÷ λ)", "옆 흔들기 A, S자 한 번 길이 λ", "sine", (330, 300)),
        ("물결 엔진", "c = λ × f", "S자가 꼬리 쪽으로 흘러감", "wave", (520, 190)),
        ("마디 24개", "다음 = 지금 + Δs (cos θ, sin θ)", "각도만 정하면 몸 길이는 그대로", "joints", (240, 300)),
        ("몸 길이 자", "길이 ≈ Σ √(Δx² + Δy²)", "잘게 잘라 피타고라스로 더함", "arclen", (300, 500)),
        ("비늘 마찰", "η = (r − 1) ÷ (r + 1)", "옆이 r배 잘 버텨야 앞으로 감", "friction", (560, 300)),
        ("굽힘 조절기", "r = 10이면 가장 빠른 굽힘 35.3°", "너무 곧아도 너무 굽어도 느림", "maxcurve", (660, 180)),
        ("방향 키", "곡률 b = 1 ÷ 반지름", "각도에 b·s를 더해 원호로 돎", "curv", (500, 490)),
    ],
)

N, L0 = 24, 380  # 마디 수, 몸 길이(도면 단위)

def body_points(t, A=.75, lam=.62):
    ds = L0 / N; x, y = 240.0, 300.0; pts = [(x, y)]
    for i in range(N):
        th = A * math.sin(2 * math.pi * (i / N / lam - t))
        x += ds * math.cos(th); y += ds * math.sin(th); pts.append((x, y))
    return pts

def drawing():
    frames = [body_points(k / 12) for k in range(13)]
    def d(pts): return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    vals = ";".join(d(p) for p in frames)
    spine = (f'<path d="{d(frames[0])}" fill="none" stroke="rgba(159,224,255,.18)" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"><animate attributeName="d" values="{vals}" {rep("2.4s")}/></path>'
             f'<path d="{d(frames[0])}" fill="none" stroke="{CYN}" stroke-width="2.4"><animate attributeName="d" values="{vals}" {rep("2.4s")}/></path>'
             f'<path d="{d(frames[0])}" fill="none" stroke="{AMB}" stroke-width="7" stroke-dasharray="0.1 {L0 / N - .1:.2f}" stroke-linecap="round"><animate attributeName="d" values="{vals}" {rep("2.4s")}/></path>')
    # 마디 점(첫 장면 고정 그림 위에 표시)
    joints = ""
    hx, hy = frames[0][-1]
    hv = ";".join(f"{p[-1][0] - hx:.1f} {p[-1][1] - hy:.1f}" for p in frames)
    head = (f'<g><ellipse cx="{hx + 12:.1f}" cy="{hy:.1f}" rx="20" ry="13" fill="rgba(13,59,102,.85)" stroke="{INK}" stroke-width="2"/><circle cx="{hx + 20:.1f}" cy="{hy - 5:.1f}" r="2.6" fill="#fff"/>'
            f'<animateTransform attributeName="transform" type="translate" values="{hv}" {rep("2.4s")}/></g>')
    # 진행 방향(앞) / 물결 흐름(뒤)
    go = arrow(hx + 40, hy, hx + 90, hy, GRN, 2.6) + f'<text x="{hx + 64:.0f}" y="{hy - 10:.0f}" font-size="12" fill="{GRN}" text-anchor="middle">앞으로</text>'
    flow = f'<g>{arrow(560, 175, 470, 175, LIL, 2)}<animateTransform attributeName="transform" type="translate" values="0 0;-14 0;0 0" {rep("1.2s")}/></g><text x="515" y="166" font-size="12" fill="{LIL}" text-anchor="middle">물결은 꼬리 쪽으로</text>'
    # 비늘 마찰: 몸 한 점의 앞 화살(작게)·옆 화살(크게)
    fx, fy = 560, 300
    fric = (arrow(fx, fy, fx + 22, fy - 8, GRN, 1.8) + arrow(fx, fy, fx + 14, fy + 44, COR, 3))
    # 몸 길이 자: 곡선을 조각으로 잘라 피타고라스
    arc = " ".join(f"{250 + i * 1.5:.1f},{500 - 28 * math.sin(i / 80 * 2 * math.pi):.1f}" for i in range(81))
    chords = " ".join(f"{250 + i * 15:.1f},{500 - 28 * math.sin(i / 8 * 2 * math.pi):.1f}" for i in range(9))
    ruler = (f'<polyline points="{arc}" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="1.4"/><polyline points="{chords}" fill="none" stroke="{AMB}" stroke-width="2"/>'
             f'<path d="M265 {500 - 28 * math.sin(2 * math.pi / 8):.1f} M250 500 H265 V{500 - 28 * math.sin(2 * math.pi / 8):.1f}" fill="none" stroke="{CYN}" stroke-dasharray="2 2"/><text x="310" y="548" font-size="12" fill="{LINE}" text-anchor="middle">Σ √(Δx² + Δy²)</text>')
    # 굽힘 조절기(오른쪽 위): 속도-각도 그래프
    r = 10; v = lambda t: math.cos(t) * (r - 1) * math.sin(t) ** 2 / (math.cos(t) ** 2 + r * math.sin(t) ** 2)
    m = max(v(i / 80 * math.pi / 2) for i in range(81))
    g = " ".join(f"{606 + i * 1.4:.1f},{216 - 76 * v(i / 80 * math.pi / 2) / m:.1f}" for i in range(81))
    gx = 606 + 35.3 / 90 * 112
    gauge = (f'<rect x="598" y="128" width="124" height="100" rx="8" fill="none" stroke="{LINE}" stroke-dasharray="4 4"/><polyline points="{g}" fill="none" stroke="{CYN}" stroke-width="2"/>'
             f'<line x1="{gx:.1f}" y1="136" x2="{gx:.1f}" y2="220" stroke="{AMB}" stroke-dasharray="3 3"/><text x="{gx + 4:.1f}" y="146" font-size="12" fill="{AMB}">35.3°</text>'
             f'<circle r="4" fill="{AMB}"><animateMotion {rep("3s")} path="M{g.replace(" ", " L")}"/></circle>')
    # 방향 키: 곡률 원호
    turn = (f'<circle cx="500" cy="540" r="50" fill="none" stroke="#fff" stroke-opacity=".25" stroke-dasharray="3 4"/>'
            f'<path d="M450 540 A50 50 0 0 1 550 540" fill="none" stroke="{CYN}" stroke-width="3"><animate attributeName="d" values="M450 540 A50 50 0 0 1 550 540;M440 540 A100 100 0 0 1 560 540;M450 540 A50 50 0 0 1 550 540" {rep("4s")}/></path>'
            f'<line x1="500" y1="540" x2="500" y2="490" stroke="{AMB}"/><text x="508" y="525" font-size="12" fill="{AMB}">R = 1 ÷ b</text>')
    ys = [p[1] for p in frames[0]]; top, bot = min(ys), max(ys)
    dims = dim(226, top, 226, bot, "2A", -1, 13) + dim(240, 130, 240 + L0 * .62, 130, "λ (파장)", 1, 13)
    tail = f'<circle cx="240" cy="300" r="5" fill="{AMB}"/>'
    return spine + tail + head + go + flow + fric + ruler + gauge + turn + dims
