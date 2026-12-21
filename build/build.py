# -*- coding: utf-8 -*-
"""장 페이지 7개(ch01~ch07.html)와 꾸러미(data/ontology.json)를 만든다.
python3 build/build.py   (저장소 맨 위에서 실행)
- 파이썬 코드 본문과 실행 결과(출력)는 python/ 폴더의 스크립트를 실제로 돌려서 넣는다."""
import html, json, os, shutil, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chapters import CAST, CHAPTERS, MORE_QUIZ, SCENES, PREVIEWS, REFS
from toc import cards as toc_cards

SITE = "https://adminmrobo.github.io/creature_math_08_snake/"
SERIES = "뱀 수학 연구실"

def scene(c):
    g, p = c["scene_key"]
    if g and os.path.exists(os.path.join(ROOT, SCENES[g][0])): return SCENES[g]
    return PREVIEWS[p]
AUTHOR = "안상선"
E = html.escape

def run_py(name):
    d = tempfile.mkdtemp()
    shutil.copy(os.path.join(ROOT, "python", name), d)
    r = subprocess.run([sys.executable, name], cwd=d, capture_output=True, text=True, timeout=300)
    if r.returncode: raise SystemExit(f"{name} 실행 실패\n{r.stderr}")
    return r.stdout.strip()

def say(lines):
    out = []
    for k, t in lines:
        name, img, cls = CAST[k]
        out.append(f'<div class="say {cls}"><img src="{img}" alt="{name}" width="52" height="52"><div class="b"><span class="who">{name}</span>{E(t)}</div></div>')
    return '<div class="talk">' + "".join(out) + "</div>"

def nav(cur):
    items = ['<a href="index.html">처음</a>'] + [f'<a href="{c["slug"]}.html"{" class=on" if c["num"] == cur else ""}>{c["num"]} {c["short"]}</a>' for c in CHAPTERS] + ['<a href="practice/">마지막 장 연습장</a>', '<a href="playground.html">놀이터</a>']
    return '<nav class="topnav" aria-label="장 목록">' + "".join(items) + "</nav>"

def chmap(cur):
    parts = []
    for c in CHAPTERS:
        parts.append(f'<span class="{"on" if c["num"] == cur else ""}">{c["num"]} {c["short"]}</span>')
    return '<div class="map" aria-label="전체 지도">' + '<i>→</i>'.join(parts) + "</div>"

def page(c):
    m, w = c["math"], c["why"]
    code = open(os.path.join(ROOT, "python", c["py"]), encoding="utf-8").read()
    out = run_py(c["py"])
    prev_c = next((x for x in CHAPTERS if x["num"] == c["num"] - 1), None)
    next_c = next((x for x in CHAPTERS if x["num"] == c["num"] + 1), None)
    asker = CAST[m["who"]]
    ld = {"@context": "https://schema.org", "@type": "LearningResource", "name": c["title"], "inLanguage": "ko",
          "author": {"@type": "Person", "name": AUTHOR}, "isPartOf": {"@type": "CreativeWorkSeries", "name": SERIES},
          "teaches": [k for k, _ in c["kg"]], "url": SITE + c["slug"] + ".html"}
    pager = '<div class="pager">' + (f'<a href="{prev_c["slug"]}.html"><small>← 앞 장</small>{prev_c["num"]}장 {E(prev_c["short"])}</a>' if prev_c else f'<a href="index.html"><small>← 처음으로</small>{SERIES}</a>') \
            + (f'<a class="next" href="{next_c["slug"]}.html"><small>다음 장 →</small>{next_c["num"]}장 {E(next_c["short"])}</a>' if next_c else '<a class="next" href="practice/"><small>마지막 장 →</small>실전 연습장</a>') + "</div>"
    quizzes = [c["quiz"]] + MORE_QUIZ.get(c["num"], [])
    def qhtml(k, q):
        opts = "".join(f'<button class="opt" data-ok="{1 if ok else 0}">{E(t)}</button>' for t, ok in q["opts"])
        return f'<div class="quiz" data-right="{E(q["right"])}" data-wrong="{E(q["wrong"])}"><b>질문 {k}. {E(q["q"])}</b><div class="opts">{opts}</div><div class="fb" aria-live="polite"></div></div>'
    quiz_html = "".join(qhtml(k + 1, q) for k, q in enumerate(quizzes))
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{c['num']}장 {E(c['title'])} · {SERIES}</title>
<meta name="author" content="{AUTHOR} ((주)M-Robo 대표)">
<meta name="description" content="{E(c['three'][0])}">
<meta name="ahnboat:skill" content="ai-lab-explainer-plain 1.6">
<meta property="og:title" content="{c['num']}장 {E(c['title'])}">
<meta property="og:description" content="{E(c['three'][0])}">
<meta property="og:image" content="{SITE}img/og_cover.jpg">
<link rel="icon" href="img/favicon.svg">
<meta property="og:type" content="article">
<link rel="stylesheet" href="css/lab.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<main>
{nav(c['num'])}
<div class="kicker">{SERIES} · {c['num']}장</div>
<h1>{E(c['title'])}</h1>
<figure class="hero"><img src="{scene(c)[0]}" alt="{E(scene(c)[1])}" width="1200" height="675"><figcaption>{E(scene(c)[1])}</figcaption></figure>

