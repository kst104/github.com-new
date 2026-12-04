---
name: jal-ui-jeong-ba
description: >-
  『잘.의.정.바』(의학 채널) 하루 1회차를 사전 제작하는 스킬. 네이버 블로그 2편
  (대중용·임상) 원고·삽화 6장·pub.html/clin.html·#blog 붙여넣기 세트와, 한·미·일
  3채널(잘.의.정.바·MedFact Check·医療の真実チェック) 표준 교차편집 영상 3편
  (페이퍼크래프트 4정류장 구급차 + 캐릭터 설명, 16:9 1920×1080 24fps, 약 2분 15초,
  20MB 이하, 정거장마다 상단 표지 판 + 주행 삐요삐요 사이렌, 무대는 24fps·저각도
  37°/34°·피사체 1.5배 마스터)·16:9 커스텀 썸네일을
  매일 오전 06:00(KST)까지 만들어 슬랙 #reels에 전달한다. 출판·유튜브 업로드는
  피클 겅태가 전담하며, 영상도 승태 님 컨펌 후에만 올린다. 오르카릴스 에이전트가
  이 파일 하나로 실행한다.
---

# 잘.의.정.바 하루 1회차 사전 제작 스킬

> 대상: 오르카릴스(사전 제작 전담). 읽는 사람이 이 파일 하나로 오늘 회차를 만들어
> `#reels`에 넘길 수 있게 쓴 문서다.
>
> **우선순위: 승태 님의 최신 지시 > 이 문서 > 과거 회차 산출물.**
> 충돌하면 최신 지시를 따르고, 이 문서를 고쳐 달라고 `#reels`에 남긴다.

---

## 0. 처음 한 번 — 교차편집 자산 받기 (GitHub)

교차편집 자산은 저장소 `kst104/github.com-new`의 두 폴더에 있다.

- **`assets/papercraft-v2-24fps/`** — **기본 무대(2026-12-04 확정)**. 24fps 원본 프레임으로 만든
  저각도(피치 37°, 정차 34°)·피사체 1.5배·1920×1080 무자막 마스터 클립 5개(`master/`)와
  표지·사이렌을 얹는 `signs_v2.py`, `siren.wav`, 다시 렌더할 때 쓰는 `scene.js`·`timeline.js`·`harness.js`·`lib/`.
- **`assets/papercraft-day24/`** — 조립 스크립트(`hybrid_v2/build_v2.py`), 전환 카드, 캐릭터 컷·음성,
  앰비언스, 표지 미리보기. 브리지 5개만 위 v2 마스터에서 뽑아 넘긴다.

저장소 전체가 1GB에 가까우니 **sparse checkout**으로 필요한 폴더만 받는다.

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/kst104/github.com-new.git geongtae
cd geongtae
git sparse-checkout set assets/papercraft-v2-24fps assets/papercraft-day24 engine assets/characters assets/backgrounds
```

그 뒤로는 `cd geongtae && git pull --ff-only` 한 번이면 자산이 최신이 된다.

```bash
cd assets/papercraft-v2-24fps
python3 signs_v2.py ko         # 표지·사이렌 브리지 5개 (같은 마스터로 en·ja도)

cd ../papercraft-day24/hybrid_v2
python3 build_v2.py cards      # 전환 카드 4장 (--lang en|ja)
for n in 1 2 3 4; do python3 build_v2.py sect $n; done
python3 build_v2.py endcard ../../papercraft-v2-24fps/bridges/ko
python3 build_v2.py assemble ../../papercraft-v2-24fps/bridges/ko   # -> out/hybrid_ko.mp4
```

- 자산 설명·문제 해결: `assets/papercraft-v2-24fps/README.md`(마스터·카메라·검수), `assets/papercraft-day24/README.md`(조립)
- 세그먼트 타임코드·문구 바꾸는 법: `assets/papercraft-day24/hybrid_v2/README.md`
- 완성 참조본: `assets/papercraft-day24/reference/day24-hybrid-v2-reference.mp4`(2:13.75 · 15.2MB · -16.1 LUFS)
  와 **24fps 저각도 실험판** `downloads/2026-12-04-day27-kr-24fps-lowangle-exp.mp4`(Day 27 · 17.3MB · 24fps).
  새 마스터의 화면 기준은 실험판이다

### 경로 대응표 (피클 작업 폴더 ↔ GitHub 클론)

| 자산 | GitHub 클론 기준 | 피클 작업 폴더 기준 |
| :--- | :--- | :--- |
| **기본 마스터 루트** | `assets/papercraft-v2-24fps/` | `work/papercraft-v2-24fps/` |
| 무자막 마스터 클립 5개 | `assets/papercraft-v2-24fps/master/bridge_*.mp4` | `work/papercraft-v2-24fps/master/` |
| 표지·사이렌 생성기(v2) | `assets/papercraft-v2-24fps/signs_v2.py` (+ `signs.py`) | `work/papercraft-v2-24fps/pkg/` |
| 언어별 브리지 산출 | `assets/papercraft-v2-24fps/bridges/{ko,en,ja}/` (실행하면 생김) | `work/papercraft-v2-24fps/pkg/bridges/{ko,en,ja}/` |
| 사이렌 | `assets/papercraft-v2-24fps/siren.wav` | `work/papercraft-v2-24fps/audio/siren.wav` |
| 조립 스크립트·카드·음성 | `assets/papercraft-day24/hybrid_v2/` | `work/papercraft-day24/hybrid_v2/` |
| 앰비언스 | `assets/papercraft-day24/audio/paper.wav` | 같은 경로 |
| 무대(다시 렌더할 때만) | `assets/papercraft-v2-24fps/{scene.js,timeline.js,harness.js,lib}` | `work/papercraft-v2-24fps/` |
| 3D 아트·참조본 | `assets/papercraft-day24/{art,reference}` | 같은 경로 |

> 아래 §6·§11의 `work/papercraft-...`는 피클 작업 폴더 기준 표기다.
> 오르카릴스는 같은 파일을 `assets/...`에서 찾는다.

---

## 1. 이 스킬의 경계 (가장 중요)

| 하는 일 | 하지 않는 일 |
| :--- | :--- |
| 원고·삽화·HTML·영상·자막·썸네일 **제작** | 네이버 블로그 **발행**, 유튜브 **업로드** |
| GitHub에 산출물 **푸시**(권한 있을 때) | 승태 님 계정 로그인·결제·비밀번호 입력 |
| `#reels`·`#blog`에 **파일과 경로 전달** | 기존 발행 글·영상 삭제·비공개 전환 |
| 자체 검수 후 전달 | 실명·병원명 노출, 미확인 수치 단정 |

- **발행·업로드는 피클 겅태 전담**이다. 오르카릴스는 파일을 만들고 넘기는 데서 멈춘다.
- API 키·비밀번호·쿠키는 **어떤 파일에도 평문으로 쓰지 않는다**. Typecast 키는
  `work/content-automation-engine/.env.typecast`의 `TYPECAST_API_KEY`를 읽어 쓰고,
  값 자체는 슬랙·문서·보고에 적지 않는다.
- GitHub 푸시 권한이 없으면 **푸시하지 말고** 파일과 희망 경로를 `#reels`에 올린다.
  피클이 대신 올린다.

---

## 2. 하루 타임라인과 역할

| 시각(KST) | 누가 | 무엇을 |
| :--- | :--- | :--- |
| **~06:00** | **오르카릴스** | 오늘 회차 블로그 2편 + 교차편집 영상 3편(KR·EN·JA) + 썸네일 완료 → `#reels`(`C0CKTUB04FP`)에 전달 |
| 06:30 | 피클 겅태 | 전달본 검수(원고·수치·실명·규격·파일 크기) |
| 06:30~ | 피클 겅태 | 네이버 블로그 2편 자동 발행(막히면 `#blog` 백업 세트로 전환) |
| 발행 후 | 피클 겅태 | 영상 3편을 **승태 님께 미리보기로 먼저 보여드리고 컨펌 요청** |
| 컨펌 후 | 피클 겅태 | 컨펌받은 영상만 유튜브 3채널 업로드·AI 고지 '예'·첫 댓글 고정·공개 확인 |
| 그 뒤 | 피클 겅태 | 노션·슬랙 보고, 위젯·GitHub 기록 |

- **06:00까지 전달이 안 되면** 그날은 피클이 직접 제작한다. 늦어질 것 같으면
  **05:30까지 `#reels`에 "지연+예상 시각"을 먼저 알린다**(조용히 넘어가지 않는다).
