---
name: jal-ui-jeong-ba
description: >-
  『잘.의.정.바』(의학 채널) 하루 1회차를 사전 제작하는 스킬. 네이버 블로그 2편
  (대중용·임상) 원고·삽화 6장·pub.html/clin.html·#blog 붙여넣기 세트와, 한·미·일
  3채널(잘.의.정.바·MedFact Check·医療の真実チェック) 16:9 가로 3분 이상 롱폼
  MP4·언어별 SRT·16:9 커스텀 썸네일을 매일 오전 06:00(KST)까지 만들어 슬랙
  #reels에 전달한다. 출판·유튜브 업로드는 피클 겅태가 전담하므로 이 스킬은
  업로드하지 않는다. 오르카릴스 에이전트가 이 파일 하나로 실행한다.
---

# 잘.의.정.바 하루 1회차 사전 제작 스킬

> 대상: 오르카릴스(사전 제작 전담). 읽는 사람이 이 파일 하나로 오늘 회차를 만들어
> `#reels`에 넘길 수 있게 쓴 문서다.
>
> **우선순위: 승태 님의 최신 지시 > 이 문서 > 과거 회차 산출물.**
> 충돌하면 최신 지시를 따르고, 이 문서를 고쳐 달라고 `#reels`에 남긴다.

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
| **~06:00** | **오르카릴스** | 오늘 회차 블로그 2편 + 롱폼 3편 + 자막·썸네일 완료 → `#reels`(`C0CKTUB04FP`)에 전달 |
| 06:30~ | 피클 겅태 | 전달본 검수(원고·수치·실명·규격·파일 크기) |
| ~07:00 | 피클 겅태 | 네이버 블로그 2편 발행(막히면 `#blog` 백업 세트로 전환) |
| 08:00 | 피클 겅태 | 유튜브 3채널 업로드·AI 고지 '예'·첫 댓글 고정·공개 확인 |
| 08:30~ | 피클 겅태 | 노션·슬랙 보고, 위젯·GitHub 기록 |

- **06:00까지 전달이 안 되면** 그날은 피클이 직접 제작한다. 늦어질 것 같으면
  **05:30까지 `#reels`에 "지연+예상 시각"을 먼저 알린다**(조용히 넘어가지 않는다).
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
    ├── motion_{ko,en,ja}.mp4     # 원본(27MB 안팎)
    ├── motion_{ko,en,ja}_up.mp4  # 업로드용 경량본(≤20MB)
    ├── dayNN_{ko,en,ja}.srt      # 언어별 자막
    ├── dayNN_ko_en.srt / _ko_ja.srt   # 한국어 영상용 번역 자막(선택)
    ├── scene_times_{lang}.json   # 씬별 실측 시각(설명란 타임스탬프용)
    ├── plan_{lang}.json          # 오디오 타임라인 캐시
    └── tts_{lang}/beat_NN.wav    # Typecast 캐시(재렌더 시 재사용)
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

## 6. 롱폼 3편 만들기 (KR·US·JP)

### 6.1 확정 규격

| 항목 | 값 |
| :--- | :--- |
| 비율·해상도 | **16:9 가로**, 1920×1080 (회선·속도 문제 시 1280×720 가능) |
| 길이 | **3분 이상** (현행 4~5분, 대사 24비트 기준) |
| 프레임·코덱 | 24fps, H.264 + AAC |
| 업로드 파일 | **20MB 이하** (`_up.mp4`) |
| 배경 | `assets/backgrounds/clinic_bg_4x3.png` (대형병원 3D 조감도) |
| 캐릭터 | 검은 테두리 2D 종이인형 `assets/characters/*_transparent.png` |
| 연출 | 모션그래픽 엔진 `engine/paperdoll_long_16x9.py` (힉스필드 실사 클립 혼합 가능) |
| 하단 고정 | KR `잘.의.정.바 · 자세한 칼럼은 댓글 참조` / US `MedFact Check · Full column linked in the comments` / JP `医療の真実チェック · 詳しいコラムはコメント欄` |
| 자막 | 언어별 `.srt` (`write_srt`) |
| 썸네일 | 16:9 커스텀 3종, 1920×1080 PNG, 2MB 이하 |

### 6.2 대본(비트) 구조

- `build_longNN.py`의 `beat(speaker, chapter, caption, text, cast=..., ...)` 헬퍼.
- 20~26비트, 비트당 대사 2줄 이내(약 60자). 대사 1비트 = SRT 1큐.
- 흐름: **① 환자 질문 → ② 닥터 온 즉답·핵심 → ③ 감별·처치 → ④ 생활관리 → ⑤ 다음 편 예고.**
- 숫자는 TTS 오독을 막기 위해 **한글 발음**으로 적는다(`2` → `두`, `3주` → `삼 주`).
- `graphic={"type": "raynaud3|compare|checklist", "focus": ..., "box": ..., "data": ...}`로
  애니메이션 인포그래픽을 붙인다. 같은 비트의 `illust`는 반드시 `pop`해서 카드가 덮지 않게 한다.

