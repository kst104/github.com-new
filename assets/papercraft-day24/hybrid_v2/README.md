# Day 24 페이퍼크래프트 × 캐릭터 교차편집 (hybrid v2)

저장소 안에서 바로 도는 버전이다. 자산 위치·클론 방법은 상위 `README.md`를 먼저 본다.

- 완성 참조본: `../reference/day24-hybrid-v2-reference.mp4` (1920×1080, 24fps, 2:13.75, 15.2MB, -16.1 LUFS)
- 12컷 그리드: `../reference/day24-12cut-preview.png`
- 표지·사이렌 미리보기: `../reference/stop-sign-siren-preview.mp4` · `.png`

## 구성 (최종 영상 기준 타임코드)

| 세그먼트 | 시작 | 끝 | 길이 |
| --- | --- | --- | --- |
| bridge_op (출발→1정류장) | 0.00 | 14.63 | 14.63 |
| card1 `( 원인 )` | 14.18 | 16.13 | 1.95 |
| sect1 캐릭터·원인 | 15.68 | 35.35 | 19.67 |
| bridge_b12 (1→2 정류장) | 34.90 | 39.44 | 4.54 |
| card2 `( 진단 )` | 38.99 | 40.94 | 1.95 |
| sect2 캐릭터·진단 | 40.49 | 61.66 | 21.17 |
| bridge_b23 (2→3 정류장) | 61.21 | 65.63 | 4.42 |
| card3 `( 치료 )` | 65.18 | 67.13 | 1.95 |
| sect3 캐릭터·치료 | 66.68 | 97.93 | 31.25 |
| bridge_b34 (3→4 정류장) | 97.48 | 102.19 | 4.71 |
| card4 `( 예방 · 주의 )` | 101.74 | 103.69 | 1.95 |
| sect4 캐릭터·예방·주의 | 103.24 | 117.20 | 13.96 |
| end_mixed (주행+엔딩 카드) | 116.75 | 133.75 | 17.00 |

모든 경계는 0.45초 크로스디졸브. 카드 클립은 1.95초이므로 **완전히 보이는 구간이 약 1.05초**(앞뒤 디졸브 제외).

## 표준 리듬 — 정거장 표지 + 삐요삐요 사이렌

```
구급차 주행 (사이렌 + 우상단 '정거장 N · 원인' 표지가 먼저 보임)
  → 정차 (사이렌 멈춤, 표지가 '도착'으로 강조)
  → 약 1초 글씨 전환 카드 ( ( 원인 ) … )
  → 캐릭터 해설
```

```bash
cd assets/papercraft-day24/hybrid_v2
python3 build_v2.py signed ko            # -> ../bridges_signed/ko/bridge_{op,b12,b23,b34,end}.mp4
python3 build_v2.py signed en            # 영어 MedFact Check 표기
python3 build_v2.py signed ja            # 일본어 医療の真実チェック 표기
python3 build_v2.py assemble bridges_signed/ko
```

| 브리지 | 길이 | 도착 | 표지 등장 | 사이렌 정지 |
| --- | --- | --- | --- | --- |
| op | 14.63 | 13.95 | 6.25 | 13.95 |
| b12 | 4.50 | 3.66 | 0.05 | 3.66 |
| b23 | 4.35 | 3.47 | 0.05 | 3.47 |
| b34 | 4.71 | 3.59 | 0.05 | 3.59 |
| end | 16.98 | — | 없음 | 없음(앰비언스만) |

- 표지: 우상단 종이 팻말. `정거장 N · 원인/진단/치료/예방·주의` · EN `Stop N · Cause…` · JA `停留所N · 原因…`.
  0.55초 페이드 인 → 도착 0.10초 전 오렌지 테두리 + `도착` 꼬리표 → 다음 카드로 넘어가며 페이드 아웃.
  (b34에서 병원 건물이 화면 왼쪽·중앙 상단을 덮어서 **우상단 고정**.)
- 사이렌: `../audio/siren.wav`(6초 루프 950↔700Hz, **-23 LUFS**), 브리지 믹싱 볼륨 0.9 → 브리지 실측 약 -24 LUFS,
  도착 0.62초 전 페이드아웃으로 **정차 순간 무음**(-70 LUFS 바닥).