<div class="three">
  <h3>처음 오신 분께 — 이 장을 3줄로</h3>
  <ol><li><b>무엇을:</b> {E(c['three'][0])}</li><li><b>왜 중요한가:</b> {E(c['three'][1])}</li><li><b>현장에서는:</b> {E(c['three'][2])}</li></ol>
  <p class="note">코드와 수식을 몰라도 됩니다. 파이썬 코드는 맨 아래 접기 상자에 있습니다.</p>
  {chmap(c['num'])}
</div>
<nav class="jump" aria-label="이 장 안에서 바로 가기"><a href="#situation">① 상황</a><a href="#why">② 왜</a><a href="#diagram">③ 그림</a><a href="#experiment">④ 실험</a><a href="#meaning">⑤ 뜻</a><a href="#python">⑥ 파이썬</a><a href="#prompt">⑦ 프롬프트</a><a href="#quiz">⑧ 질문</a></nav>

<section class="step" id="situation">
  <h2>① 상황 — 오늘의 질문</h2>
  {say(c['open_talk'])}
</section>

<section class="step" id="why">
  <h2>② 왜 이 방법을 쓰나</h2>
  <div class="pair">
    <div class="box why">
      <h3>왜 이 방법을 쓰나</h3>
      <p><b>문제 상황</b> — {E(w['problem'])}</p>
      <p><b>앞 방법의 한계</b> — {E(w['limit'])}</p>
      <p><b>해법</b> — {E(w['fix'])}</p>
      <div class="easy"><b>쉽게 말하면</b> {E(w['easy'])}</div>
    </div>
    <div class="box math">
      <h3>수학 수식을 어려워하는 조수가 대신 물어봅니다</h3>
      <div class="qa"><img src="{asker[1]}" alt="{asker[0]}"><div><b>{asker[0]}</b> {E(m['q'])}</div></div>
      <p class="school">{E(m['school'])}</p>
      <div class="formula">{E(m['formula']).replace(chr(10), '<br>')}</div>
      <table class="parts"><tr><th>조각</th><th>읽는 법과 뜻</th></tr>{''.join(f'<tr><td><b>{E(a)}</b></td><td>{E(b)}</td></tr>' for a, b in m['parts'])}</table>
      <h3 style="margin-top:12px">숫자로 한 번 해 보기</h3>
      <ul class="calc">{''.join(f'<li>{x}</li>' for x in m['calc'])}</ul>
      <div class="qa" style="margin-top:12px"><img src="{asker[1]}" alt="{asker[0]}"><div><b>{asker[0]}</b> {E(m['after'])}</div></div>
    </div>
  </div>
  <p class="relax">여기서 한 번 멈춰도 괜찮아요. 위 계산은 아래 실험 패널과 파이썬 코드에서 똑같은 값으로 다시 나옵니다.</p>
</section>

<section class="step" id="diagram">
  <h2>③ 그림으로 보기</h2>
  <figure class="diagram">{c['diagram']}<figcaption>{E(c['diagram_cap'])}</figcaption></figure>
</section>

<section class="step" id="experiment">
  <h2>④ 직접 움직여 보기</h2>
  {say(c['pre_talk'])}
  <div id="anim" data-hint="{E(c['anim_hint'])}" data-alt="{E(c['title'])} 실험 애니메이션"></div>
  <a class="playlink" href="playground.html?{c['playq']}">3D 놀이터에서 이 값 바꿔 보기 →</a>
  <details class="fold"><summary>15초 쇼츠로 다시 보기 <span class="sub">video/shorts/short_ch{c['num']}.mp4</span></summary><div class="in">
    <video src="video/shorts/short_ch{c['num']}.mp4" controls playsinline preload="none" style="width:100%;max-width:300px;display:block;margin:0 auto;border-radius:12px;border:1px solid var(--line)" aria-label="{c['num']}장 15초 쇼츠: 질문, 실험 화면, 숫자 자막 세 개"></video>
  </div></details>
</section>

<section class="step" id="meaning">
  <h2>⑤ 이 숫자가 뜻하는 것</h2>
  <div class="cols"><div><h3>일상으로 치면</h3><p>{E(c['daily'])}</p></div><div><h3>현장에서는</h3><p>{E(c['field'])}</p></div></div>
  <div class="limit"><h3>이 방법의 한계 — 여기서는 단순하게 봤어요</h3><p>{E(c['limit'])}</p>{c.get('limit_ref', '')}</div>
  <div class="box" style="margin-top:14px"><h3>참고 학습 — 연구실의 다른 글에서 이어 보기</h3><ul>{''.join(f'<li><a href="{u}">{E(t)}</a> — {E(d)}</li>' for t, u, d, sh in REFS[c['num']])}</ul><p class="kicker" style="margin:6px 0 0">더 많은 글: <a href="https://ahnboat.xyz/articlestudy/">ahnboat.xyz · Article &amp; Study</a> · <a href="https://adminmrobo.github.io/">adminmrobo.github.io</a></p></div>
