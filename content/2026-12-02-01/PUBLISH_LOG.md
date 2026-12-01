# Day 25 (2026-12-02) 발행 기록 — 잘.의.정.바

## 결과

| 편 | 제목 | 카테고리 | logNo | URL |
| --- | --- | --- | --- | --- |
| 대중용 | 밤에 가슴이 답답할 때 '체한 것 같다'고 넘기면 안 되는 이유, 역류성 식도염과 협심증 구별법 | 의학·건강 | 224500673176 | https://m.blog.naver.com/kst104/224500673176 |
| 임상 | 심야 흉통의 감별 진단: 위식도역류질환, 안정형·불안정형 협심증, 급성 대동맥 증후군의 임상 감별과 초기 처치 | 임상·전문가 칼럼 | 224500675323 | https://m.blog.naver.com/kst104/224500675323 |

- 발행 시각: 2026-12-02 06:38~06:42 경(KST), 두 편 전체공개.
- 사전 확인: RSS 최신 글은 12/01 18:52(올.주.선.이)까지로 Day 25 글 없음. 노션 Day 25 행은 `아이디어` 상태 → 원고 신규 작성.
- 원고: `post.md`(대중용), `clinical/clinical_column.md`(임상), 기획표 Day 25 주제(심야 가슴 통증, 역류성 식도염 vs 협심증·대동맥박리).
- 삽화 6장(3D 병원 배경 + 검은 테두리 2D 종이인형, 노란 메모지): `images_v2/day25_v2_scene1_심야흉통.png`, `scene2_역류.png`, `scene3_협심증.png`, `scene4_응급신호.png`, `c1_흉통감별.png`, `c2_대동맥박리.png`. 생성: `scripts/make_day25_illustration.py`.
- 발행 HTML: `publish/pub.html`(삽화 4·표 2), `publish/clin.html`(삽화 2·표 4). rawcdn.githack으로 렌더해 붙여넣기.
- 포맷: 저자 `겅태(의학과 경제학에 관심많은)`, 본문 끝 `💡 오늘의 프롬프트` 30px 굵은 제목 + 빨간 테두리(#ff0010) 박스, 제품 소개(이니스프리 그린티 씨드 히알루론산 수분크림 80ml 24,700원 · `https://naver.me/5nhmDgab`)·크리에이터샵(`https://cshop.naver.com/geongtae_shop`)·수수료 고지.
- 태그 — 대중용 `#밤에가슴답답한이유 #협심증초기증상 #역류성식도염가슴통증 #심야흉통 #대동맥박리`, 임상 `#야간흉통감별 #협심증초기증상 #역류성식도염가슴통증 #대동맥박리 #급성관동맥증후군`.

## 검증 (모바일 + RSS)

- 스크린샷: `work/naver-1202/screenshots/a1_top.png`, `a2_img.png`, `a3_prompt.png`, `b1_top.png`, `b2_img1.png`, `b2_img2.png`, `b3_prompt.png`.
- 제목·카테고리·저자·표·삽화·빨간 프롬프트 박스·커넥트/크리에이터샵 링크·태그 모두 노출 확인.
- RSS(`rss.blog.naver.com/kst104.xml`) 최상단 2건으로 두 편 노출 확인.

## 전달·기록

- 슬랙 `#reels`(C0CKTUB04FP) 스레드 `1795757186.521619` → ts `1796161513.014659` (오르카릴스 쇼츠 제작용 요약·핵심 3줄·해시태그).
- 슬랙 `#pickle-geongtae`(C0CL0E5LV8R) 스레드 `1795551313.480359` → ts `1796161517.430049`.
- 노션 콘텐츠 보드 Day 25 행(`41ccac32-3750-81e7-b703-e775db3dc9dd`): 상태 `발행완료`, 허브ID `2026-12-02-01`, GitHub 링크, 발행 URL, 수정일 2026-12-02.
- 위키 `kst104/wikiwi`: `wiki/medical/emergency/nighttime-chest-pain.md` 신규.

## 유튜브 쇼츠 (2026-12-02 08:1x 게시)

- 영상: `downloads/Day25_심야흉통_쇼츠.mp4` · 49.65초 · 1080×1920 · 24fps · 종이인형 10비트(보람·닥터 온·가온, Typecast `ssfm-v31`)
- URL: https://youtube.com/shorts/C9UwsWAS0o4 (영상 ID `C9UwsWAS0o4`) · 전체공개 · 아동용 아님 · 변경/합성 콘텐츠 `예`
- 제작: `generate_day25_shorts.py`(대본 `video/shorts_script.md`, 비트 타임 `video/scene_times.json`), 자막 `make_day25_srt.py` → `work/day25_{ko,en,ja}.srt`·`subtitles/`
- 메타데이터: `video/youtube_metadata.md` (한/영/일 제목·설명·타임스탬프·태그 15개)
- 다국어: 영어·일본어 제목·설명 게시, 수동 자막 한/영/일 3종 게시
- 첫 댓글: 칼럼 `224500673176` + 블로그 링크, `@promokorea` 고정
- 검증 스크린샷: `downloads/2026-12-02-day25-studio-공개상태.png`, `downloads/2026-12-02-day25-공개-고정댓글.png`, `downloads/2026-12-02-day25-shorts-공개재생.png`, `downloads/2026-12-02-day25-studio-다국어-자막.png`
- 슬랙: `#reels` 스레드 `1795757186.521619` → ts `1796167751.762889` / `#pickle-geongtae` 스레드 `1795551313.480359` → ts `1796167757.490709`
- 판단: 제공 삽화 6장은 캐릭터·메모지가 포함된 블로그용 1200×900이라 영상에 얹으면 이중 노출 — 영상은 Day 23·24와 같은 종이인형+메모지+자막 구성으로 통일.

## 다음 회차 참고

- 네이버 태그 입력은 공백에서 단어별로 쪼개지므로 `#밤에가슴답답한이유`처럼 붙여 쓴 단일 토큰으로 넣어야 한다.
- githack 페이지를 복사할 때 이미지가 아직 로딩 전이면 일부 `<img>`가 붙여넣기에서 빠진다. 페이지를 탭으로 열어 이미지 로딩(`naturalWidth>0`)을 확인한 뒤 복사한다.
- 임상 칼럼은 카테고리 `임상·전문가 칼럼`(categoryNo 11)으로 발행한다.
