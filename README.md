**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# creature_math_08_snake · 뱀 수학 연구실

> 숫자와 한글 자모로 만든 뱀이 몸을 S자로 굽히고, 그 물결을 꼬리 쪽으로 흘려보내며 앞으로 미끄러집니다. 사인파, 진행파, 곡선의 길이, 마찰의 비대칭, 곡률이 코드 한 줄마다 어떻게 들어 있는지 값을 바꿔 보며 확인하는 연구실 콘텐츠입니다.

글 · 안상선 ((주)M-Robo 대표) · Ahn Sangsun

생물 수학 시리즈 8편 · 1편 [해파리](https://github.com/adminmrobo/creature_math_01_jellyfish) · 3편 [아메바](https://github.com/adminmrobo/creature_math_03_amoeba)

웹에서 보기: https://adminmrobo.github.io/creature_math_08_snake/

![마당의 뱀 여덟 마리](img/preview_pit.webp)

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/creature_math_08_snake/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/creature_math_08_snake/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/creature_math_08_snake/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/creature_math_08_snake/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/creature_math_08_snake/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/creature_math_08_snake/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/creature_math_08_snake/index.vi.html) |
<!-- /i18n:langtable -->

## 들어 있는 것

| 파일 | 하는 일 |
|---|---|
| `index.html` | 첫 화면 — 표지, 3줄 소개, 그림 카드 목차, 참고 학습 링크, 영상 모음, 지식 색인 |
| `playground.html` | 3D 놀이터 — 굽힘 크기·물결 수·빠르기·마찰 비·방향 틀기 값을 바꿔 보기. 1·3·8마리, 속도 그래프 |
| `js/snake-core.js` | 뱀 엔진 — 계산만 담당 (해설 페이지·연습장·영상이 같은 식을 씀) |
| `js/snake-render.js` | Three.js로 점마다 글자를 찍고 빛 번짐을 입힘 |
| `js/vendor/three/` | Three.js r187 (MIT) — 인터넷 연결 없이도 열리도록 함께 넣음 |

비늘은 숫자 0~9, 등 무늬는 자음, 눈은 모음으로 되어 있습니다. 몸 색은 굽은 방향(바깥 분홍, 안쪽 하늘색)을 보여 줍니다.

![가까이 보기](img/preview_zoom.webp)

## 뱀 속 수학 (해설 페이지의 7개 장)

| 장 | 엔진 속 이름 | 하는 일 | 수학 |
|---|---|---|---|
| 1 | `sineY`, `maxSlope` | 몸의 모양 y = A·sin(2πx/λ), 가장 가파른 기울기 2πA/λ | 사인파, 진폭·파장 |
| 2 | `phaseAt`, `waveSpeed` | sin(2π(x/λ − f·t)) — 물결이 속도 c = f·λ로 꼬리 쪽으로 흐름 | 진행파, 위상 |
| 3 | `bodyShape` | 마디마다 각도 θ를 정하고 (cos θ, sin θ)를 더해 몸을 그림 → 길이가 변하지 않음 | 각도와 벡터 합 |
| 4 | `curveLength` | 짧은 직선 조각 √(Δx² + Δy²)을 더해 굽은 몸의 길이 | 곡선의 길이, 피타고라스 |
| 5 | `solveMotion`, `efficiency45` | 앞뒤보다 옆으로 r배 미끄러지기 어려움 → 힘·돌림힘 0인 속도를 3×3 연립방정식으로 풂 (r = 1이면 제자리) | 마찰 비대칭, 연립방정식 |
| 6 | `speedRatio`, `bestAngle` | v(θ) = cos θ (r − 1) sin²θ ÷ (cos²θ + r sin²θ), r = 10이면 35.3°에서 최대 | 최댓값 찾기 |
| 7 | `turnRadius`, `Snake.step` | 몸에 한쪽 굽힘 b를 더하면 반지름 1/b인 원을 따라 돎, 먹이 방향 오차로 b를 정함 | 곡률, 되먹임 제어 |