- **영상은 컨펌 후 업로드** — 피클이 승태 님께 미리보기를 보여드리고 컨펌을 받은 뒤에만 올린다.
  오르카릴스는 업로드하지도, 컨펌을 기다리지도 않는다(다음 회차를 준비한다).
- 새 주제의 영어·일본어판도 **3D를 다시 렌더하지 않는다** — 브리지는 Day 24 무자막 프레임에서 뽑은 것을 매일 그대로 쓰고, 카드·캐릭터 컷·음성만 그 언어·그 주제로 바꾼다.
- 전달 창구는 `#reels`(`C0CKTUB04FP`) 하나다. DM은 긴급 연락용으로만 쓴다.

### 슬랙 채널·멤버 ID

| 이름 | ID | 용도 |
| :--- | :--- | :--- |
| `#reels` | `C0CKTUB04FP` | **제작물 전달 창구(기본)** |
| `#blog` | `C0CP0D4GRPG` | 발행 차단 시 붙여넣기 세트 |
| `#movie` | `C0CM9UASD8E` | 영상 관련 협의 |
| `#pickle-geongtae` | `C0CL0E5LV8R` | 피클·지피티 겅태 협업 기록 |
| 오르카봇 DM | `D0CLMPBRT5J` | 긴급 |
| 오르카릴스 멘션 | `<@U0CMEFMPY2D>` | 공지·요청 |
| 오르카봇(겅태) 멘션 | `<@U0CLG3NKKGE>` | 공지·요청 |

---

## 3. 계정·채널·저장소 (고정값)

| 항목 | 값 |
| :--- | :--- |
| 네이버 블로그 | `https://blog.naver.com/kst104` (아이디 `kst104`) |
| · 대중용 카테고리 | `의학·건강`, **categoryNo 10** |
| · 임상 카테고리 | `임상·전문가 칼럼`, **categoryNo 11** |
| 유튜브 (KR) | `잘.의.정.바` — `UCHhMXW0nECx7N3wFo9TfJAg` |
| 유튜브 (US) | `MedFact Check` — `@medfact_us` / `UC30mp8ZROmrtjdIxfixgfaQ` |
| 유튜브 (JP) | `医療の真実チェック` — `@medfact_jp` / `UCFW94iR02N_NerGTvArhmbg` |
| 크리에이터샵 | `https://cshop.naver.com/geongtae_shop` (닉네임 `겅태`) |
| 노션 콘텐츠 보드 | `32dd0b24-1e9a-4f85-8277-3dfee488a423` |
| 엔진 저장소 | `kst104/github.com-new` (로컬 `work/content-automation-engine`) |
| 임상 위키 | `kst104/wikiwi` |
| 저자 표기 | **`겅태(의학과 경제학에 관심많은)`** — 실명·병원명 절대 금지 |

---

## 4. 회차 폴더 표준 구조

`work/content-automation-engine/content/YYYY-MM-DD-01/` (예: Day 26 = `2026-12-03-01`)

```
YYYY-MM-DD-01/
├── meta.json                     # id·title·keywords·status·channel
├── post.md                       # 대중용 원고
├── clinical/clinical_column.md   # 임상 칼럼 원고
├── images_v2/                    # 삽화 6장 (pub 4 + clin 2), 1200×900
│   └── localized/                # 영·일 영상용 메모지 번역본(있으면)
├── publish/pub.html              # 붙여넣기용 대중용 HTML
├── publish/clin.html             # 붙여넣기용 임상 HTML
├── build_dayNN.py                # md → pub/clin.html 변환(전날 것을 복사해 수정)
├── make_dayNN_illustration.py    # 삽화 생성(scripts/make_paperdoll_illustration.py 사용)
├── build_longNN.py               # KO/EN/JA 대본·테마·보이스·그래픽 데이터
├── build_motionNN.py             # 캐시 재사용 렌더(part/finish/frames)
├── make_thumbs_dayNN_16x9.py     # 16:9 썸네일 3종
└── video/
    ├── hybrid/                   # ★표준 교차편집 산출물
    │   ├── {lang}/bridges/       # 구급차 주행·도착 브리지 5개
    │   ├── {lang}/cards/         # 전환 카드 1~4 + 엔딩 PNG/MP4
    │   ├── {lang}/sect1~4.mp4    # 캐릭터 설명 컷
    │   ├── {lang}/end_mixed.mp4
    │   ├── {lang}/audio_sect*.wav · audio_final.wav · video_merged.mp4
    │   ├── {lang}/times.md       # 세그먼트 시작·끝(설명란 타임스탬프)
    │   └── {lang}/hybrid_{lang}_up.mp4   # 업로드본(≤20MB)
    └── (이전 모션그래픽 산출물: motion_*.mp4 · dayNN_*.srt · tts_* — 참고용)
```

전날 폴더를 통째로 복사해 `NN`·날짜·주제만 바꾸는 것이 가장 빠르고 안전하다.

---

## 5. 블로그 2편 만들기

### 5.1 원고

| 편 | 파일 | 분량·구성 |
| :--- | :--- | :--- |
| 대중용 | `post.md` | 8,000자 안팎, 표 2개 이상, 생활 장면으로 시작 |
| 임상 | `clinical/clinical_column.md` | 감별·기전·처치 중심, 표 2~3개 |

- 둘 다 **전체공개** 전제로 쓴다. 카테고리는 대중용 10, 임상 11.
- 저자 줄: `<b>저자</b>: 겅태(의학과 경제학에 관심많은)`.
- **AI 문체 제거**: `slop-rewrite` 규칙을 적용하고 `slop_report.json` 전 원고 0점을 확인한다.
- 임상 칼럼 참고문헌은 **Tintinalli's Emergency Medicine(9판)의 실제 장·절**,
  질병관리청 지침, 국내 위키 `kst104/wikiwi`를 근거로 적는다. **없는 출처·수치는 쓰지 않는다.**
- 응급 신호(소아 갈비뼈 아래 함몰·빠른 호흡·물도 못 마심, 어르신 열 없이 기운 없음)는
  분명하게, 약물·스테로이드 기간은 단정하지 말고 전문의 진료 필요성과 균형 있게 쓴다.

### 5.2 삽화 6장

- `scripts/make_paperdoll_illustration.py`의 `blog_scene(...)`를 쓰고, 전날
  `make_dayNN_illustration.py`를 복사해 문구만 바꾼다.
- 규격: **1200×900(4:3) PNG**, 배경 `assets/backgrounds/clinic_bg_4x3.png`
  (대형병원 3D 조감도), 검은 테두리 2D 종이인형(`assets/characters/*_transparent.png`),
  오른쪽 위 **노란 메모지 요약 3~5줄**. 그림 안에 긴 문장을 넣지 않는다.
- 배분: **대중용 4장**(`scene1~4`) + **임상 2장**(`c1`, `c2`).
- 캐릭터는 주제에 맞는 환자 1~2명 + 항상 `doctor`(닥터 온).

### 5.3 HTML 2편 (`pub.html` / `clin.html`)

`build_dayNN.py`가 `post.md`·`clinical/clinical_column.md`를 네이버 스마트에디터용
인라인 스타일 HTML로 바꾼다. 지켜야 하는 요소:

1. **저자 박스** — 회색 배경 + 좌측 4px 바, `저자: 겅태(의학과 경제학에 관심많은)`.
2. **본문 스타일** — `font-size:16px; line-height:1.8; color:#334155;`
   소제목 `h2`: `20px bold #1e3a8a`, 좌측 4px `#3b82f6` 바.
3. **표** — `border:1px solid #cbd5e1`, th 배경 `#f1f5f9`.
4. **`💡 오늘의 프롬프트`** — 본문이 끝난 직후, **제품 소개 바로 위**에
   - 제목: `<p style="font-size:30px; font-weight:bold; margin:18px 0 14px 0;">💡 오늘의 프롬프트</p>`
   - 1×1 표, 테두리 `#ff0010`(빨강) 2px, 안에 그날 주제 맞춤 질문 1문장.
5. **제품·제휴** (대중용에만)
   - 상품: 이니스프리 그린티 씨드 히알루론산 보습 속건조 수분크림 80ml · 24,700원
   - 링크: `https://naver.me/5nhmDgab` + `https://cshop.naver.com/geongtae_shop`
   - 고지: `이 포스팅은 네이버 쇼핑 커넥트 활동의 일환으로, 판매 발생 시 수수료를 제공받습니다.`
6. **태그 5개** — 대중용·임상 각각 5개. 예(대중용):
   `#수족냉증원인 #레이노증후군증상 #손발이시린질환 #수족냉증 #레이노현상`
