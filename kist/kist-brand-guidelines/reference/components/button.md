# Button

## 요약
KIST 버튼은 크게 3계열로 나뉜다.
1. **Primary CTA** (`.btn_bl.kimm`) — 진하게 채워진 액션 버튼 (히어로 하단 "KIST 홈페이지" 등)
2. **Outline / Ghost** (`.btn.w_large.fw_500.border1.f_cyan.popup`) — 팝업 내 보조 액션
3. **Filled gray** (`.btn.w_medium.ml_1.f_white.bg_gray`) — 폼 제출(예: "평가하기")
4. **Icon-only Button** (`button` 직접) — 슬라이드 prev/next, 검색 토글 등 (background transparent)

## 발견 위치
- Primary: pages/index section#section7 "서울바이오 허브 바로가기"
- Outline: pop-wrap 내 "이전 개인정보 처리방침 보기"
- Filled gray: footer satis_info 내 "평가하기"
- Icon-only: 슬라이더 컨트롤, 헤더 검색 토글

---

## 1) Primary CTA

```html
<a href="#" class="kist-btn kist-btn--primary" title="새창으로 열기">[CTA_LABEL]</a>
```

```css
.kist-btn--primary {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  height: 45px;
  padding: var(--kist-space-0) var(--kist-space-6);
  background: var(--kist-cta);              /* = var(--kist-brand-primary) — KIST 시그니처 레드 */
  color: var(--kist-surface);
  font-family: var(--kist-font-display);    /* `.kimm` modifier */
  font-weight: var(--kist-fw-medium);
  font-size: var(--kist-fs-body);
  line-height: var(--kist-lh-tight);
  border: 0;
  border-radius: var(--kist-radius-none);   /* KIST 사이트는 직각 버튼 기본 */
  cursor: pointer;
}
.kist-btn--primary:hover {
  background: var(--kist-brand-primary-dark);  /* 60주년 그라디언트 다크 스톱 (#98260F) */
}
```

기준 측정: `.btn` (computed) width `263.75px`, height `45px`, `display: flex; justify-content: center; align-items: center`, `text-align: center`.

---

## 2) Secondary / Outline (popup 내부 보조 액션)

```html
<a href="#" class="kist-btn kist-btn--secondary popup" data-id="service_pop01_2">[ACTION]</a>
```

```css
.kist-btn--secondary {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: var(--kist-space-3) var(--kist-space-4);
  background: transparent;
  color: var(--kist-link);                 /* = var(--kist-ui-blue) — f_cyan = --k_color1 */
  border: 1px solid var(--kist-link);
  font-family: var(--kist-font-sans);
  font-weight: var(--kist-fw-medium);
  font-size: 14px;
}
.kist-btn--secondary:hover {
  background: var(--kist-link-hover);      /* = var(--kist-ui-blue-hover) */
  color: var(--kist-surface);
}
```

원본 modifier 의미:
- `w_large` → 너비 큰 사이즈
- `fw_500` → font-weight 500
- `border1` → 1px 보더
- `f_cyan` → cyan(2a82d5) 텍스트
- `popup` → JS 팝업 트리거

---

## 3) Filled Gray (폼 액션)

```html
<button type="button" class="kist-btn kist-btn--gray">[ACTION]</button>
```

```css
.kist-btn--gray {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: var(--kist-space-2) var(--kist-space-4);
  background: var(--kist-warm-gray);       /* bg_gray — KIST 따뜻한 그레이 (#727069) */
  color: var(--kist-surface);              /* f_white */
  border: 0;
  font-family: var(--kist-font-sans);
  font-weight: var(--kist-fw-medium);
  font-size: 14px;
}
```

원본 modifier 의미:
- `w_medium` → 너비 중간
- `ml_1` → margin-left 1단위
- `f_white` → 흰 텍스트
- `bg_gray` → 회색 배경

---

## 4) Icon-only Button (캐러셀/검색 등)

```html
<button type="button" class="kist-btn kist-btn--icon">
  <span class="blind">[ARIA_LABEL]</span>
  <span class="material-icons-round">chevron_left</span>
</button>
```

```css
.kist-btn--icon {
  background: transparent;
  border: 0;
  color: inherit;
  cursor: pointer;
  font-size: var(--kist-fs-icon);    /* button base font-size from computed */
  width: 26px;
  height: 32px;
  display: inline-block;
}
```

기준 measurement: `button` computed → `color: var(--kist-surface)`, `font-family: var(--kist-font-noto)`, `font-size: var(--kist-fs-icon)`, `cursor: pointer`, `background: transparent`, `border: 0`.

---

## 5) Disabled (제안 — 원본 미관측, 토큰 정합성 위해 정의)

```html
<button class="kist-btn kist-btn--primary" disabled>[LABEL]</button>
```

```css
.kist-btn[disabled],
.kist-btn:disabled {
  opacity: var(--kist-opacity-disabled);
  cursor: not-allowed;
  pointer-events: none;
}
```

## 시각 참조
- Primary CTA: `_workspace/01_raw/screenshots/index_1440.png` (히어로 하단 KIST 홈페이지/60주년 기념 사이트 버튼 영역 — 약 380,440 ~ 980,500)
- Icon button: 히어로 우측 도트 컨트롤 옆 play/pause

> **Note**: 원본 `.btn` (단독) 클래스의 background는 transparent이고 안의 `<a>`나 modifier(`btn_bl`, `bg_gray`)가 실제 색을 들고 있다. 본 가이드는 modifier 분리해서 BEM-스타일로 정리.