## 직접 열어 보기

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/ 또는 /playground.html
```

주소 뒤에 `?n=8`을 붙이면 여덟 마리로 시작합니다. `?ratio=1`(얼음판), `?amp=1.0&ratio=10`처럼 값을 미리 정할 수도 있습니다.

## 구성

1. ✅ 엔진 + 3D 놀이터 (`playground.html`)
2. ✅ 해설 7개 장 (`ch01.html` ~ `ch07.html`) — 상황 대화, 조수 수식, 다이어그램, 실험 애니메이션, 일상·한계, 파이썬 코드(`python/`), 코드를 만드는 프롬프트와 AI 판단 코너, 확인 질문 3개, 15초 쇼츠, 참고 학습 링크
3. ✅ 실전 연습장 (`practice/`) — 뱀 로봇 구조대 · 애니메이션 스튜디오 · 물류 창고 길 찾기, 미션 9개
4. ✅ 영상
   - `video/snake_build.mp4` — 40초 세로, 코드 한 줄마다 완성되는 뱀 (`video/render.html`)
   - `video/shorts/short_ch1~7.mp4` — 장별 15초 쇼츠 (`video/short.html?ch=N`)
   - `video/ng_fruitfly.mp4` — 초파리의 NG 모음 30초 (`video/short.html?ng=1`): 물결 방향 거꾸로, y만 바꾸기, 마찰 비 1, 너무 센 방향 틀기
   - `video/cinematic_16x9.mp4` — 가로 30초 시네마틱, 뱀 여덟 마리 (`video/cinematic.html`)
5. ✅ 수업 자료
   - `worksheet/ch01~07.html` — 인쇄용 활동지(질문 3개, 실험 기록표, AI 결과 확인표, 교사용 답)
   - `python/notebooks/*.ipynb` — Colab에서 설치 없이 실행 (장 페이지 ⑥의 링크)
   - `python/check_ai.py` — 프롬프트로 AI가 만든 코드를 실행해 기준값과 대조: `python check_ai.py ch05 ai.py`
6. ✅ 지식 색인·꾸러미 `data/ontology.json`(서지 포함), 페이지 빌드 `python3 build/build.py`

## 그림

`img/`의 표지와 장면 그림 4장("뱀 봇 개발 및 테스트 과정")은 치비 스타일 GPT 이미지 생성으로 만들었습니다(요청 목록 `img/jobs/gpt_jobs_r1.jsonl`, 뱀 봇 설정 시트 `img/refs/ref_snakebot_sheet.webp`). 연구실 공통 수위 기준을 따랐습니다.

![연구실 식구 표지](img/cover_snake.webp)

![얼음판과 홈 매트 위의 뱀 봇](img/scene_03_haru_friction.webp)

## 참고

- Gray, J. (1946). The mechanism of locomotion in snakes. *Journal of Experimental Biology*, 23, 101–120.
- Gray, J., & Hancock, G. J. (1955). The propulsion of sea-urchin spermatozoa. *Journal of Experimental Biology*, 32. — 저항력 이론
- Hirose, S. (1993). *Biologically Inspired Robots: Snake-like Locomotors and Manipulators*. Oxford University Press. — 서펜노이드 곡선
- Hu, D. L., Nirody, J., Scott, T., & Shelley, M. J. (2009). The mechanics of slithering locomotion. *PNAS*, 106(25), 10081–10085.
- three.js — https://threejs.org (MIT)

---

<a id="en"></a>

# creature_math_08_snake · Snake Math Lab

> A snake made of numbers and Korean jamo bends its body into an S-shape and sends that wave toward the tail, sliding forward. It's a lab-style piece where you change values and see how sine waves, traveling waves, curve length, friction asymmetry, and curvature each live inside every line of code.

Text · Ahn Sangsun (CEO, M-Robo Inc.) · Ahn Sangsun

Biology math series, part 8 · Part 1 [Jellyfish](https://github.com/adminmrobo/creature_math_01_jellyfish) · Part 3 [Amoeba](https://github.com/adminmrobo/creature_math_03_amoeba)

View on the web: https://adminmrobo.github.io/creature_math_08_snake/index.en.html

![Eight snakes in the yard](img/preview_pit.webp)

## Languages

This series is available in the original Korean and six translated editions.

- How to choose: pick from the 🌐 language selector in the top menu, or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: on your first visit to the Korean page, if your browser language is a supported one, it moves you to that language edition. If you open a translated address, it opens as is.
- Add `?lang=en` (or similar) to the end of the address to open directly in that language.
- Translated files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Languages | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/creature_math_08_snake/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/creature_math_08_snake/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/creature_math_08_snake/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/creature_math_08_snake/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/creature_math_08_snake/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/creature_math_08_snake/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/creature_math_08_snake/index.vi.html) |
<!-- /i18n:langtable -->

## What's inside

| Files | What it does |
|---|---|
| `index.html` | Front page — cover, three-line intro, picture-card table of contents, reference links, video collection, knowledge index |
| `playground.html` | 3D playground — change bend size, number of waves, speed, friction ratio, and turn amount. 1, 3, or 8 snakes, speed graph |
| `js/snake-core.js` | Snake engine — handles only calculation (explanation pages, practice pages, and videos all use the same formulas) |
| `js/snake-render.js` | Draws letters point by point with Three.js and adds a glow |
| `js/vendor/three/` | Three.js r187 (MIT) — bundled so it opens even without an internet connection |

Scales are digits 0–9, back patterns are consonants, eyes are vowels. The body color shows the bend direction (outer pink, inner sky blue).

![Close-up view](img/preview_zoom.webp)

## Math inside the snake (the seven chapters of the explanation pages)

| Chapter | Name in the engine | What it does | Math |
|---|---|---|---|
| 1 | `sineY`, `maxSlope` | Body shape y = A·sin(2πx/λ), steepest slope 2πA/λ | Sine wave, amplitude and wavelength |
| 2 | `phaseAt`, `waveSpeed` | sin(2π(x/λ − f·t)) — the wave flows toward the tail at speed c = f·λ | Traveling wave, phase |
| 3 | `bodyShape` | Set an angle θ for each segment and add (cos θ, sin θ) to draw the body → length stays the same | Angles and vector sums |
| 4 | `curveLength` | Add up short straight pieces √(Δx² + Δy²) to get the length of a bent body | Curve length, Pythagoras |
| 5 | `solveMotion`, `efficiency45` | Sideways sliding is r times harder than front-to-back → solve the zero-force, zero-torque velocity as a 3×3 system (r = 1 means it stays put) | Friction asymmetry, system of equations |
| 6 | `speedRatio`, `bestAngle` | v(θ) = cos θ (r − 1) sin²θ ÷ (cos²θ + r sin²θ), peaks at 35.3° when r = 10 | Finding a maximum |
| 7 | `turnRadius`, `Snake.step` | Adding one-sided bend b to the body makes it follow a circle of radius 1/b; b is set by the error in the direction to the prey | Curvature, feedback control |

## Open it yourself

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/ 또는 /playground.html
```

Add `?n=8` to the address to start with eight snakes. You can also preset values like `?ratio=1` (ice rink) or `?amp=1.0&ratio=10`.

## Contents

1. ✅ Engine + 3D playground (`playground.html`)
2. ✅ Seven explanation chapters (`ch01.html` ~ `ch07.html`) — situation dialogue, assistant formulas, diagrams, experiment animations, everyday life and limits, Python code (`python/`), prompts for writing code and an AI judgment corner, three check questions, 15-second shorts, reference links
3. ✅ Practice workshop (`practice/`) — snake-robot rescue team · animation studio · warehouse path-finding, 9 missions
4. ✅ Videos
   - `video/snake_build.mp4` — 40-second vertical, a snake that gets built one line of code at a time (`video/render.html`)
   - `video/shorts/short_ch1~7.mp4` — 15-second shorts per chapter (`video/short.html?ch=N`)
   - `video/ng_fruitfly.mp4` — 30-second fruit fly NG reel (`video/short.html?ng=1`): wave direction reversed, changing only y, friction ratio 1, turning too sharply
   - `video/cinematic_16x9.mp4` — 30-second landscape cinematic, eight snakes (`video/cinematic.html`)
5. ✅ Course materials
   - `worksheet/ch01~07.html` — printable worksheets (3 questions, experiment log, AI output check sheet, teacher answers)
   - `python/notebooks/*.ipynb` — runs in Colab with no install (links on the chapter page, step ⑥)
   - `python/check_ai.py` — runs code the AI wrote from a prompt and checks it against reference values: `python check_ai.py ch05 ai.py`
6. ✅ Knowledge index and bundle `data/ontology.json` (including bibliography); page build `python3 build/build.py`

## Figure

The cover and four scene images in `img/` ("Developing and testing the snake bot") were made with chibi-style GPT image generation (request list `img/jobs/gpt_jobs_r1.jsonl`, snake bot reference sheet `img/refs/ref_snakebot_sheet.webp`). The lab-wide content rating standard was followed.

![Lab family cover](img/cover_snake.webp)

![Snake bot on an ice rink and grooved mat](img/scene_03_haru_friction.webp)

## References

- Gray, J. (1946). The mechanism of locomotion in snakes. *Journal of Experimental Biology*, 23, 101–120.
- Gray, J., & Hancock, G. J. (1955). The propulsion of sea-urchin spermatozoa. *Journal of Experimental Biology*, 32. — resistive force theory
- Hirose, S. (1993). *Biologically Inspired Robots: Snake-like Locomotors and Manipulators*. Oxford University Press. — serpenoid curve
- Hu, D. L., Nirody, J., Scott, T., & Shelley, M. J. (2009). The mechanics of slithering locomotion. *PNAS*, 106(25), 10081–10085.
- three.js — https://threejs.org (MIT)

---

<a id="zh"></a>

# creature_math_08_snake · 蛇数学研究室

> 由数字和韩文字母拼成的蛇，将身体弯成 S形，并把波浪送向尾部，从而向前滑行。这是一个研究室内容，通过改变数值来确认正弦波、行波、曲线长度、摩擦不对称和曲率各自如何在每一行代码中体现。

文 · 安相善（(株)M-Robo 代表）· Ahn Sangsun

生物数学系列第8篇 · 第1篇 [水母](https://github.com/adminmrobo/creature_math_01_jellyfish) · 第3篇 [变形虫](https://github.com/adminmrobo/creature_math_03_amoeba)

网页访问：https://adminmrobo.github.io/creature_math_08_snake/index.zh.html

![院子里的八条蛇](img/preview_pit.webp)

## 语言

本系列提供韩文原版和 6 种外语版本。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩文页面时，若浏览器语言为受支持的语言，则会切换到对应语言版本。通过译文地址进入则直接打开。
- 在地址末尾加上 `?lang=en` 等可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/creature_math_08_snake/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/creature_math_08_snake/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/creature_math_08_snake/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/creature_math_08_snake/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/creature_math_08_snake/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/creature_math_08_snake/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/creature_math_08_snake/index.vi.html) |
<!-- /i18n:langtable -->

## 包含的内容

| 文件 | 作用 |
|---|---|
| `index.html` | 首页 — 封面、三行简介、图卡目录、参考学习链接、视频合集、知识索引 |
| `playground.html` | 3D 游乐场 — 调整弯曲大小、波数、速度、摩擦比、转向方向等数值。1·3·8 条蛇，速度图表 |
| `js/snake-core.js` | 蛇引擎 — 仅负责计算（讲解页面、练习场、视频使用同一公式） |
| `js/snake-render.js` | 用 Three.js 在每个点上绘制字符并加上发光效果 |
| `js/vendor/three/` | Three.js r187（MIT）— 为无网络环境也能打开而一并附带 |

鳞片由数字 0~9 组成，背纹为辅音，眼睛为元音。身体颜色显示弯曲方向（外侧粉色，内侧天蓝色）。

![近距离观看](img/preview_zoom.webp)

## 蛇身中的数学（讲解页面的 7 章）

| 章 | 引擎中的名称 | 作用 | 数学 |
|---|---|---|---|
| 1 | `sineY`, `maxSlope` | 身体形状 y = A·sin(2πx/λ)，最陡斜率 2πA/λ | 正弦波，振幅与波长 |
| 2 | `phaseAt`, `waveSpeed` | sin(2π(x/λ − f·t))— 波浪以速度 c = f·λ 流向尾部 | 行波，相位 |
| 3 | `bodyShape` | 设定每节角度 θ 并相加 (cos θ, sin θ) 来绘制身体 → 长度不变 | 角度与向量和 |
| 4 | `curveLength` | 将短直线段 √(Δx² + Δy²) 相加得到弯曲身体的长度 | 曲线长度，勾股定理 |
| 5 | `solveMotion`, `efficiency45` | 侧向滑动比前后困难 r 倍 → 通过 3×3 联立方程求力和力矩为零时的速度（r = 1 时原地不动） | 摩擦不对称，联立方程 |
| 6 | `speedRatio`, `bestAngle` | v(θ) = cos θ (r − 1) sin²θ ÷ (cos²θ + r sin²θ)，r = 10 时在 35.3° 处最大 | 求最大值 |
| 7 | `turnRadius`, `Snake.step` | 在身体上加一个单侧弯曲 b，则沿半径为 1/b 的圆前进；用猎物方向的误差来确定 b | 曲率，反馈控制 |

## 直接打开

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/ 또는 /playground.html
```

在地址后加上 `?n=8` 即可从八条蛇开始。也可以预先设定数值，如 `?ratio=1`（冰面），`?amp=1.0&ratio=10`。

## 构成

1. ✅ 引擎 + 3D 游乐场（`playground.html`）
2. ✅ 7 章讲解（`ch01.html` ~ `ch07.html`）— 情境对话、助手公式、图示、实验动画、日常与局限、Python 代码（`python/`）、编写代码的提示词与 AI 判断角落、3 个确认问题、15 秒短视频、参考学习链接
3. ✅ 实战练习场（`practice/`）— 蛇形机器人救援队 · 动画工作室 · 仓库路径寻找，共 9 个任务
4. ✅ 视频
   - `video/snake_build.mp4` — 40 秒竖屏，每行代码完成一部分的蛇（`video/render.html`）
   - `video/shorts/short_ch1~7.mp4` — 分章 15 秒短视频（`video/short.html?ch=N`）
   - `video/ng_fruitfly.mp4` — 果蝇 NG 合集 30 秒（`video/short.html?ng=1`）：波浪方向反转、只改 y、摩擦比 1、转向过猛
   - `video/cinematic_16x9.mp4` — 横版30秒电影短片，八条蛇 (`video/cinematic.html`)
5. ✅ 课程资料
   - `worksheet/ch01~07.html` — 可打印活动单（3个问题、实验记录表、AI结果核对表、教师答案）
   - `python/notebooks/*.ipynb` — 在 Colab 中无需安装即可运行（章节页⑥的链接）
   - `python/check_ai.py` — 运行 AI 根据提示写出的代码，并与基准值对照：`python check_ai.py ch05 ai.py`
6. ✅ 知识索引与数据包 `data/ontology.json`（含文献信息），页面构建 `python3 build/build.py`

## 图

`img/` 中的封面和 4 张场景图（“蛇形机器人的开发与测试过程”）是用 Q版风格的 GPT 图像生成制作的（请求列表 `img/jobs/gpt_jobs_r1.jsonl`，蛇形机器人设定图 `img/refs/ref_snakebot_sheet.webp`）。已遵守实验室统一的尺度标准。

![实验室成员封面](img/cover_snake.webp)

![冰面与凹槽垫上的蛇形机器人](img/scene_03_haru_friction.webp)

## 参考

- Gray, J. (1946). The mechanism of locomotion in snakes. *Journal of Experimental Biology*, 23, 101–120.
- Gray, J., & Hancock, G. J. (1955). The propulsion of sea-urchin spermatozoa. *Journal of Experimental Biology*, 32. — 阻力理论
- Hirose, S. (1993). *Biologically Inspired Robots: Snake-like Locomotors and Manipulators*. Oxford University Press. — 蛇形曲线
- Hu, D. L., Nirody, J., Scott, T., & Shelley, M. J. (2009). The mechanics of slithering locomotion. *PNAS*, 106(25), 10081–10085.
- three.js — https://threejs.org (MIT)

---

<a id="ja"></a>

# creature_math_08_snake · ヘビ数学研究室

> 数字と韓国語の字母で作ったヘビが、体をS字に曲げ、その波を尾の方へ流して前へ滑ります。正弦波、進行波、曲線の長さ、摩擦の非対称、曲率がコード1行ごとにどう入っているかを、値を変えながら確かめる研究室のコンテンツです。

文 · アン・サンソン（(株)M-Robo 代表） · Ahn Sangsun

生物数学シリーズ8編 · 1編 [クラゲ](https://github.com/adminmrobo/creature_math_01_jellyfish) · 3編 [アメーバ](https://github.com/adminmrobo/creature_math_03_amoeba)

ウェブで見る: https://adminmrobo.github.io/creature_math_08_snake/index.ja.html

![庭のヘビ8匹](img/preview_pit.webp)

## 言語

このシリーズは韓国語の原本と外国語版6つで見られます。

- 選び方：画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語ページに初めて入ったとき、ブラウザの言語が対応言語ならその言語版へ移ります。翻訳版のアドレスで入ればそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/creature_math_08_snake/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/creature_math_08_snake/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/creature_math_08_snake/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/creature_math_08_snake/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/creature_math_08_snake/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/creature_math_08_snake/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/creature_math_08_snake/index.vi.html) |
<!-- /i18n:langtable -->

## 含まれているもの

| ファイル | 役割 |
|---|---|
| `index.html` | 最初の画面 — 表紙、3行紹介、絵のカードの目次、参考学習リンク、動画集、知識索引 |
| `playground.html` | 3Dプレイグラウンド — 曲げの大きさ・波の数・速さ・摩擦比・向き転換の値を変えて試す。1・3・8匹、速度グラフ |
| `js/snake-core.js` | ヘビエンジン — 計算だけを担当（解説ページ・練習帳・動画が同じ式を使う） |
| `js/snake-render.js` | Three.jsで点ごとに文字を打ち、光のにじみを重ねる |
| `js/vendor/three/` | Three.js r187 (MIT) — インターネット接続がなくても開けるように一緒に入れてある |

うろこは数字0〜9、背の模様は子音、目は母音になっています。体の色は曲がった方向（外側ピンク、内側空色）を示します。

![近くで見る](img/preview_zoom.webp)

## ヘビの中の数学（解説ページの7つの章）

| 章 | エンジン内の名前 | 役割 | 数学 |
|---|---|---|---|
| 1 | `sineY`, `maxSlope` | 体の形 y = A·sin(2πx/λ)、最も急な傾き 2πA/λ | 正弦波、振幅・波長 |
| 2 | `phaseAt`, `waveSpeed` | sin(2π(x/λ − f·t)) — 波が速さ c = f·λ で尾の方へ流れる | 進行波、位相 |
| 3 | `bodyShape` | マスごとに角度 θ を決め、(cos θ, sin θ) を足して体を描く → 長さが変わらない | 角度とベクトルの和 |
| 4 | `curveLength` | 短い直線の片 √(Δx² + Δy²) を足して、曲がった体の長さを求める | 曲線の長さ、ピタゴラス |
| 5 | `solveMotion`, `efficiency45` | 前後より横へ r 倍滑りにくい → 力・モーメントが 0 になる速度を 3×3 連立方程式で解く（r = 1 ならその場） | 摩擦の非対称、連立方程式 |
| 6 | `speedRatio`, `bestAngle` | v(θ) = cos θ (r − 1) sin²θ ÷ (cos²θ + r sin²θ)、r = 10 なら 35.3° で最大 | 最大値を探す |
| 7 | `turnRadius`, `Snake.step` | 体に片側の曲げ b を足すと半径 1/b の円に沿って回る。餌の方向の誤差で b を決める | 曲率、フィードバック制御 |

## 直接開いて見る

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/ 또는 /playground.html
```

アドレスの後ろに `?n=8` を付けると8匹で始まります。`?ratio=1`（氷の上）、`?amp=1.0&ratio=10` のように値を先に決めることもできます。

## 構成

1. ✅ エンジン + 3Dプレイグラウンド (`playground.html`)
2. ✅ 解説7章 (`ch01.html` 〜 `ch07.html`) — 状況の会話、助手の数式、図、実験アニメーション、日常・限界、Pythonコード（`python/`）、コードを作るプロンプトとAIの判断コーナー、確認の質問3つ、15秒のショート、参考学習リンク
3. ✅ 実践練習帳 (`practice/`) — ヘビ型ロボット救助隊 · アニメーションスタジオ · 物流倉庫の道探し、ミション9つ
4. ✅ 動画
   - `video/snake_build.mp4` — 40秒の縦型、コード1行ごとに完成していくヘビ (`video/render.html`)
   - `video/shorts/short_ch1~7.mp4` — 章ごとの15秒ショート (`video/short.html?ch=N`)
   - `video/ng_fruitfly.mp4` — ショウジョウバエのNG集 30秒 (`video/short.html?ng=1`)：波の向きを逆に、yだけ変える、摩擦比 1、強すぎる向き転換
   - `video/cinematic_16x9.mp4` — 横長30秒のシネマティック、ヘビ8匹 (`video/cinematic.html`)
5. ✅ 授業資料
   - `worksheet/ch01~07.html` — 印刷用ワークシート（質問3つ、実験記録表、AI結果確認表、教師用の答え）
   - `python/notebooks/*.ipynb` — インストール不要でColabで実行（章ページ⑥のリンク）
   - `python/check_ai.py` — プロンプトでAIが作ったコードを実行し、基準値と照合: `python check_ai.py ch05 ai.py`
6. ✅ 知識索引・データ一式 `data/ontology.json`（書誌を含む）、ページのビルド `python3 build/build.py`

## 図

`img/`の表紙と場面画4枚（「ヘビ型ボットの開発とテスト」）は、ちびキャラ風のGPT画像生成で作成しました（依頼リスト `img/jobs/gpt_jobs_r1.jsonl`、ヘビ型ボットの設定シート `img/refs/ref_snakebot_sheet.webp`）。研究室共通の表現の基準に従いました。

![研究室メンバーの表紙](img/cover_snake.webp)

![氷の板とスリット入りマットの上のヘビ型ボット](img/scene_03_haru_friction.webp)

## 参考

- Gray, J. (1946). The mechanism of locomotion in snakes. *Journal of Experimental Biology*, 23, 101–120.
- Gray, J., & Hancock, G. J. (1955). The propulsion of sea-urchin spermatozoa. *Journal of Experimental Biology*, 32. — 抵抗力の理論
- Hirose, S. (1993). *Biologically Inspired Robots: Snake-like Locomotors and Manipulators*. Oxford University Press. — サーペノイド曲線
- Hu, D. L., Nirody, J., Scott, T., & Shelley, M. J. (2009). The mechanics of slithering locomotion. *PNAS*, 106(25), 10081–10085.
- three.js — https://threejs.org (MIT)

---

<a id="uz"></a>

# creature_math_08_snake · Ilon matematikasi laboratoriyasi

> Raqamlar va koreys harflaridan yasalgan ilon tanasini S-shaklda egadi, to‘lqinni dum tomonga oqizib oldinga sirpanadi. Sinusoida, ko‘chuvchi to‘lqin, egri chiziq uzunligi, ishqalanish nomutanosibligi va egrilik har bir kod qatorida qanday ishlashini qiymatlarni o‘zgartirib tekshiradigan laboratoriya kontenti.

Matn · Ahn Sangsun ((주)M-Robo rahbari) · Ahn Sangsun

Biologik matematika seriyasi, 8-qism · 1-qism [Medusa](https://github.com/adminmrobo/creature_math_01_jellyfish) · 3-qism [Ameba](https://github.com/adminmrobo/creature_math_03_amoeba)

Veb-da ko‘rish: https://adminmrobo.github.io/creature_math_08_snake/index.uz.html

![Hovlidagi sakkizta ilon](img/preview_pit.webp)

## Til

Bu seriyani koreyscha asl nusxa va 6 ta chet el tilidagi nusxada ko‘rish mumkin.

- Tanlash usuli: sahifaning yuqori menyusidagi 🌐 til tanlash qutisidan yoki o‘ng pastki 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi kirganingizda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, o‘sha tildagi nusxaga o‘tiladi. Tarjima manzili orqali kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Til nusxasi fayl nomi `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | To‘g‘ridan-to‘g‘ri ochish |
|---|---|---|
| 한국어 | `index.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/creature_math_08_snake/index.html) |
| English | `index.en.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/creature_math_08_snake/index.en.html) |
| 中文 | `index.zh.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/creature_math_08_snake/index.zh.html) |
| 日本語 | `index.ja.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/creature_math_08_snake/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/creature_math_08_snake/index.uz.html) |
| Русский | `index.ru.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/creature_math_08_snake/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [To‘g‘ridan-to‘g‘ri ochish](https://adminmrobo.github.io/creature_math_08_snake/index.vi.html) |
<!-- /i18n:langtable -->

## Ichida nimalar bor

| Fayllar | Vazifasi |
|---|---|
| `index.html` | Bosh sahifa — muqova, 3 qatorli tanishuv, rasmli kartalar mundarijasi, tavsiya etilgan o‘quv havolalari, video to‘plami, bilimlar indeksi |
| `playground.html` | 3D o‘yin maydonchasi — egilish kattaligi, to‘lqin soni, tezlik, ishqalanish nisbati va burilish qiymatlarini o‘zgartirib ko‘ring. 1, 3, 8 ilon, tezlik grafigi |
| `js/snake-core.js` | Ilon dvigateli — faqat hisoblash (izoh sahifalari, mashq ishxonasi va videolar bir xil formulani ishlatadi) |
| `js/snake-render.js` | Three.js bilan har bir nuqtaga harf chiqariladi va yorug‘lik porlashi qo‘shiladi |
| `js/vendor/three/` | Three.js r187 (MIT) — internetsiz ham ochilishi uchun birga joylashtirilgan |

Pulga 0–9 raqamlari, past-ustki belgilar undosh, ko‘zlar unli bilan yozilgan. Tana rangi egilgan tomonni ko‘rsatadi (tashqi pushti, ichki havorang).

![Yaqindan ko‘rish](img/preview_zoom.webp)

## Ilon ichidagi matematika (izoh sahifasidagi 7 ta bob)

| Bob | Dvigatel ichidagi nom | Vazifasi | Matematika |
|---|---|---|---|
| 1 | `sineY`, `maxSlope` | Tana shakli y = A·sin(2πx/λ), eng tik qiyalik 2πA/λ | Sinusoida, amplituda va to‘lqin uzunligi |
| 2 | `phaseAt`, `waveSpeed` | sin(2π(x/λ − f·t)) — to‘lqin c = f·λ tezlik bilan dum tomonga oqadi | Ko‘chuvchi to‘lqin, faza |
| 3 | `bodyShape` | Har bo‘g‘inga burchak θ beriladi va (cos θ, sin θ) qo‘shiladi → tana chiziladi → uzunlik o‘zgarmaydi | Burchak va vektor yig‘indisi |
| 4 | `curveLength` | Kalta to‘g‘ri bo‘laklar √(Δx² + Δy²) qo‘shilib egilgan tana uzunligi | Egri chiziq uzunligi, Pifagor |
| 5 | `solveMotion`, `efficiency45` | Old-orqaga nisbatan yonga r marta qiyin sirpanadi → kuch va moment 0 bo‘lgan tezlik 3×3 tenglamalar tizimi bilan topiladi (r = 1 bo‘lsa joyida) | Ishqalanish nomutanosibligi, tenglamalar tizimi |
| 6 | `speedRatio`, `bestAngle` | v(θ) = cos θ (r − 1) sin²θ ÷ (cos²θ + r sin²θ), r = 10 bo‘lsa 35.3° da eng katta | Eng katta qiymatni topish |
| 7 | `turnRadius`, `Snake.step` | Tanaga bir tomonlama egrilik b qo‘shilsa, radiusi 1/b bo‘lgan aylana bo‘ylab aylanadi; b o‘ljaga yo‘nalish xatosi bilan aniqlanadi | Egrilik, teskari aloqa boshqaruvi |

## Bevosita ochib ko‘rish

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/ 또는 /playground.html
```

Manzil oxiriga `?n=8` qo‘shsangiz, sakkiz ilon bilan boshlanadi. `?ratio=1` (muz ustida), `?amp=1.0&ratio=10` kabi qiymatlarni oldindan belgilash ham mumkin.

## Tarkibi

1. ✅ Dvigatel + 3D o‘yin maydonchasi (`playground.html`)
2. ✅ 7 ta izoh bobi (`ch01.html` ~ `ch07.html`) — vaziyat suhbati, qahramon formulasi, diagrammalar, tajriba animatsiyalari, kundalik hayot va cheklovlar, Python kodi (`python/`), kod yozish uchun prompt va AI hukm bo‘limi, 3 ta tekshiruv savoli, 15 soniyalik shorts, tavsiya etilgan o‘quv havolalari
3. ✅ Amaliy mashq ishxonasi (`practice/`) — ilon robot qutqaruvchi · animatsiya studiyasi · ombor yo‘lini topish, 9 ta topshiriq
4. ✅ Videolar
   - `video/snake_build.mp4` — 40 soniyali vertikal, har bir kod qatorida ilon yig‘ilib boradi (`video/render.html`)
   - `video/shorts/short_ch1~7.mp4` — har bob uchun 15 soniyali shorts (`video/short.html?ch=N`)
   - `video/ng_fruitfly.mp4` — Meva pashshasining NG to‘plami 30 soniya (`video/short.html?ng=1`): to‘lqin yo‘nalishi teskari, faqat y ni o‘zgartirish, ishqalanish nisbati 1, juda kuchli burilish yo‘nalishi
   - `video/cinematic_16x9.mp4` — 30 soniyalik gorizontal sinematik, ilon sakkiz marta (`video/cinematic.html`)
5. ✅ Dars materiallari
   - `worksheet/ch01~07.html` — bosma uchun ish varaqlari (3 ta savol, tajriba jadvali, AI natijasini tekshirish jadvali, oʻqituvchi javoblari)
   - `python/notebooks/*.ipynb` — Colabʼda oʻrnatmasdan ishga tushiring (bob sahifasi ⑥ dagi havolalar)
   - `python/check_ai.py` — AI yaratgan kodni prompt orqali ishga tushirib, etalon qiymatlar bilan solishtiradi: `python check_ai.py ch05 ai.py`
6. ✅ Bilimlar indeksi va toʻplam `data/ontology.json` (adabiyotlar bilan), sahifalarni yigish `python3 build/build.py`

## Rasm

`img/`dagi muqova va 4 ta sahna rasmi ("Ilon bot ishlab chiqish va sinov jarayoni") chibi uslubida GPT tasvir generatsiyasi bilan yaratilgan (soʻrovlar roʻyxati `img/jobs/gpt_jobs_r1.jsonl`, ilon bot dizayn varaqi `img/refs/ref_snakebot_sheet.webp`). Laboratoriyaning umumiy kontent darajasi qoidalariga amal qilindi.

![Laboratoriya oila muqovasi](img/cover_snake.webp)

![Muz va yoʻlakli gilamchada ilon bot](img/scene_03_haru_friction.webp)

## Manbalar

- Gray, J. (1946). The mechanism of locomotion in snakes. *Journal of Experimental Biology*, 23, 101–120.
- Gray, J., & Hancock, G. J. (1955). The propulsion of sea-urchin spermatozoa. *Journal of Experimental Biology*, 32. — qarshilik nazariyasi
- Hirose, S. (1993). *Biologically Inspired Robots: Snake-like Locomotors and Manipulators*. Oxford University Press. — serpenoid egri chiziq
- Hu, D. L., Nirody, J., Scott, T., & Shelley, M. J. (2009). The mechanics of slithering locomotion. *PNAS*, 106(25), 10081–10085.
- three.js — https://threejs.org (MIT)

---

<a id="ru"></a>

# creature_math_08_snake · Лаборатория математики змей

> Змея из цифр и букв изгибает тело в S-образную форму и отправляет волну к хвосту, двигаясь вперёд. Это лабораторный контент, где меняя значения, можно проверить, как синусоида, бегущая волна, длина кривой, асимметрия трения и кривизна работают в каждой строке кода.

Текст · Ahn Sangsun (генеральный директор M-Robo) · Ahn Sangsun

Серия «Математика живых существ», часть 8 · Часть 1 [Медуза](https://github.com/adminmrobo/creature_math_01_jellyfish) · Часть 3 [Амёба](https://github.com/adminmrobo/creature_math_03_amoeba)

Смотреть в браузере: https://adminmrobo.github.io/creature_math_08_snake/index.ru.html

![Восемь змей во дворе](img/preview_pit.webp)

## Язык

Эта серия доступна на корейском оригинале и в шести переводах.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы открыли адрес перевода, он откроется как есть.
- Можно добавить к адресу `?lang=en`, чтобы сразу открыть нужный язык.
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/creature_math_08_snake/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/creature_math_08_snake/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/creature_math_08_snake/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/creature_math_08_snake/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/creature_math_08_snake/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/creature_math_08_snake/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/creature_math_08_snake/index.vi.html) |
<!-- /i18n:langtable -->

## Что внутри

| Файлы | Назначение |
|---|---|
| `index.html` | Первый экран — обложка, три строки введения, оглавление карточками, ссылки на материалы для изучения, подборка видео, указатель знаний |
| `playground.html` | 3D-площадка — меняйте величину изгиба, число волн, скорость, отношение трения и поворот. 1, 3 или 8 змей, график скорости |
| `js/snake-core.js` | Движок змеи — только расчёты (страницы разбора, рабочие тетради и видео используют одну и ту же формулу) |
| `js/snake-render.js` | Three.js ставит символ в каждую точку и добавляет свечение |
| `js/vendor/three/` | Three.js r187 (MIT) — встроен, чтобы открываться без интернета |

Чешуя — цифры 0–9, узоры на спине — согласные, глаза — гласные. Цвет тела показывает сторону изгиба (наружная — розовая, внутренняя — голубая).

![Крупным планом](img/preview_zoom.webp)

## Математика внутри змеи (семь глав разбора)

| Глава | Название в движке | Назначение | Математика |
|---|---|---|---|
| 1 | `sineY`, `maxSlope` | Форма тела y = A·sin(2πx/λ), наибольший наклон 2πA/λ | Синусоида, амплитуда и длина волны |
| 2 | `phaseAt`, `waveSpeed` | sin(2π(x/λ − f·t)) — волна течёт к хвосту со скоростью c = f·λ | Бегущая волна, фаза |
| 3 | `bodyShape` | Задаём угол θ каждого сегмента и суммируем (cos θ, sin θ) → тело, длина которого не меняется | Углы и сумма векторов |
| 4 | `curveLength` | Суммируем короткие прямые √(Δx² + Δy²) → длина изогнутого тела | Длина кривой, теорема Пифагора |
| 5 | `solveMotion`, `efficiency45` | Вбок скользить в r раз труднее, чем вперёд–назад → скорость с нулевой силой и моментом решается системой 3×3 (при r = 1 — на месте) | Асимметрия трения, система уравнений |
| 6 | `speedRatio`, `bestAngle` | v(θ) = cos θ (r − 1) sin²θ ÷ (cos²θ + r sin²θ), при r = 10 максимум при 35,3° | Поиск максимума |
| 7 | `turnRadius`, `Snake.step` | Добавление одностороннего изгиба b к телу — тело движется по окружности радиуса 1/b; b задаётся ошибкой направления на добычу | Кривизна, обратная связь |

## Открыть напрямую

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/ 또는 /playground.html
```

Добавьте к адресу `?n=8`, чтобы начать с восьми змей. Можно заранее задать значения: `?ratio=1` (лёд), `?amp=1.0&ratio=10`.

## Состав

1. ✅ Движок + 3D-площадка (`playground.html`)
2. ✅ Семь глав разбора (`ch01.html` ~ `ch07.html`) — диалоги, формулы помощника, схемы, анимации опытов, жизнь и ограничения, код на Python (`python/`), промпты для написания кода и разделы суждения об ИИ, три контрольных вопроса, короткие видео по 15 секунд, ссылки на материалы
3. ✅ Практикум (`practice/`) — спасательный отряд змеи-робота · студия анимации · поиск пути на складе, 9 заданий
4. ✅ Видео
   - `video/snake_build.mp4` — 40 секунд, вертикально, змея собирается строка за строкой (`video/render.html`)
   - `video/shorts/short_ch1~7.mp4` — короткие видео по главам, 15 секунд (`video/short.html?ch=N`)
   - `video/ng_fruitfly.mp4` — ошибки дрозофилы, 30 секунд (`video/short.html?ng=1`): направление волны наоборот, менять только y, отношение трения 1, слишком сильный поворот
   - `video/cinematic_16x9.mp4` — горизонтальный 30-секундный кинематографический ролик, восемь змей (`video/cinematic.html`)
5. ✅ Учебные материалы
   - `worksheet/ch01~07.html` — печатные рабочие листы (3 вопроса, бланк записи опыта, бланк проверки ответа ИИ, ответы для учителя)
   - `python/notebooks/*.ipynb` — запуск в Colab без установки (ссылки на странице главы ⑥)
   - `python/check_ai.py` — запускает код, написанный ИИ по промпту, и сверяет с эталонными значениями: `python check_ai.py ch05 ai.py`
6. ✅ Указатель знаний и пакет `data/ontology.json` (с библиографией), сборка страниц `python3 build/build.py`

## Рисунок

Обложка и 4 сцены из `img/` («Разработка и испытания змеиного бота») созданы генерацией изображений GPT в стиле чиби (список запросов `img/jobs/gpt_jobs_r1.jsonl`, лист дизайна змеиного бота `img/refs/ref_snakebot_sheet.webp`). Соблюдены общие нормы допустимого содержания лаборатории.

![Обложка: члены лаборатории](img/cover_snake.webp)

![Змеиный бот на ледяной поверхности и мате с пазами](img/scene_03_haru_friction.webp)

## Литература

- Gray, J. (1946). The mechanism of locomotion in snakes. *Journal of Experimental Biology*, 23, 101–120.
- Gray, J., & Hancock, G. J. (1955). The propulsion of sea-urchin spermatozoa. *Journal of Experimental Biology*, 32. — теория сопротивления
- Hirose, S. (1993). *Biologically Inspired Robots: Snake-like Locomotors and Manipulators*. Oxford University Press. — кривая сервентоида
- Hu, D. L., Nirody, J., Scott, T., & Shelley, M. J. (2009). The mechanics of slithering locomotion. *PNAS*, 106(25), 10081–10085.
- three.js — https://threejs.org (MIT)

---

<a id="vi"></a>

# creature_math_08_snake · Phòng thí nghiệm toán học rắn

> Con rắn làm từ chữ số và chữ cái Hangul uốn thân thành hình chữ S, rồi cho sóng đó trôi về phía đuôi để tiến về phía trước. Đây là nội dung phòng thí nghiệm để xem bằng cách thay đổi giá trị, cho thấy sóng sin, sóng chạy, độ dài đường cong, bất đối xứng ma sát và độ cong có mặt như thế nào trong từng dòng mã.

Bài viết · Ahn Sangsun (Giám đốc điều hành M-Robo) · Ahn Sangsun

Loạt toán học sinh vật 8 phần · Phần 1 [Sứa](https://github.com/adminmrobo/creature_math_01_jellyfish) · Phần 3 [Amip](https://github.com/adminmrobo/creature_math_03_amoeba)

Xem trên web: https://adminmrobo.github.io/creature_math_08_snake/index.vi.html

![Tám con rắn trong sân](img/preview_pit.webp)

## Ngôn ngữ

Loạt này có thể xem bằng bản gốc tiếng Hàn và 6 bản dịch.

- Cách chọn: chọn trong hộp 🌐 ngôn ngữ trên menu cuối trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là một ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem trực tiếp |
|---|---|---|
| 한국어 | `index.html` | [Xem trực tiếp](https://adminmrobo.github.io/creature_math_08_snake/index.html) |
| English | `index.en.html` | [Xem trực tiếp](https://adminmrobo.github.io/creature_math_08_snake/index.en.html) |
| 中文 | `index.zh.html` | [Xem trực tiếp](https://adminmrobo.github.io/creature_math_08_snake/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem trực tiếp](https://adminmrobo.github.io/creature_math_08_snake/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem trực tiếp](https://adminmrobo.github.io/creature_math_08_snake/index.uz.html) |
| Русский | `index.ru.html` | [Xem trực tiếp](https://adminmrobo.github.io/creature_math_08_snake/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem trực tiếp](https://adminmrobo.github.io/creature_math_08_snake/index.vi.html) |
<!-- /i18n:langtable -->

## Nội dung

| Tệp | Chức năng |
|---|---|
| `index.html` | Trang đầu — bìa, giới thiệu 3 dòng, mục lục thẻ hình, liên kết học tập tham khảo, tổng hợp video, chỉ mục tri thức |
| `playground.html` | Sân chơi 3D — thử thay đổi độ uốn, số chữ S, tốc độ, tỉ số ma sát, và góc quay. 1·3·8 con, đồ thị tốc độ |
| `js/snake-core.js` | Động cơ rắn — chỉ phụ trách tính toán (trang giải thích, sổ tay thực hành và video dùng chung công thức) |
| `js/snake-render.js` | Dùng Three.js để in chữ tại từng điểm và thêm hiệu ứng ánh sáng |
| `js/vendor/three/` | Three.js r187 (MIT) — đi kèm để mở được cả khi không có internet |

Vảy là các chữ số 0–9, họa tiết lưng là phụ âm, mắt là nguyên âm. Màu thân cho thấy hướng uốn (ngoài hồng, trong xanh da trời).

![Xem gần](img/preview_zoom.webp)

## Toán học trong con rắn (7 chương của trang giải thích)

| Chương | Tên trong động cơ | Chức năng | Toán |
|---|---|---|---|
| 1 | `sineY`, `maxSlope` | Hình dạng thân y = A·sin(2πx/λ), độ dốc lớn nhất 2πA/λ | Sóng sin, biên độ·bước sóng |
| 2 | `phaseAt`, `waveSpeed` | sin(2π(x/λ − f·t)) — sóng trôi về phía đuôi với tốc độ c = f·λ | Sóng chạy, pha |
| 3 | `bodyShape` | Đặt góc θ cho từng đốt và cộng (cos θ, sin θ) để vẽ thân → chiều dài không đổi | Góc và tổng vectơ |
| 4 | `curveLength` | Cộng các đoạn thẳng ngắn √(Δx² + Δy²) để có chiều dài thân cong | Độ dài đường cong, Pytago |
| 5 | `solveMotion`, `efficiency45` | Trượt ngang khó hơn trước–sau r lần → giải tốc độ với lực và mômen bằng 0 bằng hệ phương trình 3×3 (r = 1 thì đứng yên) | Bất đối xứng ma sát, hệ phương trình |
| 6 | `speedRatio`, `bestAngle` | v(θ) = cos θ (r − 1) sin²θ ÷ (cos²θ + r sin²θ), với r = 10 cực đại tại 35,3° | Tìm cực đại |
| 7 | `turnRadius`, `Snake.step` | Thêm một độ uốn một phía b vào thân thì sẽ đi theo vòng tròn bán kính 1/b; b được quyết định bởi sai số hướng với mồi | Độ cong, điều khiển hồi tiếp |

## Mở trực tiếp

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/ 또는 /playground.html
```

Thêm `?n=8` vào sau địa chỉ để bắt đầu với 8 con. Cũng có thể đặt trước giá trị như `?ratio=1` (mặt băng), `?amp=1.0&ratio=10`.

## Cấu trúc

1. ✅ Động cơ + sân chơi 3D (`playground.html`)
2. ✅ 7 chương giải thích (`ch01.html` ~ `ch07.html`) — hội thoại tình huống, công thức trợ lý, sơ đồ, hoạt hình thí nghiệm, đời thường và giới hạn, mã Python (`python/`), lời nhắc tạo mã và góc phán đoán AI, 3 câu kiểm tra, shorts 15 giây, liên kết học tập tham khảo
3. ✅ Phòng thực hành (`practice/`) — đội cứu hộ robot rắn · studio hoạt hình · tìm đường kho hàng, 9 nhiệm vụ
4. ✅ Video
   - `video/snake_build.mp4` — 40 giây dọc, con rắn hoàn thành từng dòng mã (`video/render.html`)
   - `video/shorts/short_ch1~7.mp4` — shorts 15 giây theo chương (`video/short.html?ch=N`)
   - `video/ng_fruitfly.mp4` — tổng hợp NG của ruồi giấm 30 giây (`video/short.html?ng=1`): đảo chiều sóng, chỉ đổi y, tỉ số ma sát 1, quay quá mạnh
   - `video/cinematic_16x9.mp4` — Cảnh quay điện ảnh ngang 30 giây, tám con rắn (`video/cinematic.html`)
5. ✅ Tài liệu lớp học
   - `worksheet/ch01~07.html` — Phiếu hoạt động in ra (3 câu hỏi, bảng ghi thí nghiệm, bảng kiểm tra kết quả AI, đáp án cho giáo viên)
   - `python/notebooks/*.ipynb` — Chạy trên Colab không cần cài đặt (liên kết ở mục ⑥ của trang chương)
   - `python/check_ai.py` — Chạy đoạn mã AI tạo ra từ prompt và đối chiếu với giá trị chuẩn: `python check_ai.py ch05 ai.py`
6. ✅ Chỉ mục tri thức và gói `data/ontology.json` (có thư mục tài liệu), dựng trang bằng `python3 build/build.py`

## Hình

Ảnh bìa và 4 ảnh cảnh ("Quá trình phát triển và thử nghiệm bot rắn") trong `img/` được tạo bằng GPT theo phong cách chibi (danh sách yêu cầu `img/jobs/gpt_jobs_r1.jsonl`, bảng thiết lập bot rắn `img/refs/ref_snakebot_sheet.webp`). Đã tuân theo tiêu chuẩn mức độ nội dung chung của phòng thí nghiệm.

![Ảnh bìa các thành viên phòng thí nghiệm](img/cover_snake.webp)

![Bot rắn trên mặt băng và thảm rãnh](img/scene_03_haru_friction.webp)

## Tham khảo

- Gray, J. (1946). The mechanism of locomotion in snakes. *Journal of Experimental Biology*, 23, 101–120.
- Gray, J., & Hancock, G. J. (1955). The propulsion of sea-urchin spermatozoa. *Journal of Experimental Biology*, 32. — Lý thuyết lực cản
- Hirose, S. (1993). *Biologically Inspired Robots: Snake-like Locomotors and Manipulators*. Oxford University Press. — Đường cong serpenoid
- Hu, D. L., Nirody, J., Scott, T., & Shelley, M. J. (2009). The mechanics of slithering locomotion. *PNAS*, 106(25), 10081–10085.
- three.js — https://threejs.org (MIT)
