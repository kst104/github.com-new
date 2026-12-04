# 페이퍼크래프트 마스터 — 24fps · 저각도 · 피사체 1.5배 (2026-12-04 확정 기본값)

『잘.의.정.바』 교차편집 영상의 **기본 무대**다. 승태 님이 2026-12-04 실험판
(`downloads/2026-12-04-day27-kr-24fps-lowangle-exp.mp4`)을 보고
**"이 마스터를 기본값으로 하고, 기존 영상 교체는 안 해도 돼"**라고 확정했다.
2026-12-05 제작분부터 이 마스터를 쓴다.

## 규격 (고정)

| 항목 | 값 |
| :--- | :--- |
| 해상도·비율 | 1920×1080 · 16:9 |
| 프레임 | **진짜 24fps** (1/24초마다 새로 그린 1,083프레임 · 12fps 업스케일 아님 · 홀드/중복 프레임 0) |
| 카메라 | **저각도** — 주행 피치 **37°**(기존 47°), 정거장 정차 시 **34°**(기존 45.5°) |
| 피사체 크기 | 카메라 거리 **31**(기존 50, 약 0.62배) → 구급차·건물·나무·사람이 화면에서 **약 1.5배** |
| 엔딩(병원 도착) | 같은 각도에서 거리 +18로 뒤로 빠져 병원 벽이 화면을 덮지 않게 |
| 색 | JPEG 원본(full) → **tv(limited) 변환 후 bt709 태깅** |
| 완성본 | 20MB 이하(조립 후 경량 인코딩), -16 LUFS · TP -1.5dB |

## 폴더

```
scene.js            # 무대. SCENE_VERSION 'v6-lowangle', fps 24, pitch 37-1.2w, dist 31-2.2w
timeline.js         # 비트·정거장 시각(고정)
harness.js          # 캔버스 러너(index.html) — 다시 렌더할 때만 쓴다
lib/                # paperkit 2D/3D, 종이 질감·모션
master/             # ★ 무자막·무표지·무사이렌 마스터 클립 5개(1920×1080·24fps·앰비언스만)
  bridge_op.mp4     14.58s   (0.00–14.60)
  bridge_b12.mp4     4.50s   (34.60–39.10)
  bridge_b23.mp4     4.38s   (60.60–64.95)
  bridge_b34.mp4     4.71s   (96.70–101.40)
  bridge_end.mp4    16.96s   (115.20–132.18)
signs.py            # 정거장 표지 판(placard) — ko/en/ja
signs_v2.py         # ★ 마스터 클립 위에 표지+사이렌을 얹어 브리지 5개 생성
siren.wav           # 삐요삐요 2톤 6초 루프(-23 LUFS)
```

합계 22.7MB. 프레임 시퀀스(465MB)는 저장소에 두지 않는다 — 마스터 클립이 그 역할을 한다.

## 매일 쓰는 법 (3D 재렌더 없음)

```bash
# 1) 언어별 브리지 5개 — 같은 마스터 클립을 ko·en·ja가 그대로 재사용한다
python3 signs_v2.py ko        # -> bridges/ko/bridge_{op,b12,b23,b34,end}.mp4 + bridges/ko/signs/*.png
python3 signs_v2.py en
python3 signs_v2.py ja

# 2) 그 회차 폴더의 cards / sect / endcard / assemble 은 assets/papercraft-day24/hybrid_v2 의
#    build_v2.py 를 그대로 쓰되, 브리지 폴더만 위에서 만든 bridges/{lang} 를 넘긴다.
#    예) python3 build_v2.py assemble ../../papercraft-v2-24fps/bridges/ko
```

- 브리지 5개는 **회차마다 다시 만들 필요가 없다.** 정거장 시각(`timeline.js` `stations[].start`)이나
  표지 문구(`signs.py` `WORDS`)를 바꿀 때만 `signs_v2.py`를 다시 돌린다.
- `signs_v2.py` 옵션: `--only b23` (한 구간), `--crf 20`(기본), `--signs-only`(표지 PNG만).
- 표지 없는 `end`(병원 도착·엔딩)는 마스터 클립을 그대로 복사해도 된다.

## 다시 렌더해야 할 때 (구도·길이를 바꾸는 경우만)

`scene.js`의 `view.dist`·`pitch`와 `cameraAt()` 값, `timeline.js`를 고친 뒤 프레임을 다시 뽑는다.
`index.html` + `harness.js`가 캔버스 렌더러다(헤드리스 크로미움 + 소프트웨어 GL, 1080p 24fps에서
**약 2.8초/프레임**). 브리지에 실제로 쓰는 5구간만 뽑으면 1,083프레임 ≈ 45~60분이다.
뽑은 JPG(`f%05d.jpg`, 1920×1080)로 마스터 클립을 다시 만들 때는
전체 프레임을 `frames/`에 두고 `scale=in_range=full:out_range=tv`로 tv 범위 변환하는 것을 잊지 않는다.

## 검수 (한 번씩)

```bash
# 표지가 제대로 얹혔는지 — 도착 직전 프레임 한 장
ffmpeg -y -ss 3.7 -i bridges/ko/bridge_b23.mp4 -frames:v 1 chk.jpg
# 주행 중 사이렌(-24 LUFS) / 정차 뒤 무음(-70 LUFS)
ffmpeg -hide_banner -ss 0.8 -t 0.8 -i bridges/ko/bridge_b23.mp4 -af ebur128 -f null /dev/null 2>&1 | grep " I:"
ffmpeg -hide_banner -ss 3.5 -t 0.8 -i bridges/ko/bridge_b23.mp4 -af ebur128 -f null /dev/null 2>&1 | grep " I:"
```

## 이전 마스터(12fps · 720p · 내려다보는 각도)

`assets/papercraft-day24/`의 조립 스크립트·카드·음성 자산은 그대로 남아 있다.
다만 **브리지는 이 폴더의 것을 쓴다** — 예전 `bridges_signed/`(12fps 업스케일)와
`film/film_nosub_1280x720_12fps.mp4`는 2026-12-04에 저장소 용량(1GB 한도) 때문에 정리했다.
이미 올라간 지난 회차 영상은 다시 만들지 않는다.