</section>

<section class="step" id="python">
  <h2>⑥ 파이썬으로 같은 값 확인하기</h2>
  <p>아래 코드는 이 장의 계산을 그대로 옮긴 것입니다. 실제로 실행한 출력과 그림을 함께 실었습니다.</p>
  <details class="fold"><summary>교안의 파이썬 코드로 보면 (몰라도 됩니다) <span class="sub">python/{c['py']}</span></summary><div class="in">
    <table class="parts"><tr><th>코드 한 줄</th><th>뜻</th></tr>{''.join(f'<tr><td><code>{E(a)}</code></td><td>{E(b)}</td></tr>' for a, b in c['pyline'])}</table>
    <pre class="code"><code>{E(code)}</code></pre>
    <h3>실행하면 나오는 출력</h3>
    <div class="out">{E(out)}</div>
  </div></details>
  <p><a class="playlink" href="https://colab.research.google.com/github/{REPO}/blob/main/python/notebooks/{c['py'].replace('.py', '.ipynb')}">Colab에서 바로 실행하기 (설치 없이) →</a></p>
  <figure class="result"><img src="{c['pyimg']}" alt="{E(c['title'])} 파이썬 실행 결과 그래프" loading="lazy"><figcaption class="kicker">python/{c['py']} 실행 결과</figcaption></figure>
</section>

<section class="step" id="prompt">
  <h2>⑦ 이 코드를 AI에게 만들게 하려면</h2>
  <div class="prompt"><h3>코드를 만드는 프롬프트</h3><button class="btn copy">프롬프트 복사</button><pre>{E(c['prompt'])}</pre></div>
  <div class="aicheck"><h3>AI 판단 코너 — AI가 낸 코드에서 이것부터 확인하세요</h3><ol>{''.join(f'<li>{E(x)}</li>' for x in c['aicheck'])}</ol>
  <p class="kicker" style="margin:8px 0 0">위 목록은 이런 코드를 만들 때 흔히 생기는 실수 유형입니다. 실제로 확인하려면 AI가 만든 코드를 <code>ai.py</code>로 저장하고 <a href="python/check_ai.py">check_ai.py</a>로 기준값과 대조하세요: <code>python check_ai.py {c['slug']} ai.py</code></p></div>
</section>

<section class="step" id="quiz">
  <h2>⑧ 확인 질문</h2>
  {quiz_html}
  <p><a class="playlink" href="worksheet/{c['slug']}.html">인쇄용 활동지 (질문 3개 · 실험 기록표 · AI 결과 확인표 · 교사용 답) →</a></p>
  {say([('doctor', c['close'])])}
</section>

{pager}

<section id="kg" aria-label="지식 색인">
  <h3>지식 색인</h3>
  <dl>{''.join(f'<dt>{E(a)}</dt><dd>{E(b)}</dd>' for a, b in c['kg'])}</dl>
  <p class="kicker">모든 장의 개념과 관계는 <a href="index.html#export">처음 페이지의 꾸러미</a>에서 받을 수 있습니다.</p>
</section>

