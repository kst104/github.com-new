# 16:9 모션그래픽 롱폼 제작 가이드 (paperdoll_long_16x9)

> Day 26(2026-12-03, 수족냉증·레이노 현상) 3개 채널 모션그래픽 재제작에서 확정된 방식.
> 이 문서만 보고도 같은 결과를 다시 만들 수 있도록 아키텍처·사용법·옵션·체크리스트를 정리했다.

- 엔진: `engine/paperdoll_long_16x9.py`
- 음성·립싱크·자막 유틸: `engine/paperdoll_video_engine.py`(Typecast 합성, `audio_envelope`, `build_audio`)
- 예시 빌드: `content/2026-12-03-01/build_long26.py`(대본·테마·인포그래픽 데이터), `content/2026-12-03-01/build_motion26.py`(캐시 재사용 렌더)
- 결과물: 1920×1080, 24fps, H.264 + AAC, 약 5분(대사 24비트 기준 4:58~5:14)

---

## 1. 아키텍처 한눈에

```
beats(KO/EN/JA 대본) ── prepare ──▶ Typecast wav(beat_NN.wav) + plan_{lang}.json(타임라인)
                                        │
                          build_motion26 ─┤ 오디오·타임라인 캐시 그대로 재사용
                                        ▼
                     render_beat() : 프레임 1장 = 헤더 + Ken Burns 배경 + 카드/인포그래픽
                                        + 메모지 줄 등장 + 캐릭터 + 자막밴드 + 진행률 바
                                        ▼
                     ffmpeg 파이프(rawvideo → libx264) → part_XX.mp4 → concat → 오디오 mux
```

핵심 원칙

1. **음성은 다시 부르지 않는다.** 한 번 만든 `tts_{lang}/beat_NN.wav`와 `plan_{lang}.json`(start/end/dur)이 기준이다. 그림만 바꿔 재렌더하면 대사·자막 타이밍이 100% 동일하다.
2. **프레임은 시간의 함수다.** `render_beat(idx, beat, prev, local, t_global, total)`가 그 시각의 한 장을 완전히 계산한다(전역 상태 없음). 그래서 구간을 나눠(part) 병렬/분할 렌더해도 이어붙인 결과가 같다.
3. **모든 요소는 "레이어 + 등장시각(t_in)"** 이다. 카드·메모지 줄·인포그래픽 조각·배지가 자기 `t_in`을 갖고, 프레임마다 `(local - t_in)/dur`로 알파·이동·스케일을 계산한다.

### 프레임 합성 순서 (`render_beat`)

| 순서 | 요소 | 애니메이션 |
| --- | --- | --- |
| 1 | 흰 캔버스 + 헤더(170px) | 고정 |
| 2 | 배경 `kb_body(t_global)` | 영상 전체에 걸친 아주 느린 줌·패닝(Ken Burns) |
| 3 | 챕터 배너 | 왼쪽에서 슬라이드 + 페이드 인(삽화 카드 비트에서는 생략) |
| 4 | 인포그래픽 카드 + 조각들 | 카드 페이드업, 조각별 순차 등장/팝 |
| 5 | 삽화 카드 | 카드 내부 Ken Burns + 페이드업 |
| 6 | 노란 메모지 + 줄들 | 패널 슬라이드, 줄 단위 순차 등장 |
| 7 | 배지 | 팝인(오버슈트 이징) |
| 8 | 캐릭터 | 입장 슬라이드, 스포트라이트 줌, 호흡·끄덕임, 립싱크 |
| 9 | 자막 밴드 | 0.3초 페이드 인 |
| 10 | 푸터 pill, 상단 진행률 바 | 진행률 = t_global / total |

장면 전환은 `render_frames`가 처리한다. 새 비트의 첫 `XFADE=0.42`초 동안 **이전 비트의 마지막 프레임**(`_last_frame`, 1회만 렌더해 캐시)과 `Image.blend`로 크로스 디졸브한다.

---

## 2. beat 스키마

`build_long26.py`의 `beat()` 헬퍼가 만드는 dict. 렌더에 필요한 키만 정리했다.

