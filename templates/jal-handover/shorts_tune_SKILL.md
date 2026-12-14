---
name: shorts-tune
description: >-
  Tune an existing YouTube Short or long-form video file to feel cleaner, more natural and more
  lively: cut music-only dead gaps, shorten logo intros, smooth joins, subtle zoom, color and
  loudness to -14 LUFS. Works from loudness numbers and stills, so it fits AI-voiced/BGM-heavy
  Korean shorts. Use for "이 영상 튜닝해줘", "깔끔하게/자연스럽게/생동감 있게", "tighten this
  short", "remove dead air from this video file". Needs ffmpeg. Not for writing scripts or titles.
---

# shorts-tune (쇼츠 튜닝)

영상 파일 하나를 받아 **새 파일**을 만든다. 원본은 건드리지 않는다. 필요한 것: `ffmpeg`, `ffprobe`,
Python 3 (추가 패키지 없음). 키·계정 필요 없음.

## 1. 분석

```bash
python3 scripts/analyze.py input.mp4 --out analysis
```

`analysis/analysis.json` (길이, fps, 음량 LUFS, 0.1초 음량, 장면 전환, 조용한 구간)과
`analysis/sheet.jpg` (장면마다 스틸컷, 시간 표시)를 만든다. **sheet.jpg를 반드시 열어 보고** 각 장면이
무엇인지(훅, 로고, 순위 카드, 엔딩 등) 적는다.

## 2. 계획 세우기 (plan.json)

`examples/tomorrow_1214_plan.json`을 복사해 고친다. 규칙:

1. **앞 무음**: 첫 목소리 0.1초 전부터 시작 (쇼츠는 첫 0.5초가 중요).
2. **음악만 나오는 빈 구간** (조용한 구간 0.8초 이상): 앞 말이 끝난 뒤 0.15~0.25초만 남기고 자른다.
   빈 구간이 장면 전환 직전에 있으면 **다음 장면 시작점**으로 바로 잇는다 (카드 등장 애니메이션 보존).
3. **로고·인트로**: 2초가 넘으면 `speed` 1.5~2.0으로 줄인다. 목소리가 있는 구간은 속도를 바꾸지 않는다.
4. **훅 카드**: 3초 이내 유지. 엔딩 카드(구독·다음 편 안내)는 남긴다.
5. **이음매**: `join.dissolve` 0.1~0.15초. 0이면 하드컷(같은 배경이 이어지는 컷은 튀어 보임).
6. **줌**: `zoom.amount` 0.02~0.03, `alternate`. 글자가 화면 가장자리까지 꽉 찬 장면과 로고는 `"zoom": "none"`.
7. **색**: 대비 1.03~1.05, 채도 1.05~1.10, 선명도 0.3~0.5. 더 올리면 AI 이미지가 거칠어진다.
8. **소리**: `lufs: -14`, `true_peak: -1.5`, `compress: true`.

판단이 애매한 구간(조용하지만 작게 말하는 것 같은 곳)은 자르지 않는다.

## 3. 만들기와 검사

```bash
python3 scripts/render.py plan.json --preview   # 저화질 빠른 미리보기
python3 scripts/render.py plan.json             # 최종
python3 scripts/analyze.py tuned.mp4 --out after --thresh <원본 기준값>
```

검사: 영상·소리 길이 차이 0.05초 이내, 음량 -14±1 LUFS, after/sheet.jpg에서 글자 잘림·이음매 확인.

## 4. 보고

- 길이·음량 전후 숫자, 자른 구간 목록(plan.json의 note), 결과 파일 위치.
- **확인하지 못한 것**을 꼭 적는다: 이 스킬은 소리를 '듣지' 않는다. 빈 구간은 음량 수치로 추정한 것이므로
  잘린 곳에 작은 목소리가 없었는지 사람이 확인해야 한다.
- 결과를 업로드·게시하지 않는다. 올리는 것은 사용자가 한다.

## 같이 쓰면 좋은 것

- 자막 파일(srt/vtt)이 있으면 `youtube-agent-skill/skills/yt-edit/deadair.py`로 말 단위 컷 후보를 뽑을 수
  있다. 단, 한국어 군말("음")과 같은 문장 반복은 그 스크립트가 못 잡는다(2026-12-13 시험).
- 자막 넣기는 아직 없다. 음성 인식(whisper 등)을 쓸 수 있는 환경에서 추가할 것.