### 6.3 음성 (Typecast `ssfm-v31`)

키: `.env.typecast`의 `TYPECAST_API_KEY` (값은 파일에 쓰지 않는다).
한국어 설정: `assets/characters/voices.json`.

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

- **재렌더 시 음성을 다시 부르지 않는다.** `tts_{lang}/beat_NN.wav`와 `plan_{lang}.json`이
  있으면 `prepare`가 건너뛴다. 그림만 바꿔 다시 렌더하면 타이밍이 100% 같다.
- 동시 호출 5건 제한 — 비트를 순차로 합성한다.

### 6.4 렌더 명령

```bash
cd work/content-automation-engine/content/YYYY-MM-DD-01

# 1) 음성·타임라인 (한 번만, 캐시 생성)
python3 build_longNN.py prepare ko
python3 build_longNN.py prepare en
python3 build_longNN.py prepare ja

# 2) 모션그래픽 렌더 — 5분 실행 제한 때문에 4분할 후 합친다
python3 build_motionNN.py part  ko 4 0   # 0,1,2,3 반복
python3 build_motionNN.py part  ko 4 1
python3 build_motionNN.py part  ko 4 2
python3 build_motionNN.py part  ko 4 3
python3 build_motionNN.py finish ko 4    # part concat + 음성 mux + dayNN_ko.srt
# en, ja 동일

# 3) 프레임 검수(초 단위)
python3 build_motionNN.py frames ko 30 85 133 193
```

- 렌더 속도: 2 vCPU에서 48ms/프레임 → 5분 영상 1편 약 6분.
- 단일 실행이 가능한 환경이면 `python3 build_motionNN.py render ko`.

### 6.5 20MB 경량본

```bash
cd work/content-automation-engine/content/YYYY-MM-DD-01/video
ffmpeg -y -i motion_ko.mp4 -c:v libx264 -crf 26 -preset medium -pix_fmt yuv420p \
  -c:a aac -b:a 112k -movflags +faststart motion_ko_up.mp4
ls -la motion_ko_up.mp4     # 20MB 이하 확인
```

- 1080p 자막 가독성은 유지된다. 27MB 원본은 업로드 도구가 거부한다.
- `_up.mp4`로 프레임을 한 장 뽑아 자막이 뭉개지지 않았는지 눈으로 확인한다.

### 6.6 자막

- `write_srt(beats, timeline, video/dayNN_<lang>.srt)`가 비트 오디오 길이 기준으로 만든다.
- 언어별 1개씩. 한국어 영상에는 **ko/en/ja 3트랙**을 올리므로 `dayNN_ko_en.srt`,
  `dayNN_ko_ja.srt`(대사 번역본, 타이밍은 한국어 음성 기준)도 만든다.
- 마지막 큐가 영상 길이를 넘지 않는지 확인한다.

### 6.7 썸네일 3종

- `make_thumbs_dayNN_16x9.py`(전날 복사) → `downloads/thumb-dayNN-kr-16x9.png` 등.
- 1920×1080 PNG, 2MB 이하. 왼쪽 어둡게 + 오른쪽 캐릭터, 문구 3~5단어.
- KR: 주제 + 결론 / US: 영어 문구 / JP: 일본어 문구. **얼굴·손 사진이 있으면 클릭률이 올라간다.**

### 6.8 현지화

| 언어 | 채널 | 바꿀 것 |
| :--- | :--- | :--- |
| KO | 잘.의.정.바 | 그대로 |
| EN | MedFact Check | **911**, **화씨(°F)**, 미국 보험·의료 맥락, 테마 `brand/title/footer/subscribe` 영어 |
| JA | 医療の真実チェック | **119**, **섭씨(°C)**, 일본 의료기관·검사 명칭, 테마 일본어 |

- 삽화 메모지도 현지어로: `images_v2/localized/<이름>_en.png`, `_ja.png`.
- `build_longNN.py`의 `VOICE_EN`·`VOICE_JA`와 `CONFIG[lang]["theme"]`를 언어별로 지정한다.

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