```python
beat(
    speaker="doctor",                 # 이 비트에서 말하는 캐릭터 이름(립싱크 대상)
    chapter="3. 레이노의 세 단계",       # 좌상단 챕터 배너 문구
    caption="흰색 → 파란색 → 붉은색, 15~30분에 풀림",  # 하단 자막 밴드
    text="레이노 발작은 흰색, 파란색, 붉은색 세 단계를 거칩니다...",  # Typecast에 넣는 대사 = SRT 본문
    cast=[{"name": "doctor", "height": 600, "cx": 1230}],  # 화면에 세울 캐릭터(없으면 [])
    illust="images_v2/day26_v2_scene2_삼단계.png",  # 정지 삽화 카드(선택)
    illust_box=(410, 176, 1510, 898),               # 카드 위치(선택)
    memo=["수족냉증은 진단명이 아니다", "체질·빈혈·갑상선 저하", ...],  # 노란 메모지(선택)
    memo_width=470,
    badge="즉시 응급실",              # 상단 중앙 배지(선택)
    graphic={"type": "raynaud3", "focus": 0, "box": (110, 250, 1010, 890),
             "data": {...}},          # 애니메이션 인포그래픽(선택)
)
```

렌더 시 자동으로 붙는 키: `dur`(wav 길이+0.42), `audio`(wav 경로), `env`(립싱크 엔벨로프, 0~1 배열).
`prepare()`가 이 셋을 계산해 `plan_{lang}.json`에 저장하므로, 재렌더 때는 Typecast를 다시 호출하지 않는다.

캐릭터 슬롯: `name`은 `assets/characters/{name}_transparent.png`(doctor, adult_woman, adult_man, boy, girl, grandpa, grandma), `height`는 픽셀 키, `cx`는 화면 중심 x. 기준선 `CHAR_BASELINE=900`.

---

## 3. 모션 옵션 상세

### 3.1 배경 Ken Burns (`kb_body`)
- 배경을 `KB_OVER=1.15`배로 한 번만 키워 캐시하고, 프레임마다 필요한 영역을 잘라 1920×910으로 리샘플한다.
- 줌: `span = 1.012 + 0.048*(0.5-0.5cos(...))` → 영상 전체에서 1.01~1.06배 사이를 왕복.
- 패닝: x는 `0.5±0.035`, y는 `0.47±0.025` 사인/코사인. 비트와 무관한 전역 시간이라 컷마다 튀지 않는다.
- 비용: 프레임당 약 20ms. 더 빠르게 하려면 `Image.BILINEAR` 유지(권장) 또는 해상도 축소 후 업스케일.

### 3.2 삽화 카드 Ken Burns
- `cover_crop(src, bw, bh, bias=0.1)`로 **박스와 같은 크기**의 기준 이미지를 만들고, 프레임마다 `zoom=1.0→1.09`로 중앙 크롭 후 확대한다.
- `bias=0.1`은 카드 상단의 제목이 잘리지 않게 위쪽을 살리는 값. 4:3 원본을 1.52:1 박스에 넣을 때 필수.
- 크롭/리사이즈 비용 약 10ms/프레임(1100×722).

### 3.3 인포그래픽 (직접 그리는 애니메이션 카드)
`GRAPHICS = {"raynaud3": ..., "compare": ..., "checklist": ...}` — 함수 시그니처는 `(data, focus) -> (card, layers, (design_w, design_h))`.
- 디자인 좌표계에서 카드와 레이어를 만들고, 렌더 준비 단계에서 `scale = min(bw/dw, bh/dh)`로 박스에 맞춰 **비율 유지**로 축소/확대한다(찌그러짐 없음, 박스 안에서 중앙 정렬).
- `focus`를 주면 해당 항목만 100%, 나머지는 알파 0.4로 죽여 "지금 설명하는 단계"를 강조한다.

| type | 내용 | 등장 리듬 |
| --- | --- | --- |
| `raynaud3` | 세로 손가락 3개(흰·파랑·빨강) + 번호 배지 + 이름/설명 + 하단 타이머 pill | 배지·손가락·이름·설명을 0.62초 간격으로 순차 등장, 타이머는 2.25초 |
| `compare` | 일차성/이차성 2열 비교표(4행) | 열 머리 → 행마다 라벨·좌·우 셀 순차(0.72초 간격) + 이차성 칸 밑줄 강조 |
| `checklist` | 응급 신호 체크 3개 + DO/DON'T 카드 | 항목 0.78초 간격, 체크마크는 0.28초 뒤 팝, 하단 카드는 3.0/3.55초 |

`data`에는 언어별 문구만 넣는다(`build_long26.py`의 `GRAPHIC_DATA`). 좌표·색·이징은 엔진이 담당하므로 언어를 추가해도 레이아웃을 다시 짤 필요가 없다.

