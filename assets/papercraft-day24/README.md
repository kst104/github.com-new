# 페이퍼크래프트 × 캐릭터 교차편집 자산 (Day 24 표준)

> **2026-12-04 갱신 — 기본 무대가 바뀌었다.** 새 회차의 브리지는 이 폴더가 아니라
> **`assets/papercraft-v2-24fps/`**(24fps · 저각도 37°/34° · 피사체 1.5배 마스터)에서 뽑는다.
> 이 폴더는 **조립 스크립트·전환 카드·캐릭터 컷·음성·앰비언스**를 맡는다.
> 구 `bridges_signed/`(12fps 업스케일)와 `film/film_nosub_1280x720_12fps.mp4`는 저장소
> 1GB 한도 때문에 정리했다(이미 올라간 지난 회차 영상은 다시 만들지 않는다).

『잘.의.정.바』 16:9 롱폼 **표준 교차편집**을 그대로 다시 만들 수 있게 모아 둔 자산이다.
구급차 주행(정거장 표지 + 삐요삐요 사이렌) → 정차 → 글씨 전환 카드 → 캐릭터 해설이
4정거장 반복되고, 병원 도착 엔딩으로 끝난다.

이 폴더만 받으면 **3D 재렌더 없이** 매일 새 주제의 영상을 만들 수 있다.
규격·순서·검수 기준은 `skills/jal-ui-jeong-ba/SKILL.md`(§6)에 있다.

---

## 1. 받기 (한 번만 클론, 그 뒤로는 pull)

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/kst104/github.com-new.git geongtae
cd geongtae
git sparse-checkout set assets/papercraft-v2-24fps assets/papercraft-day24 engine assets/characters assets/backgrounds
```

이미 받아 두었다면 자산만 갱신한다.

```bash
cd geongtae && git pull --ff-only
```

- 저장소 전체는 1GB에 가깝다. 위처럼 **sparse checkout**으로 필요한 폴더만 받는다.
- 이미지·영상은 커밋 SHA로 고정해 내려받아도 된다(예:
  `https://raw.githubusercontent.com/kst104/github.com-new/<SHA>/assets/papercraft-day24/film/film_nosub_1280x720_12fps.mp4`).
- 날마다 바뀌는 것은 이 폴더가 아니라 **회차 폴더**(카드 문구·캐릭터 컷·음성)다. 자산은 거의 고정이다.

## 2. 폴더 구조

```
assets/papercraft-day24/
├── README.md                          ← 이 문서
├── timeline.js                        ← 18비트 대사·정거장 시각(브리지 구간이 여기서 나온다)
├── scene.js  harness.js  index.html   ← 무대(3D 재렌더가 필요할 때만 쓴다)
├── lib/                               ← papercraft 3D 라이브러리
├── art/                               ← memo1~4·title·end PNG(씬이 불러오기만 한다)
├── film/
│   └── film_nosub_1280x720_12fps.mp4  ← ★무자막 원본 마스터(2:12.17 · 1280×720 · 12fps)
├── audio/
│   ├── siren.wav                      ← 삐요삐요 2톤 6초 루프(-23 LUFS)
│   ├── paper.wav                      ← 페이퍼 앰비언스(카드·브리지 바닥)
│   └── beat00~18.mp3                  ← Day 24 한국어 나레이션 캐시(재렌더 시 재사용)
├── bridges_signed/
│   ├── ko|en|ja/bridge_{op,b12,b23,b34,end}.mp4   ← ★바로 쓰는 표준 브리지(표지·사이렌 포함)
│   └── ko|en|ja/signs/                ← 정거장 표지 PNG(approach/arrived)
├── hybrid_v2/
│   ├── build_v2.py                    ← 조립 스크립트(카드·섹션·엔딩·합성)
│   ├── signs.py                       ← 표지·사이렌 브리지 생성기
│   ├── papercraft_cfg.py              ← 경로·ffmpeg·폰트 자동 탐색
│   ├── cards.json                     ← (회차에서 복사해 쓴다) 카드·엔딩 문구
│   └── README.md                       ← 세그먼트 타임코드·인수인계 메모
├── tools/make_siren.py                ← 사이렌 음원 재생성
└── reference/
    ├── day24-hybrid-v2-reference.mp4  ← 완성 참조본(2:13.75 · 15.2MB · -16 LUFS)
    ├── stop-sign-siren-preview.mp4    ← 표지·사이렌만 4정거장 연속 22.7초
    ├── stop-sign-siren-preview.png    ← 정차 4컷 정지 이미지
    └── day24-12cut-preview.png        ← 12컷 그리드
```