<footer class="foot">글 · {AUTHOR} (<a href="https://adminmrobo.github.io/who_am_i/who_am_i.html">소개</a>) · (주)M-Robo 대표 · 그림: GPT 이미지 · 엔진 <a href="js/snake-core.js">snake-core.js</a></footer>
</main>
<script type="module">
import {{ initPage }} from './js/chapter.js';
import {{ mount }} from './js/anim/{c['slug']}.js';
initPage(); mount(document.getElementById('anim'));
</script>
</body>
</html>
"""


REPO = "adminmrobo/creature_math_08_snake"
TRY = {
 1: ["진폭 A를 0.05, 0.1, 0.2로", "파장 λ를 0.5, 1, 2로", "A = 0.2일 때 가장 가파른 각도 읽기"],
 2: ["진동수 f를 0으로", "f를 0.8에서 1.6으로", "'방향 거꾸로(+f·t)' 켜기"],
 3: ["최대 굽힘 A를 0.3, 0.9, 1.4로", "'y = A·sin으로 그리기' 켜고 몸 길이 비교", "마디 수를 4로"],
 4: ["조각 수를 2, 4, 16으로", "진폭을 0.3으로", "조각 수 1000에서 길이 읽기"],
 5: ["마찰 비 r을 1로", "r을 2, 10, 40으로", "최대 굽힘을 0으로(곧은 막대)"],
 6: ["최대 굽힘을 0.2, 1.0, 1.6으로", "r = 50에서 다시 꼭대기 찾기", "r = 2에서 다시 꼭대기 찾기"],
 7: ["트는 정도 k를 0으로", "k를 4, 한도를 4로", "먹이를 뱀 바로 뒤에 놓기"],
}

def notebook(c):
    code = open(os.path.join(ROOT, "python", c["py"]), encoding="utf-8").read().rstrip() + "\nplt.show()\n"
    font = ("# Colab에서 한글 글꼴 준비 (다른 곳에서는 건너뜀)\ntry:\n    import google.colab  # noqa: F401\n    import subprocess\n"
            "    subprocess.run('apt-get -qq install -y fonts-nanum > /dev/null', shell=True)\n"
            "    import matplotlib.font_manager as fm\n    fm.fontManager.addfont('/usr/share/fonts/truetype/nanum/NanumGothic.ttf')\nexcept ImportError:\n    pass\n")
    md = (f"# {c['num']}장 {c['title']}\n\n{SERIES} · 글 안상선 ((주)M-Robo 대표)\n\n"
          f"- 해설: {SITE}{c['slug']}.html\n- 이 노트북은 저장소의 `python/{c['py']}`와 같은 코드입니다. 위에서부터 차례로 실행하세요.\n- 그래프의 제목·축·범례는 한글 글꼴 없이도 보이도록 영어로 되어 있습니다.\n")
    md2 = ("## AI가 만든 코드 확인하기\n\n장 페이지 ⑦의 프롬프트로 AI가 만든 코드를 `ai.py`로 저장한 뒤, 저장소의 `python/check_ai.py`로 기준값과 맞는지 볼 수 있습니다.\n\n"
           f"```\npython check_ai.py ch0{c['num']} ai.py\n```")
    ids = iter(f"c{c['num']}-{k}" for k in range(10))
    cell = lambda t, src: {"cell_type": t, "id": next(ids), "metadata": {}, "source": src.splitlines(True), **({"outputs": [], "execution_count": None} if t == "code" else {})}
    return {"nbformat": 4, "nbformat_minor": 5, "metadata": {"kernelspec": {"name": "python3", "display_name": "Python 3"}, "language_info": {"name": "python"}},
            "cells": [cell("markdown", md), cell("code", code), cell("markdown", md2)]}

def worksheet(c):
    qs = [c["quiz"]] + MORE_QUIZ.get(c["num"], [])
    qhtml = "".join(f'<li><p>{E(q["q"])}</p><ol type="a">' + "".join(f"<li>{E(t)}</li>" for t, _ in q["opts"]) + '</ol><p class="blank">내 답과 이유: </p></li>' for q in qs)
    rows = "".join(f"<tr><td>{E(t)}</td><td></td><td></td></tr>" for t in TRY[c["num"]])
    ans = "".join(f'<li>{E(next(t for t, ok in q["opts"] if ok))} — {E(q["right"])}</li>' for q in qs)
    m = c["math"]
    return f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>활동지 {c['num']}장 · {SERIES}</title><link rel="icon" href="../img/favicon.svg">
<style>
 body {{ font-family:'Pretendard','Noto Sans KR','Malgun Gothic',sans-serif; color:#1b2430; max-width:760px; margin:24px auto; padding:0 18px; line-height:1.7; }}
 h1 {{ font-size:22px; margin:0 0 4px; }} h2 {{ font-size:16px; margin:22px 0 8px; border-bottom:1px solid #d7dee6; padding-bottom:4px; }}
 .meta {{ color:#5b6878; font-size:13px; }} .name {{ display:flex; gap:24px; margin:12px 0; font-size:14px; }} .name span {{ flex:1; border-bottom:1px solid #9aa8b6; }}
 table {{ width:100%; border-collapse:collapse; font-size:14px; }} td, th {{ border:1px solid #c9d3dd; padding:8px; vertical-align:top; height:34px; }} th {{ background:#f3f6f9; text-align:left; }}
 .blank {{ border-bottom:1px dashed #9aa8b6; min-height:44px; color:#5b6878; font-size:13px; }} .formula {{ font-family:ui-monospace,monospace; background:#fffaf2; border:1px dashed #e7cfa6; padding:8px 10px; border-radius:6px; }}
 .no-print {{ margin:10px 0; }} .teacher {{ break-before:page; page-break-before:always; }}
 @media print {{ .no-print {{ display:none; }} body {{ margin:0 auto; }} }}
</style></head><body>
<div class="no-print"><button onclick="print()">인쇄하기</button> · <a href="../{c['slug']}.html">{c['num']}장 해설로</a></div>
<div class="meta">{SERIES} · 활동지</div>
<h1>{c['num']}장 {E(c['title'])}</h1>
<div class="name"><span>이름: </span><span>날짜: </span></div>
<p><b>오늘의 목표</b> — {E(c['three'][0])}</p>
<h2>1. 식을 말로 풀기</h2>
<div class="formula">{E(m['formula']).replace(chr(10), '<br>')}</div>
<p class="blank">이 식이 하는 일을 한 문장으로: </p>
<h2>2. 실험 기록 (해설 페이지 ④ 또는 놀이터에서)</h2>
<table><tr><th style="width:34%">바꾼 것</th><th>보인 것</th><th style="width:30%">왜 그럴까?</th></tr>{rows}</table>
<h2>3. 확인 질문</h2><ol>{qhtml}</ol>
<h2>4. AI 결과 확인 (해설 페이지 ⑦의 프롬프트)</h2>
<table><tr><th style="width:30%">쓴 AI와 날짜</th><th>기준값 일치 (check_ai.py)</th><th>빼먹은 것·틀린 것</th></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr></table>
<div class="teacher"><h2>교사용 답</h2><ol>{ans}</ol><p class="meta">숫자는 저장소의 python/{c['py']} 실행 결과와 같습니다. 글 · 안상선 ((주)M-Robo 대표)</p></div>
</body></html>"""