**박스 배치는 캐릭터와 겹치지 않게**
- `FULL_BOX=(330,250,1590,890)` — 캐릭터가 없는 비트(화면 중앙)
- `LEFT_BOX=(110,250,1010,890)` — 의사가 오른쪽(cx≈1230)에 서는 비트(왼쪽 절반)
- `CMP_BOX=(250,250,1670,890)` — 비교표 전용(가로가 길어야 함)
- 상단 250px 아래에서 시작해야 챕터 배너(y≈194~242)와 겹치지 않는다.

### 3.4 레이어(`L`) 애니메이션 종류
| anim | 효과 |
| --- | --- |
| `fade` | 알파만 |
| `up` / `down` | 24px 아래/위에서 올라오며 페이드 |
| `left` / `right` | 44px 옆에서 밀려 들어옴 |
| `pop` | 0.86→1.0 오버슈트 스케일(작은 배지·체크·pill에 사용) |

`t_out`을 주면 0.3초 동안 사라진다(현재 인포그래픽에서는 미사용).

### 3.5 메모지 줄 순차 등장
`_memo_parts(lines, width)`가 노란 메모지를 **판(패널)** 과 **줄 이미지들**로 분리한다.
- 판: 그라데이션 + 테이프 + 테두리 + 제목(첫 줄)
- 줄: 불릿 점 + 본문 텍스트를 줄마다 별도 RGBA로 잘라 `(이미지, 위치, 순번)` 반환
- 렌더: `t0 = 0.35 + 순번*0.62`초에 10px 아래에서 페이드업. 대사가 길어질수록 자연스럽게 채워진다.

메모지를 회전시키지 않는 이유: 줄 단위 애니메이션과 회전 좌표가 어긋나기 때문. 살짝 기울인 느낌은 테이프로 대신한다.

### 3.6 캐릭터 모션 (`compose_cast`)
- **입장**: 직전 비트 캐스트에 없던 캐릭터만 0.45초 슬라이드(좌/우 54px, 아래 26px) + 페이드.
- **스포트라이트 줌**: 말하는 캐릭터 1.040, 나머지 0.985. 0.6초에 걸쳐 부드럽게 전환(스프라이트는 0.5% 단위로 캐시해 리사이즈 비용 제거).
- **호흡**: 3.8초 주기 2.6px 상하 + 4.6초 주기 0.8px 좌우.
- **끄덕임**: 말하는 동안 2.4초 주기로 최대 1.6px 추가 하강(과하면 어색하니 2px 이하 유지).
- **립싱크**: `env`(프레임별 입 벌림 0~1)를 `mouth_sprite` 7단계로 양자화해 합성. 줌 배율만큼 입 좌표도 같이 스케일한다.

### 3.7 트랜지션
- `XFADE`(기본 0.42초) 크로스 디졸브. 이전 비트 마지막 프레임은 `_last_frame`으로 1회만 렌더해 캐시하므로 추가 비용이 거의 없다.
- 와이프로 바꾸려면 `render_frames`의 `Image.blend` 부분을 가로 경계 마스크 합성으로 교체하면 된다.

### 3.8 진행률 바
- 헤더 바로 아래 5px. 트랙(흰색 58 알파) + 주황 채움(`t_global/total`). `ImageDraw`로 RGBA 캔버스에 직접 그리면 알파가 덮어써지므로, 트랙은 별도 RGBA 이미지를 `alpha_composite`하고 채움은 불투명 사각형으로 그린다.

---

## 4. 사용법

### 4.1 새 편 만들기 (대본 → 음성 → 영상)
```bash
cd work/content-automation-engine/content/2026-12-03-01   # 해당 Day 폴더
python3 build_long26.py prepare ko    # Typecast 합성 + plan_ko.json (이미 있으면 캐시 스킵)
python3 build_motion26.py part ko 4 0 # 프레임 0~1789만 인코딩(무음 part)
python3 build_motion26.py part ko 4 1
python3 build_motion26.py part ko 4 2
python3 build_motion26.py part ko 4 3
python3 build_motion26.py finish ko 4 # part concat + voice_track.mp3 mux + day26_ko.srt
```
- `part`로 쪼개는 이유: 한 번의 실행이 5분(300초)을 넘지 않게 하기 위해서. 24fps·5분 영상은 7,200프레임 ≈ 48ms/프레임 → 약 6분이므로 4분할이 안전하다.
- 한 번에 돌려도 되면 `build_motion26.py render ko`(단일 프로세스, 로컬에서 시간 제한 없을 때).

### 4.2 미리보기 프레임
```bash
python3 build_motion26.py frames ko 30 85 133 193
# → video/preview_motion/ko_0085.0s_b08.png 처럼 비트 번호까지 찍혀 저장
```