7. **이미지 경로** — `https://raw.githubusercontent.com/kst104/github.com-new/main/content/<회차>/images_v2/<파일>.png`
   (절대 URL). 이미지를 먼저 푸시해야 HTML에서 보인다.

### 5.4 GitHub 푸시와 `htmlpreview` 링크

```bash
cd work/content-automation-engine
# 이미지 → HTML 순서로 커밋해야 raw URL이 살아 있다
git add content/YYYY-MM-DD-01/images_v2 content/YYYY-MM-DD-01/post.md \
        content/YYYY-MM-DD-01/clinical content/YYYY-MM-DD-01/publish \
        content/YYYY-MM-DD-01/build_dayNN.py content/YYYY-MM-DD-01/make_dayNN_illustration.py
git commit -m "content(dayNN): 블로그 2편 원고·삽화·발행 HTML"
git push origin main
git rev-parse --short HEAD      # ← 커밋 SHA를 링크에 박는다
```

붙여넣기용 링크 형식(커밋 SHA 고정):

```
https://htmlpreview.github.io/?https://raw.githubusercontent.com/kst104/github.com-new/<SHA>/content/<회차>/publish/pub.html
https://htmlpreview.github.io/?https://raw.githubusercontent.com/kst104/github.com-new/<SHA>/content/<회차>/publish/clin.html
```

- 링크를 만든 뒤 **실제로 열어** 이미지·표·빨간 박스가 보이는지 확인한다.
- `main` 브랜치 URL은 이후 커밋으로 내용이 바뀌므로, 전달 메시지에는 **SHA 고정 URL**을 쓴다.

### 5.5 `#blog` 붙여넣기 세트 (발행이 막힐 때를 대비해 항상 함께 만든다)

`#blog`(`C0CP0D4GRPG`)에 올릴 메시지 한 덩어리 + 스레드 파일:

```
:pushpin: *YYYY-MM-DD(요일) 『잘.의.정.바』 Day NN — 붙여넣기 발행 세트*

*① 대중용*
제목 : ...
서식 복사(본문+삽화+표) : <htmlpreview 링크>
본문 텍스트 : thread의 `body-pub-YYYYMMDD.txt`
태그 : #... (5개)

*② 임상·전문가 칼럼*
제목 : ...
서식 복사 : <htmlpreview 링크>
본문 텍스트 : thread의 `body-clin-YYYYMMDD.txt`
태그 : #... (5개)

*공통 설정*
카테고리 : 의학·건강(10) / 임상·전문가 칼럼(11) · 전체공개 · 저자 겅태(의학과 경제학에 관심많은)

:bulb: *오늘의 프롬프트*
... (1문장)

*이미지(thread 첨부)*
· dayNN_v2_scene1~4.png (대중용) · dayNN_v2_c1~c2.png (임상)
※ 서식 복사 링크를 열고 Ctrl+A → 스마트에디터에 붙여넣으면 이미지·표·빨간 박스까지 들어갑니다.
```

- 스레드에 `body-pub-*.txt`, `body-clin-*.txt`(마크다운/본문 텍스트)와 삽화 PNG 6장을 올린다.
- 오르카릴스는 이 세트까지 **미리 만들어 두고** `#reels` 전달 메시지에 `#blog` 세트 경로를 적는다.
  실제 `#blog` 게시는 피클이 검수 후 한다(중복 게시 방지).

---

## 6. 영상 3편 만들기 — 표준 교차편집 포맷 (KR·US·JP)

2026-12-03 밤, 승태 님이 Day 24 시범본을 보고 **"이 교차편집을 스킬로 해서 오르카릴스가 이 형식으로 유튜브영상 만들게"**라고 정한 표준이다.
페이퍼크래프트 종이 구급차가 4정류장을 지나가고, 정류장마다 약 1초짜리 `( 원인 )`·`( 진단 )`·`( 치료 )`·`( 예방 · 주의 )` 전환 컷이 끼어들며, 그 사이에 `잘.의.정.바` 종이인형 캐릭터가 설명하는 교차편집이다.

2026-12-04 승태 님 지시로 **한 정거장의 리듬**이 아래 네 단계로 고정됐다(§6.4).

```
구급차 주행 (삐요삐요 사이렌 + 위에서 정거장 표지가 먼저 보임)
   → 정거장 도착·정차 (사이렌 멈춤 · 표지가 '도착'으로 강조되어 어느 정거장인지 확인)
   → 약 1초 글씨 전환 컷 ( ( 원인 ) ~ ( 예방 · 주의 ) )
   → 캐릭터 해설
```

즉 **정거장 표지 → (정차) → 글씨 전환 → 해설** 순서다. 카드가 먼저 나오고 표지가 따라오면 안 된다.

- 참조본: `downloads/2026-12-03-day24-papercraft-hybrid-v2.mp4` (1920×1080·24fps·**2분 13.75초**·15.2MB·-16.1 LUFS)
- **무대 기준(2026-12-04 확정)**: `downloads/2026-12-04-day27-kr-24fps-lowangle-exp.mp4` — Day 27을 24fps·저각도·피사체 1.5배로 다시 만든 실험판(17.3MB). 새 회차는 이 화면을 기준으로 한다(§6.1)
- 12컷 미리보기: `downloads/papercraft-v2-preview.png`
- 조립 스크립트·설명: `work/papercraft-day24/hybrid_v2/build_v2.py`, `work/papercraft-day24/hybrid_v2/README.md`

### 6.1 확정 규격

| 항목 | 값 |
| :--- | :--- |
| 비율·해상도 | **16:9 가로**, 1920×1080 |
| 프레임·코덱 | 24fps, H.264 + AAC 48kHz 스테레오 |
| **기본 무대(마스터)** | `assets/papercraft-v2-24fps/master/` — **진짜 24fps**(1,083프레임, 12fps 업스케일 아님) · **저각도**(주행 피치 37°, 정차 34°) · **피사체 1.5배**(카메라 거리 31, 기존 50) · 1920×1080 · tv(limited)/bt709 |
| 길이 | **2분 10초~2분 50초** (참조본 2:13.75 = 18비트) |
| 업로드 파일 | **20MB 이하** (`hybrid_{lang}_up.mp4`) |
| 라우드니스 | **-16 LUFS · True Peak -1.5dB** (2패스 `loudnorm`) |
| 경계 전환 | 전 구간 **0.45초 크로스디졸브**(영상 `xfade` + 오디오 등출력 페이드) |
| 전환 카드 | 카드 클립 **1.95초** → 앞뒤 디졸브를 빼면 완전히 보이는 구간 **약 1.05초** |
| 캐릭터 컷 | 1섹션 4~7비트, 비트 사이 0.32초, 섹션 앞 0.38초 리드인, 끝 0.85초 |
| 배경음 | 카드 구간에 페이퍼 앰비언스(`work/papercraft-day24/audio/paper.wav`)를 옅게 |
| 썸네일 | 16:9 1920×1080 PNG, 2MB 이하, 언어별 1장 |
| 자막 | 화면에 굽는다(브리지 drawtext + 캐릭터 컷 caption). 별도 `.srt`는 선택 |
| 정거장 표지 | 화면 **우상단** 종이 팻말 `정거장 N · 원인`(EN `Stop N · Cause`, JA `停留所N · 原因`). 주행 시작과 함께 0.55초 페이드 인 → 도착 0.10초 전에 오렌지 테두리 + `도착` 꼬리표로 강조(0.10초 크로스페이드) → 카드로 넘어가며 0.32초 페이드 아웃 |
| 사이렌 | `work/papercraft-day24/audio/siren.wav`(6초 루프 · 950↔700Hz 2톤 · **-23 LUFS**). 주행 내내 볼륨 0.9로 깔고 **도착 0.62초 전부터 페이드아웃 → 정차 시 무음** |

- 승태 님이 영상 길이를 **3분 이상**으로 다시 지정하면, 13세그먼트 구조는 그대로 두고 캐릭터 섹션 비트를 22~26개로 늘려 채운다.

### 6.2 구성 순서 (고정)