*■ 롱폼 3편 (16:9 · 24fps)*
· KR 잘.의.정.바: `video/motion_ko.mp4` (4:58) → 업로드본 `motion_ko_up.mp4` (19.x MB)
· US MedFact Check: `video/motion_en.mp4` (5:11) → `motion_en_up.mp4`
· JP 医療の真実チェック: `video/motion_ja.mp4` (5:14) → `motion_ja_up.mp4`
· 자막: `video/dayNN_{ko,en,ja}.srt` (+ `dayNN_ko_en.srt`, `dayNN_ko_ja.srt`)
· 썸네일: `downloads/thumb-dayNN-{kr,us,jp}-16x9.png`
· 제목·설명·해시태그 초안: 아래 표 / `video/youtube-dayNN.md`
· 씬 타임스탬프: `video/scene_times_{lang}.json`

*■ 검수 메모*
· 확인한 것: 실명 0건 / 출처 없는 수치 0건 / 20MB 이하 / 자막 마지막 큐 영상 안
· 남은 위험: <있으면 적는다>
```

- 파일은 경로만 적어도 되고, 피클이 접근할 수 없으면 **slack upload로 첨부**한다
  (영상은 20MB 이하 업로드본, 자막·썸네일은 원본).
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

**영상**
- [ ] 16:9 1920×1080 · 24fps · 3분 이상 · H.264+AAC
- [ ] 업로드본 20MB 이하
- [ ] 인포그래픽 글자 겹침·잘림 없음 / 메모지 줄 순차 등장 / 삽화 상단 제목 보존
- [ ] 캐릭터 입 위치 정상, 비트 경계 검은 화면 없음
- [ ] 오디오 길이 = 영상 길이, 자막 마지막 큐가 영상 안
- [ ] 하단 고정 문구가 언어별로 맞음
- [ ] 썸네일 16:9 2MB 이하, 문구 3~5단어
- [ ] US 911·화씨 / JP 119·섭씨 현지화

---

## 9. 지키는 선

- **업로드·발행 금지** — 오르카릴스는 만들고 넘긴다. 유튜브·네이버·인스타에 직접 올리지 않는다.
- **실명·병원명 금지** — 채널 브랜드만 노출.
- **시크릿 금지** — API 키·비밀번호·쿠키를 파일·슬랙·보고에 쓰지 않는다.
- **의료 표현** — 응급 신호는 분명하게, 약물·기간은 단정하지 않는다. 출처 없는 유병률·수치 금지.
- **기존 산출물 삭제·비공개 전환 금지** — 피클이 한다.
- **`papercraft`는 보류** — 12/3 시범 평가 중이다. 승태 님이 채택을 확정하기 전에는
  이 스킬의 기본 제작 방식으로 쓰지 않는다(채택 시 이 문서를 갱신한다).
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
| 업로드가 28%에서 멈춤 | 20MB 초과 | CRF26·112k로 재인코딩 |
| 자막이 영상보다 김 | 마지막 큐 계산 오류 | `write_srt` 타임라인 재확인, 영상 길이와 비교 |
| 영상이 3분 미만 | 비트 부족 | 비트 20개 이상, 비트당 2줄 이내로 보강 |
| 영어·일본어에서 숫자 오독 | 현지 표기 미변환 | 911/119, 화씨/섭씨, 단위·기관명 현지화 |

---

## 11. 참고 문서·자산 경로

| 용도 | 경로 |
| :--- | :--- |
| 16:9 모션그래픽 제작 가이드(아키텍처·beat 스키마·옵션) | `docs/MOTION_GRAPHICS_16X9_GUIDE.md` |
| 제작 인수인계 규격서(캐릭터·블로그·쇼츠 전반) | `docs/잘의정바_올주선이_제작_인수인계_규격서.md` |
| Typecast 사용법·보이스 | `TYPECAST_GUIDE.md`, `assets/characters/voices.json` |
| 3단 레이아웃(9:16 쇼츠 기본값) | `docs/07_잘의정바_3단_레이아웃_규격.md` |
| 모션 엔진 | `engine/paperdoll_long_16x9.py` |
| 음성·립싱크·자막 유틸 | `engine/paperdoll_video_engine.py` |
| 배경 | `assets/backgrounds/clinic_bg_4x3.png` (+ `_선명원본.png`) |
| 캐릭터 | `assets/characters/*_transparent.png` |
| 삽화 합성 | `scripts/make_paperdoll_illustration.py` |
| Day 26 예시(그대로 복사해 시작) | `content/2026-12-03-01/` |
| 기획표 | `docs/03_연말_한파_응급케어_2차_2주_기획표.md` |

---

## 12. 변경 이력

- **2026-12-03**: 승태 님 지시로 이 스킬 신설. 오르카릴스가 매일 06:00까지 사전 제작 →
  `#reels` 전달, 피클은 검수·발행·업로드 전담으로 분담 변경. Day 26(수족냉증·레이노)
  모션그래픽 3편과 블로그 2편을 기준 산출물로 삼았다.
- `papercraft` 시범 평가 결과가 나오면 이 문서를 갱신한다(채택 전 기본값 아님).