### 4.3 기존 정지본에서 모션본만 다시 만들기
`plan_{lang}.json`과 `tts_{lang}/*.wav`만 있으면 된다.
```python
cfg, beats, timeline = load_beats("ko")   # build_motion26.load_beats
# beats: 대본+그래픽 정의, timeline: start/end/dur, env 자동 재계산
render_video(beats, timeline, "motion_ko.mp4", cfg["keyword"], "tts_ko/voice_track.mp3")
```

### 4.4 테마(채널) 바꾸기
```python
set_theme(brand="MedFact Check", title="Medical Fact Check",
          footer="MedFact Check · Full column linked in the comments",
          subscribe="Subscribe for evidence-checked medicine",
          bg=CLINIC_BG_4X3)
```
`올.주.선.이`는 `stock_bg_4x3.png`를 bg로 넘긴다. `set_theme`은 헤더/푸터/스테이지 캐시를 함께 비운다.

### 4.5 성능 메모
- 2 vCPU 환경에서 48ms/프레임(1920×1080). 5분 영상 1편 ≈ 렌더 6분 + 인코딩 1~2분.
- 무거운 순서: 배경 크롭/리사이즈 > 삽화 카드 > 캐릭터 합성 > 인포그래픽 레이어.
- 스프라이트/그림자/입/헤더/푸터/캡션 밴드는 전부 캐시된다. 새 애니메이션을 추가할 때도 "정적 이미지는 캐시, 알파/위치만 프레임마다" 규칙을 지키면 프레임당 50ms를 넘지 않는다.

---

## 5. 음성·자막·썸네일·업로드 체크리스트

### 5.1 Typecast
- 보이스 설정은 `assets/characters/voices.json`(한국어) / `voices_en.json`. 영어·일본어는 `build_long26.py`의 `VOICE_EN`·`VOICE_JA`(voice_id, model `ssfm-v31`, emotion normal, tempo 1.05~1.06).
- **재렌더 시 절대 다시 부르지 않는다.** `beat_NN.wav`가 있으면 `prepare()`가 건너뛴다(파일 크기 2KB 미만이면 다시 부름).
- 대사 1비트 = SRT 1큐. 문장을 너무 길게 쓰면 자막 밴드가 작아지므로 2줄 이내(약 60자)로 유지.

### 5.2 자막
- `write_srt(beats, timeline, path)`가 `beat_NN.wav` 길이 기준으로 만든다. 영상 길이와 정확히 일치한다.
- 업로드: 스튜디오 업로드 창의 **동영상 요소 → 자막 → 추가 → 파일 업로드(타이밍 포함)**. 다른 언어는 게시 후 `studio.youtube.com/video/{ID}/translations → 언어 추가 → 자막 추가 → 파일 업로드`.
- 한국어 영상에는 ko/en/ja 3개 트랙을 모두 올린다(영·일은 `day26_ko_en.srt`, `day26_ko_ja.srt`처럼 대사 번역본, 타이밍은 한국어 음성 기준 그대로).

### 5.3 썸네일
- 1280×720 이상 16:9 PNG, 2MB 이하. 업로드 창의 **썸네일 → 파일 업로드**.
- 문구는 3~5단어, 좌측 상단에 주제, 우측에 결론. 얼굴/손 사진이 있으면 클릭률이 올라간다.

### 5.4 업로드 순서(확정)
1. 스튜디오 → 채널 선택 → 만들기 → 동영상 업로드 → mp4 선택
2. 제목 / 설명(타임스탬프 + 블로그 링크 + 고지 + 해시태그 14개 이하) 입력
3. 썸네일 업로드 → 시청자층 "아니요, 아동용이 아닙니다"
4. 동영상 요소 → 자막 추가(해당 언어)
5. 공개 상태 → **공개** → 게시 → URL 확인
6. 시청 페이지에서 첫 댓글(`https://blog.naver.com/kst104` 포함) 작성 → ⋮ → 고정
7. 기존 정지본은 콘텐츠 목록에서 공개 상태를 **비공개**로 변경

> 업로드 파일은 20MB 이하로 유지한다(브라우저 업로드 도구 제한). CRF 26·오디오 112k로 한 번 더 인코딩하면 27MB → 약 20MB가 되고, 1080p 자막 가독성은 유지된다.

---

## 6. 예시: Day 26 (레이노 현상) 3개 언어 구성