| # | 세그먼트 | 내용 | 참조본 시간(초) |
| :--- | :--- | :--- | :--- |
| 1 | `bridge_op` | 오프닝 — 구급차 출발, 마을 팝업 | 0.00–14.63 |
| 2 | `card1` | **( 원인 )** 전환 컷 | 14.18–16.13 |
| 3 | `sect1` | 캐릭터 설명 — 원인 | 15.68–35.35 |
| 4 | `bridge_b12` | 구급차 주행 1→2 | 34.90–39.44 |
| 5 | `card2` | **( 진단 )** | 38.99–40.94 |
| 6 | `sect2` | 캐릭터 설명 — 진단 | 40.49–61.66 |
| 7 | `bridge_b23` | 주행 2→3 | 61.21–65.63 |
| 8 | `card3` | **( 치료 )** | 65.18–67.13 |
| 9 | `sect3` | 캐릭터 설명 — 치료 | 66.68–97.93 |
| 10 | `bridge_b34` | 주행 3→4 | 97.48–102.19 |
| 11 | `card4` | **( 예방 · 주의 )** | 101.74–103.69 |
| 12 | `sect4` | 캐릭터 설명 — 예방·주의 | 103.24–117.20 |
| 13 | `end_mixed` | 병원 도착 + 엔딩 카드(0.9초 디졸브로 덮음) | 116.75–133.75 |

- 브리지(주행) 안의 순서도 고정이다: **표지 페이드 인 + 사이렌 → 도착·정차(사이렌 정지, 표지 '도착' 강조) → 카드**. 카드가 뜨는 순간 시청자는 이미 어느 정거장인지 알고 있다(§6.4).
- 카드에는 `정류장 N` + 라벨 + 그 챕터의 한 줄 제목·부제를 넣는다(상단에 `Day NN · 주제`).
- 엔딩 카드는 `오늘의 결론` 2줄 + `잘.의.정.바였습니다` + `다음 편 · …`.
- 정류장 순서·카메라 이동·구급차 경로는 매일 같다. **바뀌는 것은 그날 주제의 글·음성·아트뿐**이다.

### 6.3 재사용 자산 (경로 고정)

> 기본 마스터는 **`assets/papercraft-v2-24fps/…`**, 조립 도구는 **`assets/papercraft-day24/…`**다
> (§0 대응표). 아래 표는 피클 작업 폴더 기준이며 파일 이름·하위 구조는 같다.

| 자산 | 경로 | 쓰임 |
| :--- | :--- | :--- |
| 조립 스크립트 | `work/papercraft-day24/hybrid_v2/build_v2.py` | `cards` `sect N` `endcard` `assemble` (브리지는 `signs_v2.py`) |
| 조립 설명 | `work/papercraft-day24/hybrid_v2/README.md` | 세그먼트 타임코드·인수인계 메모 |
| **무자막 마스터 클립(기본)** | `work/papercraft-v2-24fps/master/bridge_{op,b12,b23,b34,end}.mp4` | **24fps·저각도·1.5배 원본**. 글자·표지·사이렌이 전혀 없고 페이퍼 앰비언스만 깔려 있다. 브리지는 여기서 나온다(3D 재렌더 없음) |
| 정거장 표지·사이렌 생성 | `work/papercraft-v2-24fps/signs_v2.py` (+ `signs.py`) | 마스터 클립 위에 표지 판·사이렌을 얹어 `bridges/{lang}/` 생성 |
| 사이렌 음원 | `work/papercraft-v2-24fps/siren.wav` | 6초 루프 2톤 삐요삐요 · -23 LUFS. 생성기 `work/papercraft-day24/tools/make_siren.py` |
| 표준 브리지 산출 | `work/papercraft-v2-24fps/bridges/{ko,en,ja}/` | 표지·사이렌이 들어간 브리지 5개(회차 폴더로 복사해 쓴다) |
| 페이퍼크래프트 무대 | `work/papercraft-v2-24fps/scene.js` + `timeline.js` + `harness.js` + `lib/` | 고정 무대. **다시 렌더할 때만** 쓴다 |
| 3D 아트(참고) | `work/papercraft-day24/art/memo1~4.png`, `title.png`, `end.png` | 씬이 불러오기만 하고 화면에 그리지 않는다. 바꿀 필요 없음 |
| 한국어 음성 | `work/papercraft-day24/audio/beat01~18.mp3` | Day 24 Typecast 캐시(다른 주제는 새로 합성) |
| 앰비언스 | `work/papercraft-day24/audio/paper.wav` | 카드 구간 배경 |
| 완성 참조본 | `downloads/2026-12-03-day24-papercraft-hybrid-v2.mp4` | 규격·길이·톤 기준 |

- 브리지 고정 구간(초): `op 0.00–14.60`, `b12 34.60–39.10`, `b23 60.60–64.95`, `b34 96.70–101.40`, `end 115.20–132.18`.
  이 값은 `timeline.js`의 정류장 시각에서 나온다. 정류장 시각을 바꾸지 않는 한 그대로 쓴다.
- 브리지 5개는 **마스터 클립을 그대로 쓰거나 표지·사이렌만 얹으면 된다.** 3D 재렌더도, 프레임 추출도 없다.
  **표준 브리지는 `python3 signs_v2.py ko`로 만든다(§6.4).** 아래는 마스터 클립에서 `b12`를 그대로 꺼내 쓰는 예(표지·사이렌 없이):

```bash
cd work/papercraft-v2-24fps
cp master/bridge_b12.mp4 bridges_NN/bridge_b12.mp4          # 앰비언스까지 들어 있어 그대로 합성된다
python3 signs_v2.py ko --only b12                            # 표지·사이렌을 얹으려면 이 한 줄
```

  마스터 클립은 이미 1920×1080·24fps·tv(limited)·bt709로 인코딩돼 있어 업스케일·unsharp이 필요 없다.
  **브리지에도 오디오 트랙이 반드시 있어야 한다** — `assemble`이 세그먼트마다 오디오를 읽으므로 무음 트랙이라도 없으면 합성에서 멈춘다. 마스터 클립에는 `paper.wav` 앰비언스(볼륨 1.6, 앞뒤 페이드)가 이미 들어 있다.

### 6.4 정거장 표지·사이렌 브리지 (2026-12-04 확정 — 24fps 저각도 마스터 기준)

브리지는 **데모 클립을 자르지 않고**, `master/`의 무자막 24fps 마스터 클립 위에 표지 판과
사이렌을 얹어 만든다. 생성 스크립트는 `work/papercraft-v2-24fps/signs_v2.py`(표지 판은 `signs.py`)다.
3D 재렌더도, 프레임 추출도 없다 — **같은 마스터 클립을 ko·en·ja가 그대로 재사용**하고 표지 글자만 바뀐다.

```bash
# 오르카릴스(GitHub 클론)                          # 피클 작업 폴더
cd assets/papercraft-v2-24fps                     # cd work/papercraft-v2-24fps/pkg
python3 signs_v2.py ko     # -> bridges/ko/bridge_{op,b12,b23,b34,end}.mp4 (+ bridges/ko/signs/*.png)
python3 signs_v2.py en
python3 signs_v2.py ja
cd ../papercraft-day24/hybrid_v2                  # 조립은 이 스크립트로
python3 build_v2.py assemble ../../papercraft-v2-24fps/bridges/ko   # 표지·사이렌 브리지로 최종 합성
```

- `signs_v2.py` 옵션: `--only b23`(한 구간만), `--crf 20`(기본), `--signs-only`(표지 PNG만 다시).
- 브리지 5개는 **회차마다 다시 만들 필요가 없다.** 정거장 시각(`timeline.js` `stations[].start`)이나
  표지 문구(`signs.py` `WORDS`)를 바꿀 때만 다시 돌린다. 표지·사이렌이 없는 `end`는 마스터 클립을 그대로 써도 된다.
- 이미 만들어 둔 브리지는 회차 폴더에 복사해 두고, 새 회차는 복사본을 쓴다(마스터는 건드리지 않는다).
- `build_v2.py endcard`·`assemble`에 브리지 폴더를 넘기지 않으면 `bridges_signed/{lang}`(옛 경로)이 없을 때
  `papercraft-v2-24fps/bridges/{lang}`를 자동으로 찾는다. 그래도 경로를 명시하는 쪽이 안전하다.

