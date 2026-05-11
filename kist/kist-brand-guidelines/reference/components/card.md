# Card

## 요약
KIST 사이트는 슬라이드(slick) 형태로 카드가 노출되는 패턴이 지배적이다. 3가지 주요 카드 변종:
1. **News card** (notice_slide) — 카테고리 라벨 + 제목 + 본문 발췌 + 날짜 (텍스트 위주)
2. **Publication card** (service_slide) — 썸네일 이미지 + 제목 + 날짜 (KISToday/Defense Tech)
3. **Interview card** (interview_slide) — 정사각 썸네일 + 한 줄 제목 (image-first)

## 발견 위치
- News card: pages/index `section#section2 .notice_slide` (KIST 소식)
- Publication card: pages/index `section#section3 .service_slide` (발간물)
- Interview card: pages/index `section#section6 .interview_slide` (연구인터뷰)

---

## 1) News Card (텍스트 위주)

```html
<li class="kist-card kist-card--news">
  <a href="#">
    <p class="category">[CATEGORY]</p>
    <p class="title">[NEWS_TITLE]</p>
    <p class="sub_con">[NEWS_EXCERPT]</p>
    <div class="date_wrap">
      <p class="date">[YYYY - MM - DD]</p>
    </div>
  </a>
</li>
```

### 핵심 스타일
| selector | 속성 | 값 |
|----------|------|---|
| `li` (slick-slide) | width | `479px` |
| `.category` | color | `var(--kist-brand-primary)` (KIST 시그니처 레드) |
| `.category` | font-family | `var(--kist-font-display)` |
| `.title` | font-family | `var(--kist-font-sans)` |
| `.title` | font-weight | `var(--kist-fw-medium)` |
| `.title` | font-size | `~24px` (slick 카드 제목) |
| `.sub_con` | color | `var(--kist-warm-gray)` (본문 발췌) |
| `.date` | font-family | `var(--kist-font-display)` |
| `.date` | font-size | `~14px` |

---

## 2) Publication Card (썸네일 위주)

```html
<li class="kist-card kist-card--publication">
  <a href="#">
    <div class="img">
      <img src="[THUMB_URL]" alt="[ALT]">
    </div>
    <div class="txt">
      <p class="tit">[PUBLICATION_TITLE]</p>
      <div class="date_wrap">
        <p class="date">[YYYY - MM - DD]</p>
      </div>
    </div>
  </a>
</li>
```

### 핵심 스타일
| selector | 속성 | 값 |
|----------|------|---|
| `li` (slick-slide) | width | `368px` |
| `.img > img` | width | `100%` (object-fit cover) |
| `.tit` | font-family | `var(--kist-font-sans)` |
| `.tit` | font-weight | `var(--kist-fw-medium)` ~ `var(--kist-fw-bold)` |
| `.date` | font-family | `var(--kist-font-display)` |

---

## 3) Interview Card (image-first)

```html
<li class="kist-card kist-card--interview">
  <a href="#" title="[INTERVIEW_TITLE]">
    <div class="img_wp">
      <img src="[THUMB_URL]" alt="[ALT]">
    </div>
    <div class="txt_wp">
      <p class="t">[INTERVIEW_TITLE]</p>
    </div>
  </a>
</li>
```

### 핵심 스타일
| selector | 속성 | 값 |
|----------|------|---|
| `li` (slick-slide) | width | `363px` |
| `.img_wp` | aspect | ~1:1 |
| `.t` | font-family | `var(--kist-font-sans)` |
| `.t` | font-weight | `var(--kist-fw-medium)` |
| `.t` | line clamp | 2~3줄 |

---

## 공통 동작 (slick)
- 외부 화살표: `.slide_prev` / `.slide_next` (Material Icons `chevron_left` / `chevron_right`)
- 더보기 링크: `.more_link` (Material Icons `add`)
- `.slick-current.slick-active` 상태에서 강조 가능

## 상태/변종
- hover 시 `a` 자체에 underline 또는 카드 상승(transform translateY(-4px) 추정 — computed 미확인)
- focus 시 `outline: 1px solid var(--kist-link)`

## 시각 참조
`_workspace/01_raw/screenshots/index_1440.png`
- News card 영역: 약 770,200 ~ 1440,560
- Publication card / Interview card 영역: 페이지 스크롤 하단 (스크린샷에는 일부만 노출)