def ontology():
    nodes, edges = [], []
    for c in CHAPTERS:
        cid = f"ch{c['num']:02d}"
        nodes.append({"id": cid, "type": "Chapter", "label": f"{c['num']}장 {c['title']}", "url": SITE + c["slug"] + ".html"})
        for k, d in c["kg"]:
            nodes.append({"id": k, "type": "Concept", "label": k, "definition": d})
            edges.append({"from": cid, "to": k, "rel": "teaches"})
        if c["num"] > 1: edges.append({"from": f"ch{c['num']-1:02d}", "to": cid, "rel": "leadsTo"})
    edges += [{"from": "사인 함수", "to": "진행파", "rel": "movesAs"}, {"from": "진행파", "to": "서펜노이드 곡선", "rel": "drives"},
              {"from": "삼각비", "to": "서펜노이드 곡선", "rel": "builds"}, {"from": "피타고라스 정리", "to": "곡선의 길이", "rel": "measures"},
              {"from": "이방성 마찰", "to": "힘의 평형", "rel": "solvedBy"}, {"from": "이방성 마찰", "to": "최댓값", "rel": "tradesOffIn"},
              {"from": "곡률", "to": "호의 길이", "rel": "definedBy"}, {"from": "비례 제어", "to": "곡률", "rel": "sets"}]
    seen, uniq = set(), []
    for n in nodes:
        if n["id"] not in seen: seen.add(n["id"]); uniq.append(n)
    return {"series": SERIES + " (creature_math_08_snake)", "author": AUTHOR, "url": SITE, "language": "ko",
            "nodes": uniq, "edges": edges,
            "related": [{"title": t, "url": u, "note": d} for k in sorted(REFS) for t, u, d, sh in REFS[k]] + [{"title": "Article & Study", "url": "https://ahnboat.xyz/articlestudy/", "note": "연구실 글 모음"}],
            "bibliography": [
                {"title": "The mechanism of locomotion in snakes", "note": "Gray, J. (1946), Journal of Experimental Biology 23, 101–120 — S자 운동의 고전"},
                {"title": "The mechanics of slithering locomotion", "note": "Hu, D. L., Nirody, J., Scott, T., Shelley, M. J. (2009), PNAS 106(25), 10081–10085 — 비늘의 방향별 마찰"},
                {"title": "Biologically Inspired Robots: Snake-like Locomotors and Manipulators", "note": "Hirose, S. (1993), Oxford University Press — 서펜노이드 곡선, 뱀 로봇"},
                {"title": "The propulsion of sea-urchin spermatozoa", "note": "Gray, J. & Hancock, G. J. (1955), Journal of Experimental Biology 32 — 저항력 이론"},
                {"title": "Three.js UnrealBloomPass", "note": "빛 번짐 구현, MIT License"}]}

if __name__ == "__main__":
    for c in CHAPTERS:
        with open(os.path.join(ROOT, c["slug"] + ".html"), "w", encoding="utf-8") as f: f.write(page(c))
        print("wrote", c["slug"] + ".html")
    os.makedirs(os.path.join(ROOT, "python", "notebooks"), exist_ok=True); os.makedirs(os.path.join(ROOT, "worksheet"), exist_ok=True)
    for c in CHAPTERS:
        nb = c["py"].replace(".py", ".ipynb")
        with open(os.path.join(ROOT, "python", "notebooks", nb), "w", encoding="utf-8") as f: json.dump(notebook(c), f, ensure_ascii=False, indent=1)
        with open(os.path.join(ROOT, "worksheet", c["slug"] + ".html"), "w", encoding="utf-8") as f: f.write(worksheet(c))
    print("wrote notebooks, worksheets")
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    with open(os.path.join(ROOT, "data", "ontology.json"), "w", encoding="utf-8") as f: json.dump(ontology(), f, ensure_ascii=False, indent=1)
    print("wrote data/ontology.json")


# ── 첫 화면 (index.html) ─────────────────────────────────────────────
def exists(p): return os.path.exists(os.path.join(ROOT, p))