| 요소 | 규칙 |
| :--- | :--- |
| 정거장 표지 | 화면 **우상단** 종이 팻말 한 장. `정거장 1 · 원인` / `Stop 2 · Diagnosis` / `停留所4 · 予防・注意` 처럼 그 언어 표기. 패널 폭은 글자에 맞춰 자동(`_fit`, 최대 76px). 주행 시작과 함께 0.55초 페이드 인 → **도착 0.10초 전**에 오렌지 테두리 + `도착`/`ARRIVED`/`到着` 꼬리표로 강조(강조판은 0.10초만 겹쳐 바꿔 끼운다 — 길게 겹치면 반투명으로 흐려진다) → 카드로 넘어가며 0.32초 페이드 아웃 |
| 사이렌 | `siren.wav`(6초 루프, 950↔700Hz 2톤, -23 LUFS)를 브리지 내내 볼륨 0.9로 깔고, **도착 0.62초 전부터 페이드아웃해 정차 순간 무음**. `amix normalize=0` + `alimiter 0.95`로 앰비언스와 섞는다 |
| 앰비언스 | 마스터 클립에 `paper.wav` 볼륨 1.6이 이미 들어 있다(정차 뒤 카드 전까지 이 소리만 남아 자연스러운 숨이 생긴다). `signs_v2.py`는 앰비언스를 다시 깔지 않고 사이렌만 더한다 |
| 표지·사이렌 없는 구간 | `end`(병원 도착·엔딩)만 앰비언스만 쓴다 — 정거장 4개(1~4)에만 표지·사이렌 |
| 위치 선정 이유 | 표지를 우상단에 두는 이유는 b34(병원으로 가는 구간)에서 병원 건물이 화면 **왼쪽·중앙 상단**을 차지해, 중앙 상단에 두면 건물을 가리기 때문이다. 네 구간 모두 우상단이 비어 있다 |

브리지 안 시각(초)은 `timeline.js`의 `stations[].start`에서 자동 계산된다. 정거장 시각을 바꾸면 표지·사이렌도 따라 움직인다.

| 브리지 | 길이 | 도착 | 표지 등장 | 사이렌 무음 |
| :--- | :--- | :--- | :--- | :--- |
| `op` | 14.58 | 13.95 | 6.25 | 13.95 |
| `b12` | 4.50 | 3.66 | 0.05 | 3.66 |
| `b23` | 4.38 | 3.47 | 0.05 | 3.47 |
| `b34` | 4.71 | 3.59 | 0.05 | 3.59 |
| `end` | 16.96 | — | 없음 | 없음 |

- `op`만 표지를 도착 7.7초 전에 띄운다(마을·타이틀을 먼저 보여 주고, 주행 후반에 "지금 원인 정거장으로 간다"를 각인). 짧은 `b12`·`b23`·`b34`는 컷과 동시에 표지가 떠야 한다 — 그래야 캐릭터 해설이 끝난 뒤 어느 정거장으로 가는지가 먼저 읽힌다.
- 확인(눈과 귀로 한 번씩). 아래 예는 `b23`(길이 4.35초 · 도착 3.47초):

```bash
# ① 표지가 보이는 프레임(도착 직전 · 도착 0.10초 전에 오렌지 강조 + '도착' 꼬리표)
/workspace/.local/bin/ffmpeg -y -ss 3.7 -i bridges/ko/bridge_b23.mp4 -frames:v 1 chk_b23.jpg
# ② 주행 중에는 사이렌이 (-24 LUFS), 정차 뒤에는 무음(-70 LUFS 바닥)
/workspace/.local/bin/ffmpeg -hide_banner -ss 0.8 -t 0.6 -i bridges/ko/bridge_b23.mp4 \
  -af ebur128 -f null /dev/null 2>&1 | grep "I:" | tail -1    # -23.7 LUFS
/workspace/.local/bin/ffmpeg -hide_banner -ss 3.5 -t 0.6 -i bridges/ko/bridge_b23.mp4 \
  -af ebur128 -f null /dev/null 2>&1 | grep "I:" | tail -1    # -70.0 LUFS (무음)
```

- 사이렌 자체를 다시 만들려면 `python3 work/papercraft-day24/tools/make_siren.py` (6초 루프, LUFS 자동 보정). 브리지에 얹는 볼륨은 `signs_v2.py` `volume=0.9`다.
- 다른 주제·다른 회차도 **표지 문구만 바뀐다**: `signs.py`의 `WORDS`(원인·진단·치료·예방·주의)를 그날 챕터명으로 고치면 된다(그 뒤 `signs_v2.py` 재실행).
- 표지 모양·위치 기준 이미지: `docs/jal-ui-jeong-ba-stop-sign-siren.jpg`(정거장 1~4 정차 장면 4컷) ·
  움직이는 예: `downloads/2026-12-04-stop-sign-siren-preview.mp4`(22.7초).

### 6.5 하루 제작 순서 (새 주제로 한 회차)

1. **회차 폴더**: `hybrid_v2/`를 복사해 `hybrid_{NN}/`(NN = Day)로 만든다. `build_v2.py` 상단의 `CARDS`·`SECTIONS`와 `cards.json`을 그날 것으로 바꾼다.

   - 경로 상수는 더 이상 `build_v2.py`에 없다 — `papercraft_cfg.py`가 저장소 안에서 자동으로 찾는다(필요하면 `FFMPEG`·`PAPERCRAFT_FONT`·`PAPERCRAFT_ENGINE`·`PAPERCRAFT_OUT` 환경변수).
   - 카드·엔딩 문구는 **`cards.json`에 넣는 것을 권장**한다(코드 수정 없이 `--lang ko|en|ja`). 상단 `Day NN · 주제`는 `header`, 하단 `자세한 칼럼은 댓글 참조`·`잘.의.정.바`·`정류장 N`은 `build_v2.py`의 `LABELS`가 언어별로 자동 처리한다.
   - 표지·사이렌 브리지는 `signs_v2.py`가 `papercraft-v2-24fps/bridges/{lang}/`에 만든다(경로 상수 바꿀 필요 없음).
2. **브리지 5개**: `python3 signs_v2.py ko`(그날 언어별로 `en`·`ja`) — 24fps 저각도 마스터 클립 위에 **정거장 표지와 사이렌을 자동으로 얹는다(§6.4)**. 3D 렌더는 없다. 마스터 클립은 저장소 `master/`에 있으니 정거장 시각이나 표지 문구를 바꿀 때만 다시 뽑는다. 엔딩(`endcard`)과 합성(`assemble`)은 `bridges/{lang}/bridge_end.mp4`를 읽는다.
3. **전환 카드**: `python3 build_v2.py cards [--spec cards.json] [--lang ko|en|ja]` — 문구는 `cards.json`(없으면 `CARDS`), 상단 `Day 24 · 소아 고열과 열성경련`은 `cards.json`의 `header`.
4. **캐릭터 컷**: `python3 build_v2.py sect 1|2|3|4` — `SECTIONS`의 `chapter`·`caption`·`badge`·`memo`와 `audio`를 그날 원고 18비트로 바꿔다.
5. **엔딩·합성**: `python3 build_v2.py endcard ../../papercraft-v2-24fps/bridges/ko` → `python3 build_v2.py assemble ../../papercraft-v2-24fps/bridges/ko`(언어별로 그 브리지 폴더를 넘긴다). 결과는 `out/hybrid_{lang}.mp4`.
6. **경량본**: 20MB를 넘으면 6.8의 재인코딩을 한다. 업로드 파일 3개는 `content/YYYY-MM-DD-01/video/hybrid/{ko,en,ja}/`로 복사해 회차 폴더에 남긴다.

```bash
cd assets/papercraft-v2-24fps            # 1) 브리지 5개(표지+사이렌) — 언어별로, 필요할 때만
python3 signs_v2.py ko
cd ../papercraft-day24/hybrid_NN         # (피클 작업 폴더: work/papercraft-day24/hybrid_NN)
python3 build_v2.py cards --lang ko
for n in 1 2 3 4; do python3 build_v2.py sect $n; done
python3 build_v2.py endcard ../../papercraft-v2-24fps/bridges/ko
python3 build_v2.py assemble ../../papercraft-v2-24fps/bridges/ko   # xfade 0.45 + 등출력 오디오 + -16 LUFS 2패스
```

- `build_v2.py bridges`는 Day 24 데모에서 **한국어 자막이 박힌** 참조 클립을 다시 만드는 명령이다(참조 재현용). 새 회차·다른 언어의 브리지는 `signs_v2.py`로 뽑는다(§6.4).

- `assemble`은 `video_merged.mp4` → `audio_final.wav` → `OUT`(최종 MP4) 순으로 만든다. 실행 로그의 `segments:` 목록이 그날의 세그먼트 길이이므로 `times.md`에 옮겨 적어 전달한다.
- 섹션 렌더는 Typecast 캐시(`audio/beat*.mp3`)를 재사용하므로, 같은 음성이면 몇 번을 다시 렌더해도 타이밍이 같다.

### 6.6 다국어 현지화 (한·영·일)