## 3. 바로 돌려 보기

```bash
cd assets/papercraft-day24/hybrid_v2
python3 build_v2.py info              # 경로·ffmpeg·폰트·무자막 원본 확인

# ① 브리지 5개(언어별) — 표지·사이렌 자동
python3 build_v2.py signed ko
python3 build_v2.py signed en
python3 build_v2.py signed ja

# ② 전환 카드 4장 + 엔딩 카드
python3 build_v2.py cards                 # --lang en|ja 로 문구 언어 전환
python3 build_v2.py endcard bridges_signed/ko

# ③ 캐릭터 설명 컷 4개(엔진 렌더)
for n in 1 2 3 4; do python3 build_v2.py sect $n; done

# ④ 합성 → out/hybrid_ko.mp4 (2:13 안팎 · 15MB · -16 LUFS)
python3 build_v2.py assemble bridges_signed/ko
```

`bridges_signed/`는 이미 만들어 두었으니 ①은 보통 건너뛴다(정거장 시각을 바꿀 때만 다시 뽑는다).

## 4. 필요한 것

| 항목 | 값 |
| :--- | :--- |
| ffmpeg | `FFMPEG` 환경변수 → PATH → 흔한 설치 경로 순으로 자동 탐색 |
| 폰트 | 한·영·일 공용 Noto Sans CJK. `PAPERCRAFT_FONT`로 경로 지정 가능 |
| 파이썬 | `pip install -r hybrid_v2/requirements.txt` (Pillow · numpy) |
| 엔진 | `engine/paperdoll_long_16x9.py`, `engine/paperdoll_video_engine.py`(저장소 루트) |
| 배경·캐릭터 | `assets/backgrounds/clinic_bg_4x3_선명원본.png`, `assets/characters/*_transparent.png` |

`build_v2.py info`가 위 값을 한 번에 보여 준다. 경로가 다르면 환경변수만 넘기면 된다.

```bash
FFMPEG=/opt/homebrew/bin/ffmpeg \
PAPERCRAFT_FONT=/Library/Fonts/NotoSansCJK-Regular.ttc \
python3 build_v2.py cards
```

## 5. 무자막 원본이 JPG가 아니라 MP4인 이유

원본은 `frames/film/f00000~f01585.jpg` 1,586장(301MB)이다. 저장소·클론 부담을 줄이려고
같은 프레임을 **1280×720 12fps H.264(crf21, 47MB)** 한 파일로 묶었다.

- `signs.py`는 `frames/film/f%05d.jpg`가 있으면 그것을, 없으면 이 MP4를 쓴다.
- MP4에서 잘라도 **프레임 수·시작 프레임이 JPG와 같도록** 맞춰 두었다
  (`round(start*12)/12` 위치에서 시작 + `trim=end_frame`). JPG로 만든 브리지와 SSIM 0.975.
- 더 높은 원본이 필요하면 JPG 시퀀스를 `frames/film/`에 풀어 두면 자동으로 그쪽을 쓴다.

## 6. 하루 회차에 바꾸는 것

| 바뀌는 것 | 방법 |
| :--- | :--- |
| 정거장 표지 문구 | `signs.py`의 `WORDS`(원인·진단·치료·예방·주의) |
| 전환 카드·엔딩 문구 | `hybrid_v2/cards.json`(`header`·`cards`·`endcard`, 언어별) |
| 캐릭터 컷 대사·자막 | `build_v2.py`의 `SECTIONS` + 그날 음성 `audio/beat*.mp3` |
| 나레이션 음성 | Typecast로 그날 원고 합성(보이스·tempo는 SKILL §6.7) |
| 상단 `Day NN · 주제` | `cards.json`의 `header` |

브리지·표지 모양·정거장 순서·카메라 이동은 **매일 같다.**

## 7. 자주 막히는 곳

| 증상 | 해결 |
| :--- | :--- |
| `무자막 원본이 없습니다` | sparse checkout에 `assets/papercraft-day24`가 들어갔는지 확인 |
| 한글이 □로 나옴 | `PAPERCRAFT_FONT`에 Noto Sans CJK 경로 지정 |
| `ModuleNotFoundError: engine` | `assets/papercraft-day24`와 함께 `engine/`을 받았는지 확인(§1 명령 그대로) |
| 엔딩 브리지가 없다 | `python3 build_v2.py signed ko` 먼저 |
| 카드 노출이 1초 미만 | 카드 클립 1.95초 유지(디졸브 0.45×2 제외) |
| 업로드 파일이 20MB 초과 | SKILL §6.8 CRF29·1050k 재인코딩 |