def index_page():
    head = open(os.path.join(ROOT, "build", "index_head.html"), encoding="utf-8").read()
    cover = ("img/cover_snake.webp", "연구실 식구 치비 표지: 하얀 연구실 바닥에 뱀 봇이 S자로 기어가고, 그 뒤로 물결 자국이 남는다. 하루는 손뼉을 치고, 시아는 줄자로 몸을 재고, 모아는 먹이를 내밀고, 박사가 가리키고, 주판봇은 각도를 세고, 초파리는 뱀 봇의 꼬리 끝에 매달려 흔들린다") \
        if exists("img/cover_snake.webp") else PREVIEWS["pit"]
    toc = toc_cards()
    ws = " · ".join(f'<a href="worksheet/{c["slug"]}.html">{c["num"]}장</a>' for c in CHAPTERS)
    kg = "\n".join(f'<dt>{E(a)}</dt><dd>{E(b)} <a href="{c["slug"]}.html">({c["num"]}장)</a></dd>' for c in CHAPTERS for a, b in c["kg"])
    gallery = [("sia", "1·2장 사인파와 진행파", "시아가 바닥에 엎드려 보니 S자 물결은 꼬리 쪽으로 흘러가고, 뱀 봇은 그 반대인 앞으로 미끄러집니다."),
               ("moa", "3·4장 각도 더하기와 곡선의 길이", "모아가 굽은 몸을 따라 줄자를 대 봅니다. 몸 길이는 그대로인데 머리~꼬리 곧은 거리는 더 짧습니다."),
               ("haru", "5·6장 마찰 비대칭과 가장 빠른 굽힘", "얼음판(옆 마찰 = 앞 마찰)에서는 제자리 꿈틀, 홈 매트(옆 마찰이 훨씬 큼)에서는 쭉 나아갑니다."),
               ("turn", "7장 곡률로 방향 틀기", "먹이가 옆에 있으면 몸 전체를 한쪽으로 살짝 말아 원호를 따라 돕니다. 곡률 = 1 ÷ 반지름.")]
    gal = ""
    if all(exists(SCENES[k][0]) for k, _, _ in gallery):
        gal = '<h2>뱀 봇 개발 및 테스트 과정</h2>\n  <div class="cast">' + "".join(
            f'<figure><img src="{SCENES[k][0]}" alt="{E(SCENES[k][1])}" loading="lazy"><figcaption><b>{E(t)}</b> — {E(d)}</figcaption></figure>' for k, t, d in gallery) + "</div>"
    vid = ""
    if exists("video/snake_build.mp4"):
        vid += """<h2>영상 — 코드 한 줄마다 완성되는 뱀 (40초)</h2>
  <video src="video/snake_build.mp4" poster="video/poster.webp" controls playsinline preload="none" style="width:100%;max-width:400px;display:block;margin:0 auto;border-radius:14px;border:1px solid var(--line)" aria-label="코드가 한 줄씩 늘어날 때마다 뱀이 사인파 몸, 흐르는 물결, 마디 잇기, 마찰로 기어가기, 먹이 쪽으로 돌기 순서로 완성되는 40초 영상"></video>
  <p style="font-size:13px;color:var(--sub);text-align:center">화면 아래 코드는 장별 요약 코드입니다. 실제 계산은 <a href="js/snake-core.js">snake-core.js</a>와 장마다 실린 파이썬 코드에 있습니다. 영상은 <a href="video/render.html">video/render.html</a>로 한 장면씩 그렸습니다.</p>"""
    if exists("video/ng_fruitfly.mp4") and exists("video/cinematic_16x9.mp4"):
        vid += """
  <h2>영상 모음</h2>
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px">
    <figure style="margin:0"><video src="video/ng_fruitfly.mp4" controls playsinline preload="none" style="width:100%;border-radius:12px;border:1px solid var(--line)" aria-label="초파리의 NG 모음 30초: 2π 빠뜨리기, 물결 거꾸로, 마찰 같게, 반지름 거꾸로, 그리고 고친 모습"></video><figcaption style="font-size:13px;color:var(--sub)"><b>초파리의 NG 모음</b> (30초) — AI가 자주 빠뜨리는 한 줄과 고친 모습</figcaption></figure>
    <figure style="margin:0;grid-column:span 2"><video src="video/cinematic_16x9.mp4" controls playsinline preload="none" style="width:100%;border-radius:12px;border:1px solid var(--line)" aria-label="가로 30초 시네마틱: 숫자와 자모로 만든 뱀 여덟 마리가 먹이를 찾아 S자로 기어가는 모습"></video><figcaption style="font-size:13px;color:var(--sub)"><b>가로 시네마틱</b> (16:9, 30초) — 뱀 여덟 마리의 마당</figcaption></figure>
  </div>"""
    if exists("video/shorts/short_ch1.mp4"):
        vid += '\n  <p style="font-size:14px;margin-top:12px">장별 15초 쇼츠: ' + " · ".join(f'<a href="video/shorts/short_ch{k}.mp4">{k}장</a>' for k in range(1, 8)) + ' (각 장 페이지 실험 아래에도 있습니다)</p>'
    seen = {}
    for k in sorted(REFS):
        for t, u, d, sh in REFS[k]:
            if u in seen: seen[u][0].append(k)
            else: seen[u] = [[k], t, d]
    if 'hello_space_lab/03_polar' in str(seen):
        for u in seen:
            if 'hello_space_lab/03_polar' in u: seen[u][2] = '각도와 사인·코사인으로 점 찍기, 호의 길이 = 반지름 × 각도, 라디안'
    refs = "".join(f'<tr><td>{"·".join(map(str, ks))}장</td><td><a href="{u}">{E(t)}</a></td><td>{E(d)}</td></tr>' for u, (ks, t, d) in sorted(seen.items(), key=lambda x: x[1][0][0]))
    refs_sec = f'''<h2 id="more">참고 학습 — 함께 읽으면 좋은 글</h2>
  <p style="font-size:14px;color:var(--sub);margin:0 0 8px">같은 연구실의 다른 해설 가운데, 이 편의 장과 이어지는 글을 골랐습니다(목록 기준 2026-12-19).</p>
  <table>
    <tr><th>장</th><th>글</th><th>이어지는 점</th></tr>{refs}
  </table>
  <p style="font-size:14px;margin-top:4px"><b>더 보기</b>: <a href="https://adminmrobo.github.io/">adminmrobo.github.io 전체 해설</a> · <a href="https://ahnboat.xyz/articlestudy/">ahnboat.xyz 글 모음 (Article &amp; Study)</a></p>'''
    return head + f"""</style>
</head>
<body>
<main>
  <div class="tag">creature_math_08 · 뱀 · 생물 수학 시리즈 8편</div>
  <h1>{SERIES}</h1>
  <p class="by">글 · 안상선 ((주)M-Robo 대표)</p>

  <a class="hero" href="playground.html"><img src="{cover[0]}" alt="{E(cover[1])}"></a>

  <div class="cta">
    <a class="main" href="playground.html">3D 놀이터 열기</a>
    <a class="sub" href="playground.html?n=8">뱀 8마리 마당으로 열기</a>
    <a class="sub" href="https://github.com/{REPO}">저장소 보기</a>
  </div>

  <p>이 뱀은 비늘이 숫자 0~9, 등 무늬가 한글 자음, 눈이 모음으로 되어 있습니다. 몸을 S자로 흔들면 그 물결이 꼬리 쪽으로 흘러가고, 비늘이 옆으로 잘 미끄러지지 않는 덕분에 몸은 앞으로 나아갑니다. 먹이가 옆에 있으면 몸을 살짝 한쪽으로 말아 방향을 틉니다. 이 모두가 몇 줄의 수학으로 계산됩니다. 놀이터에서 값을 바꾸면 그 수학이 움직임을 어떻게 바꾸는지 바로 볼 수 있습니다.</p>

  <div class="three" style="border:1px solid var(--line);background:#f6f8fb;border-radius:14px;padding:18px 20px;margin:20px 0">
    <h3 style="margin:0 0 8px;font-size:15px">처음 오신 분께 — 이 연구실을 3줄로</h3>
    <ol style="margin:0;padding-left:20px">
      <li><b>무엇을:</b> 숫자와 한글 자모로 만든 뱀이 S자로 기어가는 원리를 일곱 장으로 나눠 봅니다.</li>
      <li><b>왜 중요한가:</b> 사인파, 진행파, 삼각비와 벡터 더하기, 곡선의 길이, 방향마다 다른 마찰, 최댓값 찾기, 곡률 — 물리와 로봇 공학의 기본 도구가 모두 들어 있습니다.</li>
      <li><b>현장에서는:</b> 뱀 로봇(재난 구조·배관 점검), 로봇 팔 계산, 소리·전파, 도로 설계, 자율주행 경로 따라가기에서 같은 계산을 씁니다.</li>
    </ol>
    <p style="font-size:13px;color:var(--sub);margin:8px 0 0">코드와 수식을 몰라도 됩니다. 장마다 그림 → 움직이는 실험 → 숫자 한 번 → 파이썬 코드(접기) → 그 코드를 만드는 프롬프트 순서로 갑니다.</p>
  </div>

  <h2 id="toc">목차 — 뱀 속 수학 일곱 가지</h2>
  <p class="toc-lead">그림 한 장으로 미리 보는 일곱 장입니다. 카드를 누르면 그 장으로 갑니다. 큰 얼굴은 그 장에서 박사와 함께 묻고 답하는 조수입니다.</p>
  <div class="toc-grid">
    {toc}
    <a class="more" href="practice/"><img src="img/preview_pit.webp" alt="" loading="lazy"><b>마지막 장 · 실전 연습장</b><span>뱀 로봇 구조대 · 애니메이션 스튜디오 · 물류 창고 길 찾기에서 일곱 가지를 섞어 푸는 미션 9개</span></a>
    <a class="more" href="playground.html"><img src="img/preview_one.webp" alt="" loading="lazy"><b>3D 놀이터</b><span>일곱 가지를 한꺼번에 바꿔 보기</span></a>
  </div>
  <div class="toc-more">
    <div class="more"><b>수업 자료</b><span>인쇄용 활동지 {ws} · <a href="https://github.com/{REPO}/tree/main/python/notebooks">Colab 노트북</a> · <a href="python/check_ai.py">AI 코드 검사기</a></span></div>
  </div>
  {vid}

  {gal}

  <h2>연구실 식구</h2>
  <div class="crew">
    <div><img src="img/cast/doctor.png" alt="박사: 안경을 쓴 흰 가운의 연구실 책임자" width="96" height="96"><b>박사</b><span>연구실 책임자이자 친절한 선생님. 장마다 질문으로 문을 엽니다.</span></div>
    <div><img src="img/cast/jupanbot.png" alt="주판봇: 모니터 얼굴에 주판 몸을 가진 로봇" width="96" height="96"><b>주판봇</b><span>계산은 빠르지만 성급하게 확신합니다. 'AI가 낸 결과'를 맡습니다.</span></div>
    <div><img src="img/cast/fruitfly.png" alt="초파리: 빨간 눈의 픽셀 초파리" width="96" height="96"><b>초파리</b><span>의심이 많습니다. "이걸 눌러 봐"로 실험을 망가뜨려 원리를 드러냅니다.</span></div>
    <div><img src="img/cast/haru.png" alt="하루: 분홍 머리 조수" width="96" height="96"><b>하루</b><span>조수. 실험을 먼저 돌려 보고 숫자를 보고합니다.</span></div>
    <div><img src="img/cast/sia.png" alt="시아: 검은 긴 머리 조수" width="96" height="96"><b>시아</b><span>조수. 수식이 낯선 분 대신 '왜'를 묻습니다.</span></div>
    <div><img src="img/cast/moa.png" alt="모아: 밝은 갈색 머리 조수" width="96" height="96"><b>모아</b><span>조수. 일상의 예로 바꿔 말해 줍니다.</span></div>
  </div>

  <h2>실제 놀이터 화면</h2>
  <div class="cast">
    <figure><a href="playground.html"><img src="img/preview_zoom.webp" alt="{E(PREVIEWS['zoom'][1])}" loading="lazy"></a><figcaption><b>가까이 보기</b> — 비늘은 숫자, 등 무늬는 자음, 눈은 모음입니다.</figcaption></figure>
    <figure><a href="playground.html?ratio=1"><img src="img/preview_ice.webp" alt="{E(PREVIEWS['ice'][1])}" loading="lazy"></a><figcaption><b>얼음판 (마찰 비 1)</b> — 흔들어도 제자리입니다. 5장.</figcaption></figure>
  </div>

  {refs_sec}

  <section id="kg" style="margin-top:36px">
    <h2>지식 색인</h2>
    <dl style="display:grid;grid-template-columns:max-content 1fr;gap:4px 14px;font-size:14px">{kg}</dl>
  </section>
  <section id="export" style="margin-top:28px">
    <h2>꾸러미 (온톨로지·서지)</h2>
    <p style="font-size:14px">장·개념·관계(사인 함수 → 진행파, 삼각비 → 서펜노이드 곡선, 이방성 마찰 → 힘의 평형, 곡률 → 호의 길이 등)와 참고 문헌, 함께 읽을 연구실 글을 JSON 하나로 묶었습니다. <a href="data/ontology.json" download>ontology.json 받기</a></p>
  </section>

  <p style="font-size:14px;margin-top:28px">생물 수학 시리즈: <a href="https://adminmrobo.github.io/creature_math_01_jellyfish/">1편 해파리</a> · <a href="https://adminmrobo.github.io/creature_math_02_slime/">2편 슬라임</a> · <a href="https://adminmrobo.github.io/creature_math_03_amoeba/">3편 아메바</a> · <a href="https://github.com/adminmrobo/creature_math_04_virus">4편 바이러스</a> · <a href="https://github.com/adminmrobo/creature_math_05_firefly">5편 반딧불이</a> · <a href="https://github.com/adminmrobo/creature_math_06_ant">6편 개미</a> · <a href="https://github.com/adminmrobo/creature_math_07_starling">7편 찌르레기</a> · 8편 뱀 · <a href="https://github.com/adminmrobo/creature_math_09_octopus">9편 문어</a></p>

  <footer>
    글 · 안상선 (<a href="https://adminmrobo.github.io/who_am_i/who_am_i.html">소개</a>) · (주)M-Robo 대표<br>
    creature_math_08_snake · 엔진 <a href="js/snake-core.js">snake-core.js</a> · 그리기 Three.js (MIT)
  </footer>
</main>
</body>
</html>
"""

if __name__ == "__main__":
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f: f.write(index_page())
    import blueprint; blueprint.inject(ROOT)   # 첫 화면 설계도 + 부품별 수학 원리 카드(build/blueprint_conf.py)
    print("wrote index.html")