| 바꿀 것 | 한국어 `잘.의.정.바` | 영어 `MedFact Check` | 일본어 `医療の真実チェック` |
| :--- | :--- | :--- | :--- |
| 브리지 | 마스터 클립 + 한국어 표지(`signs_v2.py ko`) | 마스터 클립 + 영어 표지(`signs_v2.py en`) | 마스터 클립 + 일본어 표지(`signs_v2.py ja`) |
| 전환 카드 | `( 원인 ) ( 진단 ) ( 치료 ) ( 예방 · 주의 )` | `( CAUSE ) ( DIAGNOSIS ) ( TREATMENT ) ( PREVENTION )` | `( 原因 ) ( 診断 ) ( 治療 ) ( 予防・注意 )` |
| 정거장 표지 | `정거장 1 · 원인` · 꼬리표 `도착` | `Stop 1 · Cause` · `ARRIVED` | `停留所1 · 原因` · `到着` |
| 상단·하단 문구 | `잘.의.정.바` · `자세한 칼럼은 댓글 참조` | `MedFact Check` · `Full column in the comments` | `医療の真実チェック` · `詳しいコラムはコメント欄` |
| 캐릭터 컷 테마 | `set_theme(title="잘못된 의료 정보 바로잡기")` | brand `MedFact Check`, footer `MedFact Check · Full column linked in the comments` | brand `医療の真実チェック`, footer `医療の真実チェック · 詳しいコラムはコメント欄` |
| 음성 | 한국어 7인(6.7) | Doug·Dylan·Paige | Kenta·Ryouta·Haruna |
| 응급·단위 | 119 · 섭씨 | **911 · 화씨(°F)** | **119 · 섭씨(°C)** |
| 엔딩 | `잘.의.정.바였습니다` | `This was MedFact Check.` | `医療の真実チェックでした。` |

- **확인된 사실**: 마스터 클립에는 글자가 전혀 없다(정류장 표지도 숫자만). 씬은 `art/memo1~4`를 불러오기만 하고 그리지 않는다. 그래서 영어·일본어 브리지도 **3D 재렌더 없이 같은 마스터 클립 위에** 그 언어 표지만 얹으면 된다.
- 한국어 브리지에 한국어 표지가 박혀 있으니 **영어·일본어에는 절대 쓰지 않는다**. 언어별로 `python3 signs_v2.py {ko,en,ja}`를 각각 돌려 표지가 그 언어로 구워진 폴더를 쓴다.
- 시간이 없을 때의 차선책: 브리지에 자막을 굽지 않고(설명은 캐릭터 컷이 한다) 카드·캐릭터 컷·음성만 현지화한다. 이 경우 전달 메시지에 **"브리지 자막 없음"**이라고 적는다.
- 폰트: `/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf` 하나로 한·영·일이 모두 찍힌다(한자·가나 포함). 다른 환경에서는 `PAPERCRAFT_FONT`에 Noto Sans CJK 경로를 넘긴다(`papercraft_cfg.py`·`engine/paperdoll_video_engine.py`가 자동으로 찾기도 한다).

### 6.7 음성 (Typecast `ssfm-v31`)

키: `work/content-automation-engine/.env.typecast`의 `TYPECAST_API_KEY` (값은 파일에 쓰지 않는다).
한국어 설정: `work/content-automation-engine/assets/characters/voices.json`.

| 역할 | 캐릭터 | voice_id | tempo |
| :--- | :--- | :--- | :--- |
| `doctor` | 닥터 온 | `tc_69fc0cff784968297fb45daa` | 1.05 |
| `adult_man` | 보람 | `tc_6a3350f8e5a50a4abe948fa8` | 1.05 |
| `adult_woman` | 가온 | `tc_692799c46508f6b9468c54c7` | 1.05 |
| `boy` | 몽이 | `tc_69c1f8e4f8842d80fbe7fa4f` | 1.00 |
| `girl` | 콩이 | `tc_6699eb5749dfac016c29445c` | 1.00 |
| `grandpa` | 느티 | `tc_675a73eb789ff3ea6cc80235` | 0.98 |
| `grandma` | 포근 | `tc_60ad0841061ee28740ec2e1c` | 0.98 |

영어(US): `doctor` Doug `tc_67edd8ff659e800a322a5877`, `adult_man` Dylan
`tc_672c5f5ce59fac2a48faeaee`, `adult_woman` Paige `tc_6763aa9308bfb62a22f42f3d` (tempo 1.06).

일본어(JP): `doctor` Kenta Yoshida `tc_62a8974c6fe31dc29ac53b0d`, `adult_man`
Ryouta Takahashi `tc_62baac31e1c614d37b9160e3`, `adult_woman` Haruna Suzuki
`tc_62b17ef6695ad26f7fb8e7f3` (tempo 1.05).

- **재렌더 시 음성을 다시 부르지 않는다.** `audio/beat_NN.mp3`·`tts_{lang}/beat_NN.wav`가 있으면 그대로 쓴다.
- 동시 호출 5건 제한 — 비트를 순차로 합성한다.
- 숫자는 TTS 오독을 막기 위해 발음대로 적는다(`2` → `두`, `3주` → `삼 주`; 영어 `911` → `nine one one`).

### 6.8 20MB 경량본

```bash
cd work/papercraft-day24/hybrid_NN
/workspace/.local/bin/ffmpeg -y -i hybrid_ko.mp4 -c:v libx264 -preset slow -crf 29 \
  -maxrate 1050k -bufsize 2300k -pix_fmt yuv420p -g 48 \
  -c:a aac -b:a 96k -movflags +faststart hybrid_ko_up.mp4
ls -la hybrid_ko_up.mp4     # 20MB 이하 확인
```

- 참조본은 CRF29·1050k로 2:13을 15.2MB로 만들었다. 자막이 뭉개지지 않는지 프레임을 한 장 뽑아 눈으로 본다.
- 이전 모션그래픽 원본은 `-crf 26 -b:a 112k`로도 20MB 아래로 내려간다.

### 6.9 자막·타임스탬프

- 화면 자막은 브리지 drawtext + 캐릭터 컷 caption으로 굽는다. 언어별로 그 언어의 문장을 넣는다.
- 유튜브 설명란 타임스탬프는 `times.json`(세그먼트 시작·끝)에서 그대로 뽑는다:
  `(원인) 0:14 · (진단) 0:39 · (치료) 1:05 · (예방·주의) 1:41 · 결론 1:57`.
- 별도 `.srt`가 필요하면 각 섹션 비트 시각(리드인 0.38 + 비트 길이 + 0.32)을 세그먼트 시작에 더해 만든다.

### 6.10 썸네일 3종

- `make_thumbs_dayNN_16x9.py`(전날 복사) → `downloads/thumb-dayNN-{kr,us,jp}-16x9.png`.
- 1920×1080 PNG, 2MB 이하. 왼쪽 어둡게 + 오른쪽 캐릭터, 문구 3~5단어.
- KR: 주제 + 결론 / US: 영어 문구 / JP: 일본어 문구. **얼굴·손 사진이 있으면 클릭률이 올라간다.**

### 6.11 교차편집 검수 포인트

- [ ] 전환 카드가 완전히 보이는 구간이 **1초 이상**인가(1.95초 클립 − 0.45초×2)
- [ ] **각 브리지에서 정거장 표지가 먼저 보이고**, 정차 시 '도착' 강조로 바뀌는가(언어·숫자 맞음)
- [ ] **사이렌이 주행 중에만 울리고 정차 시점에 멈추는가**(카드 구간까지 남지 않는가)
- [ ] 0.45초 디졸브 경계에 검은 화면·겹침·튐이 없는가
- [ ] 오디오 경계에서 음량이 튀지 않는가(등출력 크로스페이드)
- [ ] 엔딩 카드가 병원 지붕 글씨를 덮어 읽히는가
- [ ] 영상 길이 = 오디오 길이(-shortest), -16 LUFS
- [ ] 브리지에 그 언어의 자막·메모만 보이는가(한국어 잔재 확인)

---

## 7. `#reels` 전달 형식 (이대로 보내면 피클이 바로 검수한다)