| 언어 | 채널 | 인포그래픽 비트 | 비고 |
| --- | --- | --- | --- |
| KO | 잘.의.정.바 | 8·9·10 raynaud3, 12 compare, 17·18 checklist | 삽화 4·19·21은 Ken Burns 카드 |
| EN | MedFact Check | 동일 번호, `GRAPHIC_DATA["en"]` | 화씨/911 현지화 |
| JA | 医療の真実チェック | 동일 번호, `GRAPHIC_DATA["ja"]` | 119/爪郭毛細血管顕微鏡 현지화 |

```python
GRAPHIC_PLAN = {
    8:  ("raynaud3", None, FULL_BOX),   # 세 단계 소개
    9:  ("raynaud3", 0, LEFT_BOX),      # 1단계 흰색 강조
    10: ("raynaud3", 2, LEFT_BOX),      # 3단계 붉은색 강조
    12: ("compare",  None, CMP_BOX),    # 일차성 vs 이차성
    17: ("checklist", None, FULL_BOX),  # 응급 신호
    18: ("checklist", None, LEFT_BOX),  # 문지르지 말고 40도 이하
}

def attach_graphics(lang, beats):
    data = GRAPHIC_DATA[lang]
    for idx, (kind, focus, box) in GRAPHIC_PLAN.items():
        beats[idx - 1].pop("illust", None)   # 같은 비트의 정지 삽화는 제거(카드가 덮는다)
        beats[idx - 1]["graphic"] = {"type": kind, "focus": focus, "box": box, "data": data[kind]}
```

주의: 인포그래픽을 넣는 비트에 `illust`가 남아 있으면 카드가 인포그래픽 위를 덮는다. `attach_graphics`에서 반드시 `pop("illust")`.

---

## 7. 검수 체크리스트 (업로드 전)

- [ ] 인포그래픽 구간 프레임: 제목·부제·항목 텍스트 겹침/잘림 없음
- [ ] 메모지: 줄이 대사에 맞춰 순차 등장(중반 프레임에서 일부만 보이는지 확인)
- [ ] 삽화 카드: 상단 제목이 잘리지 않음(bias=0.1), 카드와 자막 밴드가 겹치지 않음
- [ ] 캐릭터: 입 위치가 줌 후에도 얼굴 중앙, 발이 기준선(900)에 붙음
- [ ] 비트 경계: 크로스 디졸브 중 검은 화면 없음
- [ ] 오디오 길이 == 영상 길이(`ffmpeg -i`의 Duration), 자막 마지막 큐가 영상 안에 있음
- [ ] 썸네일 16:9·2MB 이하, 제목 100자 이내, 해시태그 15개 이하

---

## 8. 자주 나는 문제

| 증상 | 원인 | 해결 |
| --- | --- | --- |
| 인포그래픽 위에 흰 카드가 덮임 | 같은 비트에 `illust` 잔존 | `attach_graphics`에서 `pop("illust")` |
| 글자가 카드 밖으로 넘침 | 박스 비율과 디자인 비율 불일치 | 디자인 좌표로 그린 뒤 `min(bw/dw, bh/dh)`로 비율 유지 축소 |
| 삽화 상단 제목 잘림 | `cover_crop` 기본 bias=0.42 | 삽화 카드는 `bias=0.1` |
| 메모지 줄과 패널이 어긋남 | 노트 회전각 | 회전 제거(테이프로 대체) |
| 진행률 바가 까맣게 나옴 | RGBA 캔버스에 알파 fill 직접 그리기 | 트랙은 별도 RGBA 이미지로 `alpha_composite` |
| 업로드가 28%에서 멈춘 듯 | 20MB 초과 파일 + 회선 | 기다리면 진행됨(진행률 패널 확인). 급하면 CRF 26으로 재인코딩 |
| 세그먼트 이어붙인 곳에서 프레임 튐 | 구간마다 다른 전역 상태 | `render_beat`는 전역 시간만 사용해야 함(캐시는 순수 함수) |

---

## 9. 파일 맵

```
engine/paperdoll_long_16x9.py        # 이 엔진 (레이아웃+모션+인포그래픽+인코딩)
engine/paperdoll_video_engine.py     # Typecast/립싱크/자막/스프라이트 유틸
content/2026-12-03-01/build_long26.py    # 대본(KO/EN/JA)·테마·GRAPHIC_DATA·GRAPHIC_PLAN
content/2026-12-03-01/build_motion26.py  # 캐시 재사용 렌더(part/finish/frames)
content/2026-12-03-01/video/motion_{ko,en,ja}.mp4
content/2026-12-03-01/video/plan_{lang}.json
content/2026-12-03-01/video/tts_{lang}/beat_NN.wav
content/2026-12-03-01/video/day26_{ko,en,ja}.srt
```
