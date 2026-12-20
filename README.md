# creature_math_08_snake · 뱀 수학 연구실

> 숫자와 한글 자모로 만든 뱀이 몸을 S자로 굽히고, 그 물결을 꼬리 쪽으로 흘려보내며 앞으로 미끄러집니다. 사인파, 진행파, 곡선의 길이, 마찰의 비대칭, 곡률이 코드 한 줄마다 어떻게 들어 있는지 값을 바꿔 보며 확인하는 연구실 콘텐츠입니다.

글 · 안상선 ((주)M-Robo 대표) · Ahn Sangsun

생물 수학 시리즈 8편 · 1편 [해파리](https://github.com/adminmrobo/creature_math_01_jellyfish) · 3편 [아메바](https://github.com/adminmrobo/creature_math_03_amoeba)

웹에서 보기: https://adminmrobo.github.io/creature_math_08_snake/

![마당의 뱀 여덟 마리](img/preview_pit.webp)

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