```
:clapper: *YYYY-MM-DD(요일) 『잘.의.정.바』 Day NN 사전 제작 완료* — 06:00 전달

*■ 블로그 2편*
· 대중용: <제목> / 카테고리 의학·건강(10) / 태그 5개
· 임상: <제목> / 카테고리 임상·전문가 칼럼(11) / 태그 5개
· 원고: `content/YYYY-MM-DD-01/post.md`, `clinical/clinical_column.md`
· 삽화 6장: `images_v2/…` (pub 4 · clin 2)
· HTML: `publish/pub.html`, `publish/clin.html`
· GitHub: `<SHA>` / htmlpreview: <pub 링크> · <clin 링크>
· #blog 세트: `…` (본문 텍스트·이미지 포함)

*■ 교차편집 영상 3편 (16:9 · 24fps · 0.45초 디졸브 · 약 2:15)*
· 구조: 구급차 출발(삐요삐요 사이렌 + 우상단 정거장 표지) → 정차(사이렌 정지·표지 '도착') → (원인) 카드 → 캐릭터 → 주행+표지 → (진단) → 캐릭터 → 주행+표지 → (치료) → 캐릭터 → 주행+표지 → (예방·주의) → 캐릭터 → 병원 도착 엔딩 카드
· KR 잘.의.정.바: `video/hybrid/ko/hybrid_ko_up.mp4` (참조본 2:13.75 · 15.2MB)
· US MedFact Check: `video/hybrid/en/hybrid_en_up.mp4` (약 2:13 · 20MB 이하)
· JP 医療の真実チェック: `video/hybrid/ja/hybrid_ja_up.mp4` (약 2:13 · 20MB 이하)
· 언어별 브리지·카드·섹션: `video/hybrid/{lang}/` · 세그먼트 타임코드 `times.md`
· 자막: 화면에 굽음(브리지 drawtext + 캐릭터 컷 caption)
· 썸네일: `downloads/thumb-dayNN-{kr,us,jp}-16x9.png`
· 제목·설명·해시태그 초안: `video/youtube-dayNN.md`
· 미리보기 그리드: `downloads/dayNN-hybrid-preview.png` (12컷)

*■ 검수 메모*
· 확인한 것: 실명 0건 / 출처 없는 수치 0건 / 20MB 이하 / 카드 노출 1초 이상 / -16 LUFS / 정거장 표지·사이렌 정상(정차 시 무음)
· 남은 위험: <있으면 적는다>
```

- 파일은 경로만 적어도 되고, 피클이 접근할 수 없으면 **slack upload로 첨부**한다
  (영상은 20MB 이하 업로드본, 썸네일은 원본).
- **영상은 바로 올리지 않는다.** 승태 님 컨펌 전에는 파일·경로 전달까지만 한다.
- 유튜브 제목·설명 초안은 채널별로 함께 준다(피클이 그대로 쓰거나 다듬는다):
  - 제목 예: `손끝이 하얗게 변했다가 파래진다면, 추위 탓만은 아닙니다`
  - 설명: 한 줄 요약 → 씬 타임스탬프 → 블로그 링크 + 크리에이터샵 + 고지 → 해시태그 10~15개

---

## 8. 전달 전 자체 검수 체크리스트

**블로그**
- [ ] 저자 `겅태(의학과 경제학에 관심많은)` / 실명·병원명 0건
- [ ] 대중용 8,000자 안팎, 표 2개 이상 / 임상 인용 실제 장·절
- [ ] 삽화 6장(4+2), 1200×900, 노란 메모지 문구가 그림 밖으로 넘치지 않음
- [ ] `💡 오늘의 프롬프트` 30px 굵은 제목 + `#ff0010` 2px 표, 제품 소개 **바로 위**
- [ ] 쇼핑 커넥트·크리에이터샵 링크 + 수수료 고지
- [ ] 태그 각 5개 / 전체공개 전제
- [ ] htmlpreview 링크가 실제로 열리고 이미지·표가 보임
- [ ] `slop_report.json` 0점

**영상(교차편집)**
- [ ] 16:9 1920×1080 · 24fps · 2분 10초~2분 50초 · H.264+AAC
- [ ] 업로드본 20MB 이하 / -16 LUFS · True Peak -1.5dB
- [ ] 전환 카드(`(원인)`~`(예방·주의)`)가 1초 이상 보임 / 0.45초 디졸브에 검은 화면·겹침 없음
- [ ] 카드 → 캐릭터 → 주행 순서가 13세그먼트 표와 일치
- [ ] 캐릭터 입 위치 정상, 비트 경계 검은 화면 없음
- [ ] 오디오 길이 = 영상 길이, 경계 음량 튐 없음
- [ ] 엔딩 카드가 병원 지붕 글씨를 덮음
- [ ] 하단 고정 문구가 언어별로 맞음
- [ ] 썸네일 16:9 2MB 이하, 문구 3~5단어
- [ ] US 911·화씨 / JP 119·섭씨 현지화 / 브리지 한국어 잔재 없음(또는 차선책 명시)

---

## 9. 지키는 선

- **업로드·발행 금지** — 오르카릴스는 만들고 넘긴다. 유튜브·네이버·인스타에 직접 올리지 않는다.
- **실명·병원명 금지** — 채널 브랜드만 노출.
- **시크릿 금지** — API 키·비밀번호·쿠키를 파일·슬랙·보고에 쓰지 않는다.
- **의료 표현** — 응급 신호는 분명하게, 약물·기간은 단정하지 않는다. 출처 없는 유병률·수치 금지.
- **기존 산출물 삭제·비공개 전환 금지** — 피클이 한다.
- **표준은 교차편집** — 2026-12-03 밤 승태 님이 승인한 페이퍼크래프트 × 캐릭터 교차편집이
  기본 형식이다. 이전 모션그래픽 형식은 승태 님이 다시 요청할 때만 쓴다.
- **컨펌 전 업로드 금지** — 영상은 승태 님께 미리보기로 보여드리고 컨펌을 받은 뒤에만
  유튜브에 올린다(업로드는 피클 담당).
- **하루 1회차** — 같은 날 대화 오더로 이미 제작했으면 중복 제작하지 않는다.
- 발행·업로드 규칙(전체공개, AI 고지 '예', 첫 댓글 `https://blog.naver.com/kst104` 고정,
  아동용 아님)은 **피클이 적용**하지만, 오르카릴스는 그 전제에 맞는 산출물을 만든다.

---

## 10. 자주 나는 문제

| 증상 | 원인 | 해결 |
| :--- | :--- | :--- |
| 인포그래픽 위에 흰 카드가 덮임 | 같은 비트에 `illust` 잔존 | `attach_graphics`에서 `pop("illust")` |
| 글자가 카드 밖으로 넘침 | 박스 비율 ≠ 디자인 비율 | 디자인 좌표 → `min(bw/dw, bh/dh)` 비율 유지 |
| 삽화 상단 제목 잘림 | `cover_crop` 기본 bias | 삽화 카드는 `bias=0.1` |
| 업로드가 28%에서 멈춤 | 20MB 초과 | 교차편집은 CRF29·1050k, 모션그래픽은 CRF26·112k |
| 자막이 영상보다 김 | 마지막 큐 계산 오류 | `write_srt` 타임라인 재확인, 영상 길이와 비교 |
| 영상이 2분 10초 미만 | 비트 부족 | 비트 18개 이상, 비트당 2줄 이내로 보강 |
| 전환 카드가 1초도 안 보임 | 카드 클립이 1.95초보다 짧음 | 카드 1.95초 유지(디졸브 0.45×2 제외) |
| 영어·일본어판 브리지에 한국어 표지가 보임 | `bridges/ko`(한국어 클립)를 그대로 씀 | `python3 signs_v2.py en`(또는 `ja`)로 언어별 브리지를 새로 만든다 |
| 영상 경계에서 음량이 튐 | 단순 concat | `assemble`의 등출력 크로스페이드 사용 |
| 최종 파일이 20MB 초과 | CRF16 마스터 | CRF29·1050k로 재인코딩 |
| 영어·일본어에서 숫자 오독 | 현지 표기 미변환 | 911/119, 화씨/섭씨, 단위·기관명 현지화 |
| 정거장 표지가 안 보임 | 표지 없는 마스터 클립을 그대로 씀 | `python3 signs_v2.py ko`로 표지·사이렌을 얹은 `bridges/{lang}/`를 쓴다 |
| 영상이 예전처럼 거칠다(움직임이 끊김) | 12fps 업스케일 브리지를 씀 | `master/`의 24fps 클립을 쓴다. `video: 24fps·1080p·tv` 확인(`ffmpeg -i`) |
| 구급차·건물이 작게 보임 | 카메라 거리 50(구 마스터) 구도 | `master/`는 거리 31·피치 37°/34°(1.5배). 구도를 바꾸려면 `scene.js` 수정 후 재렌더(README) |
| 사이렌이 카드 구간까지 남음 | `timeline.js` 정거장 시각과 브리지 구간이 안 맞음 | `signs_v2.py`로 브리지 재생성(도착−0.62s 페이드아웃 자동), 프레임으로 정차 시점 확인 |
| 사이렌이 너무 큼/작음 | 브리지 믹싱 볼륨 | `signs_v2.py`의 `volume=0.9` 조절. 음원 자체는 `tools/make_siren.py`가 -23 LUFS로 고정 |
| 표지 글자가 패널 밖으로 넘침 | 라벨이 길어짐(EN Prevention·JA 予防・注意) | `signs.py` `_fit`이 자동 축소(76→42px). 임의로 폰트를 키우지 않는다 |
| 표지가 도착 때 흐려짐 | 강조판을 길게 크로스페이드함 | `signs.py`의 강조 크로스페이드 0.10초 유지(둘 다 반투명이면 표지가 비쳐 보인다) |
| 표지가 병원 건물을 가림 | 표지를 중앙 상단에 둠 | 표지는 **우상단** 고정(§6.4) |
| 사이렌이 너무 큼/작음 | 브리지 믹싱 볼륨 | `signs.py`의 `volume=0.9` 조절. 음원 자체는 `tools/make_siren.py`가 -23 LUFS로 고정 |

