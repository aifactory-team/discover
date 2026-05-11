# 슬라이드 카테고리 — 레이아웃 패턴 카탈로그 (v2 Modern)

KIST 발표자료의 모든 슬라이드 카테고리. architect는 outline 작성 시 카테고리를 이 목록에서 선택하고, builder는 카테고리별 합성 레시피를 적용한다.

## 빌드 전략 매트릭스

| Category | 처리 방식 | 베이스 슬라이드 |
|----------|---------|-------------|
| `title` | clone + TextBox/그룹 텍스트 치환 | 원본 0 |
| `agenda` | clone + 그룹1 내부 항목 텍스트 3개 치환 | 원본 1 |
| `content-timeline` | clone + 제목만 치환 | 원본 2 |
| `content-yearline` | clone + 제목만 치환 | 원본 3 |
| `content-section-divider` | clone + body 클리어 + 모던 합성 | 원본 1 |
| `content-bullet` | clone + body 클리어 + 모던 합성 | 원본 1 |
| `content-card-grid` | clone + body 클리어 + 모던 카드 | 원본 1 |
| `content-comparison` | clone + body 클리어 + 2-card grid | 원본 1 |
| `content-image-text` | clone + body 클리어 + 좌이미지+우텍스트 | 원본 1 |
| `closing` | clone + body+title 클리어 + 중앙 vcenter | 원본 1 |

> **핵심 원칙**: 신규 합성은 chrome(KIST 로고, 좌측 컬러바, 디바이더 라인, 푸터, 페이지 번호)을 절대 만지지 않는다. `remove_zones(['body', 'title', 'side_label'])`로 본문 영역만 클리어 후 새 콘텐츠를 합성한다.

## 목차

