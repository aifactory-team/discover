# Form / Input

## 요약
KIST의 입력 컴포넌트는 두 패턴이 지배적이다.
1. **검색 입력** (`.search_wrap .input`) — 1px 레드 보더 + 우측 아이콘 버튼 일체형
2. **만족도 라디오** (`.satis_info ul.row` 안의 radio) — 가로 5단 평가 라디오 + 자유 입력 + 제출 버튼

## 발견 위치
- Search: pages/index `section#section1 .search_wrap` (히어로 내부) + `header .total_sch_wrap` (헤더 통합검색)
- Satisfaction radio: footer `.satis_info` (정보만족도)

---

## 1) Search Input

### HTML 골격

```html
<div class="kist-search">
  <p class="txt kimm">SEARCH</p>
  <div class="input">
    <input type="text" placeholder="[SEARCH_PLACEHOLDER]" title="검색어 입력">
    <button type="button" class="search_btn">
      <span class="blind">검색</span>
      <svg viewBox="0 0 512 512" aria-hidden="true"><!-- magnifier --></svg>
    </button>
  </div>
  <div class="hash_tag">
    <a href="#"><span>[HASHTAG_1]</span></a>
    <a href="#"><span>[HASHTAG_2]</span></a>
  </div>
</div>
```

### 핵심 스타일 (computed 직접 측정)

#### `input` / `input[type=text]`
| 속성 | 값 |
|------|---|
| background | `var(--kist-surface)` |
| border | `1px solid var(--kist-ui-accent)` (입력 보더 전용 액센트 — `#D84725`) |
| border-radius | `var(--kist-radius-none)` |
| width | `100%` |
| height | `65px` |
| padding | `var(--kist-space-px) var(--kist-space-5) var(--kist-space-0) var(--kist-space-5)` |
| font-family | `var(--kist-font-sans)` |
| font-weight | `var(--kist-fw-regular)` |
| font-size | `var(--kist-fs-input)` |
| line-height | `var(--kist-lh-input)` |
| color | `var(--kist-ink)` |
| cursor | `text` |

#### `.search_btn` (input 옆 아이콘 버튼)
- background transparent, border 0
- 좌측 `1px solid var(--kist-ui-accent)` (input과 같은 보더)
- svg fill: `currentColor` → 기본 `var(--kist-ink)`, hover 시 `var(--kist-ui-accent)`

#### `.txt.kimm` (입력 위 "SEARCH" 라벨)
- font-family: `var(--kist-font-display)`
- font-size: `var(--kist-fs-display)` / line-height `var(--kist-lh-display)`
- color: `var(--kist-surface)` 또는 `var(--kist-ink)` (배경에 따라)

---

## 2) Radio Group + 자유 입력 (만족도 평가)

### HTML 골격

```html
<div class="kist-rating">
  <div class="row">
    <p class="txt">[QUESTION]</p>
    <ul class="row">
      <li>
        <input type="radio" id="satisFull"   name="select_satis" value="on">
        <label for="satisFull">[RATING_1]</label>
      </li>
      <li>
        <input type="radio" id="satisFact"   name="select_satis" value="on">
        <label for="satisFact">[RATING_2]</label>
      </li>
      <li>
        <input type="radio" id="satisNormal" name="select_satis" value="on">
        <label for="satisNormal">[RATING_3]</label>
      </li>
      <li>
        <input type="radio" id="unsatisFact" name="select_satis" value="on">
        <label for="unsatisFact">[RATING_4]</label>
      </li>
      <li>
        <input type="radio" id="satisHate"   name="select_satis" value="on">
        <label for="satisHate">[RATING_5]</label>
      </li>
    </ul>
  </div>
  <div class="row mt_2">
    <input type="text" class="evaluateInfo" title="평가 의견 입력" value="">
    <button class="kist-btn kist-btn--gray" type="button">[SUBMIT_LABEL]</button>
  </div>
  <div class="btn-wrap close">
    <button title="닫기" type="button"><span class="hide">닫기</span></button>
  </div>
</div>
```

### 스타일 노트
- `<input type="radio">`는 브라우저 기본 (커스텀 미관측)
- `label`은 `var(--kist-font-sans)` 14px 정도
- 자유 입력(`.evaluateInfo`)은 위 search input과 동일 보더(`1px solid var(--kist-ui-accent)`) 패턴 가능성 높음

---

## 공통 동작
- focus → 보더 컬러 `var(--kist-ui-accent)` 유지 + `box-shadow: var(--kist-shadow-focus)`
- disabled → `opacity: var(--kist-opacity-disabled)`, pointer-events none
- error → 보더 + 라벨 컬러 `var(--kist-brand-primary)` 강조 + 헬프 텍스트 표시

## 시각 참조
- Search input: `_workspace/01_raw/screenshots/index_1440.png` 우측 하단 흰 박스 (약 850,540 ~ 1410,640)
- Rating: 스크린샷 미포함 (footer 클릭 시 노출되는 collapse 영역)
