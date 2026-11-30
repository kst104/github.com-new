# Day 24 (2026-12-01) 발행 기록 — 잘.의.정.바

## 결과

| 편 | 제목 | 카테고리 | logNo | URL |
| --- | --- | --- | --- | --- |
| 대중용 | 39도 열보다 위험한 건 아이의 상태입니다, 소아 고열과 열성경련 대처법 | 의학·건강 | 224499175877 | https://m.blog.naver.com/kst104/224499175877 |
| 임상 | 소아 발열의 위험도 층화와 열성경련 처치: 3개월 미만 발열, 해열제 병용의 근거, 복합형 열성경련의 감별 | 임상·전문가 칼럼 | 224499176815 | https://m.blog.naver.com/kst104/224499176815 |

- 발행 시각: 2026-12-01 06:39~06:40 경(KST), 두 편 전체공개.
- 사전 확인: RSS 최신 글은 11/30 15:57(올.주.선.이)까지로 Day 24 글 없음. 노션 Day 24 행은 `아이디어` 스텁 → 원고 신규 작성.
- 원고: `post.md`(대중용), `clinical/clinical_column.md`(임상), 기획표 Day 24 주제(소아 고열·열성경련, 해열제 교차복용, 응급실 신호).
- 삽화 6장: `images_v2/day24_v2_scene1_열측정.png`, `scene2_해열제용량.png`, `scene3_열성경련자세.png`, `scene4_응급신호.png`, `c1_열성경련분류.png`, `c2_해열제병용.png` (3D 병원 배경 + 검은 테두리 2D 종이인형, 노란 메모지). 생성: `scripts/make_day24_illustration.py`.
- 발행 HTML: `publish/pub.html`(삽화 4·표 3), `publish/clin.html`(삽화 2·표 2). raw.githack으로 렌더해 붙여넣기(이미지가 GitHub raw URL로 자동 삽입됨).
- 포맷: 저자 `겅태(의학과 경제학에 관심많은)`, 본문 끝 `💡 오늘의 프롬프트` 30px 굵은 제목 + 빨간 테두리(#ff0010) 박스, 제품 소개(이니스프리 그린티 씨드 히알루론산 수분크림 80ml 24,700원 · `https://naver.me/5nhmDgab`)·크리에이터샵(`https://cshop.naver.com/geongtae_shop`)·수수료 고지.
- 태그 — 대중용 `#소아고열 #열성경련 #해열제교차복용 #아기고열 #응급실기준`, 임상 `#열성경련 #소아발열 #해열제병용 #소아응급 #3개월미만발열`.

## 검증 (모바일)

`work/naver-1201/screenshots/a_mobile_top.png`, `a_mobile_img.png`, `a_mobile_prompt.png`, `b_mobile_top.png`, `b_mobile_prompt.png`.
제목·카테고리·저자·표·삽화·빨간 프롬프트 박스·커넥트/크리에이터샵 링크·태그 모두 노출 확인.

## 전달·기록

- 슬랙 `#reels`(C0CKTUB04FP) 스레드 `1795757186.521619` → ts `1796074857.186849` (오르카릴스 쇼츠 제작용 요약·핵심 3줄·해시태그).
- 슬랙 `#pickle-geongtae`(C0CL0E5LV8R) 스레드 `1795551313.480359` → ts `1796074861.574989`.
- 노션 콘텐츠 보드 Day 24 행(`41ccac32-3750-8145-853b-f7e95495535b`): 상태 `발행완료`, 허브ID `2026-12-01-01`, GitHub 링크, 발행 URL, 수정일 2026-12-01.
- 위키 `kst104/wikiwi`: `wiki/medical/emergency/febrile-seizure-pediatric-fever.md` 신규.

## 쇼츠 (2026-12-01)

- 제목: 아이 첫 경련엔 5분 기다리지 말고 119 | 소아 고열·열성경련 대처법
- 공개 URL: https://youtube.com/shorts/jBs8WextnCc (영상 ID `jBs8WextnCc`, 52.15초, 1080×1920 24fps)
- 전체공개 · 아동용 아님 · 한/영/일 제목·설명·수동 자막 3종 게시
- 첫 댓글: 칼럼 `224499175877` + 블로그 링크, `@promokorea님이 고정함` 확인
- 제작: `generate_day24_shorts.py`(10비트, 가온·닥터 온·보람 / Typecast ssfm-v31), 자막 `make_day24_srt.py` → `work/day24_{ko,en,ja}.srt`
- 검증 스크린샷: `downloads/2026-12-01-day24-studio-공개상태.png`, `downloads/2026-12-01-day24-공개-고정댓글.png`
- 슬랙: `#reels` 스레드 `1795757186.521619` → ts `1796080965.579039`, `#pickle-geongtae` 스레드 `1795551313.480359` → ts `1796080965.909559`

## 다음 회차 참고

- 빌드 스크립트를 복사할 때 `DAY = ROOT / "content" / "<날짜>"` 줄은 `content/<날짜>` 문자열 치환으로 바뀌지 않는다. 반드시 별도로 바꿔야 하며, 놓치면 이전 날짜 폴더의 publish HTML을 덮어쓴다(이번에 Day 23 HTML을 덮어썼다가 git에서 복원).
- 네이버 에디터는 외부 이미지 URL을 그대로 유지하므로, HTML 붙여넣기만으로 삽화가 자동 삽입된다. htmlpreview는 raw CDN 캐시로 이전 버전을 보여줄 수 있어 `rawcdn.githack.com`으로 렌더하는 편이 확실하다.
- 글 본문에 `## ▍함께 보면 좋은 제품` 섹션을 따로 넣으면 페이지 생성기의 제품 블록과 중복되고, 프롬프트 박스 위치가 어긋난다. 본문에는 넣지 않는다.