- 생성기: `../tools/make_siren.py`(루프 이음매 없음·LUFS 자동 보정), `signs.py`(표지·브리지 렌더).

## 파일

- `../bridges_signed/{ko,en,ja}/bridge_*.mp4` — **표준 브리지**. 무자막 원본 + 정거장 표지 + 사이렌. 그대로 복사해 쓴다.
- `../bridges_signed/{lang}/signs/` — 언어·정거장별 표지 PNG(approach/arrived 2종).
- `cards/card1~4.png`, `cards/endcard.png` — 전환 타이틀·엔딩 카드의 **모양 기준**(`cards` 명령이 다시 그린다.
  mp4는 만들 때마다 생기므로 저장소에는 두지 않는다).
- `sect1~4.mp4` — `engine/paperdoll_long_16x9.py`로 렌더한 캐릭터 설명 컷(그때그때 생성).
  음성은 `../audio/beat01~18.mp3`(기존 Typecast) 재사용, 무료.
- `signs.py` — 정거장 표지·사이렌 브리지 생성기(`preview` 모드로 표지 합성 미리보기 가능).
- `build_v2.py` — 전체 재현 스크립트.
  `info`, `signed ko|en|ja`, `cards [--lang ko|en|ja]`, `sect 1|2|3|4`, `endcard [브리지폴더]`, `assemble [브리지폴더]`
- `papercraft_cfg.py` — 경로·ffmpeg·폰트 자동 탐색(환경변수 `FFMPEG`·`PAPERCRAFT_FONT`·`PAPERCRAFT_ENGINE`·`PAPERCRAFT_OUT`).
- `cards.json` — (회차용) 카드·엔딩 문구. 없으면 Day 24 기본값을 쓴다.

## cards.json (회차 문구를 코드 수정 없이)

```json
{
  "header": {"ko": "Day 27 · 겨울 한파와 동상",
             "en": "Day 27 · Cold Snap & Frostbite",
             "ja": "Day 27 · 寒波と凍傷"},
  "cards": {
    "ko": [
      {"key": "card1", "no": "1", "frame": "( 원인 )", "title": "…", "sub": "…"},
      {"key": "card2", "no": "2", "frame": "( 진단 )", "title": "…", "sub": "…"},
      {"key": "card3", "no": "3", "frame": "( 치료 )", "title": "…", "sub": "…"},
      {"key": "card4", "no": "4", "frame": "( 예방 · 주의 )", "title": "…", "sub": "…"}
    ],
    "en": [ … ], "ja": [ … ]
  },
  "endcard": {
    "ko": {"conclusion": ["…", "…"], "signature": "잘.의.정.바였습니다",
           "next": "다음 편 · …", "big_no": "27"},
    "en": {"conclusion": ["…", "…"], "signature": "This was MedFact Check.",
           "next": "Next · …", "big_no": "27"}
  }
}
```

```bash
python3 build_v2.py cards --spec ../회차/cards.json --lang en
python3 build_v2.py endcard bridges_signed/en --spec ../회차/cards.json --lang en
```

## 인수인계 메모

- 영어·일본어판 브리지는 `signed en`·`signed ja`로 뽑으면 표지 문구만 그 언어로 바뀐다(3D 재렌더 없음).
- 카드·캐릭터 컷은 `--lang`과 그 언어 음성만 바꿔 재렌더하면 된다.
- 카드 배경에는 페이퍼크래프트 앰비언스(`../audio/paper.wav`)를 옅게 깔아 전환이 끊기지 않게 했다.
- 각 섹션 시작에 0.38초 리드인을 두어 디졸브가 끝난 뒤 음성이 시작된다.
- 엔딩 카드는 5.15초 지점부터 0.9초 디졸브로 병원 지붕 글씨를 덮는다(원본 나레이션은 그대로).
- 정거장 시각(`../timeline.js`의 `stations[].start`)을 바꾸면 표지·사이렌 시각은 자동으로 따라간다.
- 무자막 원본은 `../film/film_nosub_1280x720_12fps.mp4`(JPG 1,586장을 묶은 것). `../frames/film/`에 JPG를 풀어 두면 그쪽을 먼저 쓴다.