- [`title`](#title) — 타이틀 슬라이드
- [`agenda`](#agenda) — 목차 슬라이드
- [`content-section-divider`](#content-section-divider) — 섹션 구분
- [`content-bullet`](#content-bullet) — 일반 본문
- [`content-card-grid`](#content-card-grid) — 카드 격자
- [`content-image-text`](#content-image-text) — 이미지+텍스트
- [`content-timeline`](#content-timeline) — 시간순 (원본 보존)
- [`content-yearline`](#content-yearline) — 연도축 (원본 보존)
- [`content-comparison`](#content-comparison) — A vs B
- [`closing`](#closing) — 마무리/Q&A

---

## `title`

원본 Slide 0(타이틀)을 그대로 복제하여 KIST 캠퍼스 야간 사진을 보존. 메인 텍스트박스(TextBox 8, 4.59×1.23)와 우하단 그룹 10의 발표자 직책/이름을 치환.

### outline JSON

```json
{
  "index": 1,
  "category": "title",
  "title": "메인 제목",
  "subtitle": "부제",
  "affiliation": "한국과학기술연구원 · OO연구단",
  "speaker": "홍길동"
}
```

### 결과
- 사진 풀-블리드 보존
- 메인 텍스트: 흰색 36pt Bold + 부제 20pt
- 우하단 직책/이름: 흰색 강제

---

## `agenda`

원본 Slide 1(목차)을 그대로 복제. 좌측 sankey 이미지, "목 차" 세로 라벨, 우상단 KIST 로고, 좌상단 주황 마커, 좌측 컬러바가 모두 보존된다. 우측 그룹1 내부 텍스트박스 3개(top 좌표로 정렬)를 outline.items로 치환.

### outline JSON

```json
{
  "index": 2,
  "category": "agenda",
  "title": "목차",
  "items": [
    "AI 에이전트의 정의와 기원",
    "에이전트 아키텍처 핵심 패턴",
    "멀티 에이전트 협업과 실전 사례"
  ]
}
```

### 결과
- I/II/III 박스: 원본 미니멀 스타일 유지
- 항목 텍스트: 맑은 고딕 강제 (영문 Serif fallback 회피)
- 최대 5개 항목까지 지원

---

## `content-section-divider` (Modern)

```
┌──────────────────────────────────────────────┐
│ (상단 chrome — 헤더 박스)        [KIST 로고] │
│                                              │
│┃                                              │
│┃   0 1   │   에이전트 아키텍처                │
│┃         │     핵심 패턴                      │
│┃                                              │
│  학회 푸터                          [페이지] │
└──────────────────────────────────────────────┘
```

- Roman 'I'/'II' → 두자리 숫자 '01'/'02'/'03' 변환
- 좌측 큰 숫자: 130pt Bold, 색상 `border_light` (#E5E7EB, 옅은 회색)
- 가는 수직 디바이더: width 0.04 inches, height 1.8 inches, fill `primary`
- 우측 제목: 36pt Bold, `primary`, vertical center

```json
{
  "index": 3,
  "category": "content-section-divider",
  "section_number": "II",
  "title": "에이전트 아키텍처 핵심 패턴"
}
```

---

## `content-bullet` (Modern)

```
┌──────────────────────────────────────────────┐
│ 슬라이드 제목                   [KIST 로고]  │
│─────────────────────────────────────────────  │
│┃                                              │
│┃   핵심 메시지 (Bold, 22pt, primary)          │
│┃                                              │
│┃   ■  Bullet 1                                │
│┃   ■  Bullet 2                                │
│┃   ■  Bullet 3                                │
│┃                                              │
│  학회 푸터                          [페이지] │
└──────────────────────────────────────────────┘
```

- 헤드라인: 22pt Bold, `primary`, line spacing 1.3
- 정사각형 마커 `■` 9pt `primary` + 본문 15pt `text_body`, line spacing 1.5
- bullet 3~5개 권장

```json
{
  "category": "content-bullet",
  "title": "AI 에이전트란 무엇인가",
  "headline": "환경을 인식하고, 추론하며, 행동하는 자율적 소프트웨어 개체",
  "bullets": [
    "Perception — 환경 관찰",
    "Reasoning — LLM 추론",
    "Action — 도구 호출",
    "Memory — 일관성 유지"
  ]
}
```

---

## `content-card-grid` (Modern)

```
┌──────────────────────────────────────────────┐
│ 슬라이드 제목                   [KIST 로고]  │
│─────────────────────────────────────────────  │
│┃                                              │
│┃  ┌─────────┐  ┌─────────┐  ┌─────────┐      │
│┃  │ 헤드라인 │  │ 헤드라인 │  │ 헤드라인 │      │
│┃  │         │  │         │  │         │      │
│┃  │  본문   │  │  본문   │  │  본문   │      │
│┃  │         │  │         │  │         │      │
│┃  └─────────┘  └─────────┘  └─────────┘      │
│  학회 푸터                          [페이지] │
└──────────────────────────────────────────────┘
```

- 카드 수: 2~4개 (5개 이상 분할 권장)
- 카드 스타일: 흰 fill + `#E5E7EB` 외곽선 0.5pt + 부드러운 그림자 (alpha 12%) + corner adj 0.10
- 카드 내부: vertical center, padding 0.35 inches, CENTER 정렬
- 헤드라인 20pt Bold `primary` + 본문 13.5pt `text_body` line spacing 1.5

```json
{
  "category": "content-card-grid",
  "title": "세 가지 핵심 아키텍처 패턴",
  "cards": [
    {"headline": "ReAct", "body": "Reasoning + Acting의 교차 반복.\n생각→행동→관찰→다시 생각."},
    {"headline": "Plan-and-Execute", "body": "전체 계획 수립 후 단계별 실행.\n복잡한 다단계 작업에 강점."},
    {"headline": "Reflection", "body": "행동 후 자체 평가·수정.\n품질 향상과 자기 교정에 효과적."}
  ]
}
```

> `body`에 `\n`을 넣으면 각 줄이 별도 paragraph로 들어가 가독성 향상.

---

## `content-image-text` (Modern)

```
┌──────────────────────────────────────────────┐
│ 슬라이드 제목                   [KIST 로고]  │
│─────────────────────────────────────────────  │
│┃  ┌──────────────┐  헤드라인 (20pt Bold)      │
│┃  │              │                            │
│┃  │   이미지     │  ■  Bullet 1               │
│┃  │   /          │  ■  Bullet 2               │
│┃  │   다이어그램  │  ■  Bullet 3               │
│┃  └──────────────┘                            │
│  학회 푸터                          [페이지] │
└──────────────────────────────────────────────┘
```

- 좌측 (0.7, 2.3, 5.5×4.4): 이미지 또는 모던 placeholder (옅은 회색 bg + 둥근 모서리 + 캡션)
- 우측 (6.6, 2.3, 6.1×4.4): 헤드라인 + bullet
- 이미지 placeholder: `bg_subtle` 배경, 외곽선 `border_light`, 캡션 `text_subtle`

```json
{
  "category": "content-image-text",
  "title": "AI 자율연구 플랫폼",
  "headline": "사람과 AI의 협업으로 연구 가속화",
  "bullets": [
    "Adam (2004): 최초 자율 지식 발견",
    "Eve (2010): 지능형 스크리닝",
    "Genesis (2024): 귀추 추론 기반 혁신"
  ],
  "image_caption": "Genesis HW/DB 다이어그램"
}
```

---

## `content-timeline` (원본 보존)

원본 Slide 2의 곡선 연결 사진 카드 타임라인을 그대로 복제하고 **제목만 치환**한다. 복잡한 다이어그램은 사용자가 PowerPoint에서 직접 편집 권장.

```json
{
  "category": "content-timeline",
  "title": "과학기술 발전사"
}
```

---

## `content-yearline` (원본 보존)

원본 Slide 3의 가로 연도축(2004~2025) 사건 카드를 그대로 복제하고 제목만 치환.

```json
{
  "category": "content-yearline",
  "title": "자율실험 플랫폼 진화"
}
```

---

## `content-comparison`

`content-card-grid`의 2-card 변형. cards 2개 또는 bullets 2개로 자동 변환.

```json
{
  "category": "content-comparison",
  "title": "모델 vs 에이전트",
  "cards": [
    {"headline": "LLM 모델", "body": "주어진 입력에 한 번 응답.\n도구·기억·계획 없음."},
    {"headline": "AI 에이전트", "body": "목표를 받아 다단계 추론.\n도구 호출 + 기억 사용."}
  ]
}
```

---

## `closing` (Modern)

```
┌──────────────────────────────────────────────┐
│ (상단 chrome)                   [KIST 로고]  │
│                                              │
│┃                                              │
│┃                                              │
│┃            감사합니다 (54pt Bold)            │
│┃                                              │
│┃   김태영 · AI Factory · email@example.com   │
│┃                                              │
│  학회 푸터                          [페이지] │
└──────────────────────────────────────────────┘
```

- 헤드라인 + 연락처를 단일 textbox에 묶어 vertical center
- 헤드라인 54pt Bold `primary`
- 연락처 15pt `text_muted`, 헤드라인과 36pt space_after로 분리

```json
{
  "category": "closing",
  "headline": "감사합니다",
  "contact": "김태영 · AI Factory · tykim@aifactory.page"
}
```

---

## 카테고리 선택 가이드 (architect용)

| 콘텐츠 패턴 | 권장 카테고리 |
|------------|-------------|
| 발표 소개 | `title` |
| 목차 | `agenda` |
| 섹션 전환 | `content-section-divider` |
| 한 주제 설명 (3~5 항목) | `content-bullet` |
| 2~4개 동등 항목 비교 | `content-card-grid` |
| 2개 항목 비교 | `content-comparison` |
| 다이어그램+설명 | `content-image-text` |
| 시간 흐름 (이벤트 중심) | `content-timeline` |
| 시간 흐름 (연도 중심) | `content-yearline` |
| 마무리 | `closing` |

## 본문 슬라이드 5장 룰

학술 발표 1시간 = 약 20~30장 권장. 한 슬라이드 한 메시지 원칙. 본문이 너무 많으면 슬라이드를 분할.

```
slides = ceil((duration_min - intro - closing) / avg_minutes_per_slide)
# 평균 1.5~2분/slide → 30분이면 12~15장
```