---

## 11. 참고 문서·자산 경로

> **오르카릴스는 GitHub 클론 기준 경로를 쓴다**(§0). 아래 "피클 작업 폴더" 열은 피클 환경 기준이다.

| 용도 | GitHub 클론 | 피클 작업 폴더 |
| :--- | :--- | :--- |
| **24fps 마스터 안내** | `assets/papercraft-v2-24fps/README.md` | — |
| 교차편집 자산 안내(조립) | `assets/papercraft-day24/README.md` | — |
| 조립 스크립트·설명 | `assets/papercraft-day24/hybrid_v2/{build_v2.py,signs.py,README.md}` | `work/papercraft-day24/hybrid_v2/` |
| 경로·폰트·ffmpeg 탐색 | `assets/papercraft-day24/hybrid_v2/papercraft_cfg.py` | 같음 |
| 회차 카드·엔딩 문구 | `assets/papercraft-day24/hybrid_v2/cards.json` | 같음 |
| 사이렌 생성기 | `assets/papercraft-day24/tools/make_siren.py` | `work/papercraft-day24/tools/make_siren.py` |
| 사이렌(v2)·앰비언스 | `assets/papercraft-v2-24fps/siren.wav` · `assets/papercraft-day24/audio/paper.wav` | 같음 |
| **무자막 24fps 마스터 클립** | `assets/papercraft-v2-24fps/master/` | `work/papercraft-v2-24fps/master/` |
| **표지·사이렌 생성(v2)** | `assets/papercraft-v2-24fps/{signs_v2.py,signs.py}` | `work/papercraft-v2-24fps/pkg/` |
| **언어별 표준 브리지** | `assets/papercraft-v2-24fps/bridges/{ko,en,ja}/` (실행 시 생성) | `work/papercraft-v2-24fps/pkg/bridges/` |
| 무대(다시 렌더용)·아트 | `assets/papercraft-v2-24fps/{scene.js,timeline.js,harness.js,lib}` · `assets/papercraft-day24/art` | 같음 |
| 완성 참조본 | `assets/papercraft-day24/reference/day24-hybrid-v2-reference.mp4` | `downloads/2026-12-03-day24-papercraft-hybrid-v2.mp4` |
| 표지·사이렌 미리보기 | `assets/papercraft-day24/reference/stop-sign-siren-preview.{mp4,png}` | `downloads/2026-12-04-stop-sign-siren-preview.{mp4,png}` |
| 모션 엔진 | `engine/paperdoll_long_16x9.py` | `work/content-automation-engine/engine/paperdoll_long_16x9.py` |
| 음성·립싱크·자막 유틸 | `engine/paperdoll_video_engine.py` | 같음 |
| Typecast 보이스 | `assets/characters/voices.json` | 같음 |
| 배경 | `assets/backgrounds/clinic_bg_4x3_선명원본.png` | 같음 |
| 캐릭터 | `assets/characters/*_transparent.png` | 같음 |
| 16:9 모션그래픽 가이드(이전 형식) | `docs/MOTION_GRAPHICS_16X9_GUIDE.md` | 같음 |
| 제작 인수인계 규격서 | `docs/잘의정바_올주선이_제작_인수인계_규격서.md` | 같음 |
| 3단 레이아웃(9:16 쇼츠) | `docs/07_잘의정바_3단_레이아웃_규격.md` | 같음 |
| 삽화 합성 | `scripts/make_paperdoll_illustration.py` | 같음 |
| 기획표 | `docs/03_연말_한파_응급케어_2차_2주_기획표.md` | 같음 |

---

## 12. 변경 이력

- **2026-12-04 (기본 마스터 확정 — 24fps·저각도·1.5배)**: 승태 님이 Day 27 실험판
  (`downloads/2026-12-04-day27-kr-24fps-lowangle-exp.mp4`)을 보고 **"이 마스터를 기본값으로 하고,
  기존 영상 교체는 안 해도 돼"**라고 확정했다. 2026-12-05 제작분부터 적용한다.
  새 기본 무대 `assets/papercraft-v2-24fps/`: **진짜 24fps**(1,083프레임을 1/24초 간격으로 새로 렌더,
  12fps 업스케일·홀드 프레임 없음) · **저각도**(주행 피치 37°, 정차 34° — 기존 47°/45.5°) ·
  **피사체 1.5배**(카메라 거리 50→31) · 1920×1080 · tv(limited)/bt709. 무자막 마스터 클립 5개
  (합계 22.7MB)를 `master/`에 두고 `signs_v2.py`가 표지·사이렌을 얹는다. 구 `bridges_signed/`(12fps
  업스케일 3개 언어)와 `film/film_nosub_1280x720_12fps.mp4`는 저장소 1GB 한도 때문에 정리했다.
  §0·경로 대응표·§6.1·§6.3·§6.4·§6.5·§6.6·§10·§11 반영.

- **2026-12-04 (자산 GitHub 연결)**: 교차편집 자산을 저장소 `assets/papercraft-day24/`에
  올리고 오르카릴스가 `git clone`/`git pull` 한 번으로 쓰게 했다. §0(클론 명령·경로 대응표),
  §6.3·§6.5·§6.6·§11 반영. 무자막 원본은 JPG 1,586장(301MB) 대신 `film/film_nosub_1280x720_12fps.mp4`
  (47MB)를 쓰고, `signs.py`가 JPG 시퀀스가 있으면 그쪽을 먼저 쓰게 했다(프레임 수·시작 프레임 동일).
  카드·엔딩 문구는 `cards.json` + `--lang ko|en|ja`로 코드 수정 없이 바꿈. 경로·폰트·ffmpeg는
  `papercraft_cfg.py`가 찾고 `FFMPEG`·`PAPERCRAFT_FONT`로 덮어쓴다.
- **2026-12-04 (표지·사이렌)**: 승태 님 지시로 브리지에 ① 정거장 표지 판(우상단,
  `정거장 N · 원인/진단/치료/예방·주의`, 페이드 인 → 도착 강조) ② 주행 삐요삐요 사이렌
  (`audio/siren.wav`, -23 LUFS, 정차 시 페이드아웃) ③ `주행 → 정차 → 1초 글씨 전환 카드
  → 캐릭터 해설` 순서를 고정했다. 생성은 `python3 build_v2.py signed ko|en|ja`(signs.py) — 이후 2026-12-04 기본 마스터 확정으로 `signs_v2.py`가 이 역할을 맡는다.
  §6.1·§6.2·§6.3·§6.4·§6.6·§6.11·§8·§10 반영.
- **2026-12-04**: 표준 영상을 페이퍼크래프트 × 캐릭터 **교차편집**으로 전환. Day 24 v2
  (2:13.75·15.2MB)의 13세그먼트 구조·0.45초 디졸브·카드 1.95초·-16 LUFS·20MB 규격과
  재사용 자산 경로, 한·영·일 현지화 규칙을 6장에 넣었다. 아침 분담도 06:00 제작 →
  06:30 블로그 발행 → **영상은 승태 님 컨펌 후 업로드**로 최신화했다.
- **2026-12-03**: 승태 님 지시로 이 스킬 신설. 오르카릴스가 매일 06:00까지 사전 제작 →
  `#reels` 전달, 피클은 검수·발행·업로드 전담으로 분담 변경. Day 26(수족냉증·레이노)
  모션그래픽 3편과 블로그 2편을 기준 산출물로 삼았다.
