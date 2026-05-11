# T9 Token Mapping (raw → var)

> **Source**: `_workspace/02_tokens/tokens.css`
> **Scope**: 본 매핑은 T8에서 추출된 `_workspace/02_components/*.md`의 raw 값을 일괄 치환한 결과를 기록한다.
> **Date**: 2026-05-12

## 컬러

| Raw 값 (computed/CSS variable) | Token | 비고 |
|--------------------------------|-------|------|
| `#E03710` | `var(--kist-brand-primary)` | KIST 공식 wordmark 컬러 — CTA/카드 카테고리/탭 active |
| `#E03710` (의미: CTA) | `var(--kist-cta)` | brand-primary 의미적 별칭 |
| `#98260F` | `var(--kist-brand-primary-dark)` | 60주년 그라디언트 다크 스톱 — primary hover로 사용 |
| `#E54125` | `var(--kist-brand-primary-light)` | 60주년 그라디언트 라이트 스톱 |
| `#2A82D5` (= `--k_color1`) | `var(--kist-ui-blue)` / `var(--kist-link)` | 보조 블루 / 링크 / outline button |
| `#1750A2` (= `--hv_color`) | `var(--kist-ui-blue-hover)` / `var(--kist-link-hover)` | 링크 hover, depth01 hover |
| `#D84725` / `rgb(216, 71, 37)` (= `--k_color2`, `--dot_color`) | `var(--kist-ui-accent)` | input 보더, slick dot — 브랜드 레드와 분리된 UI accent |
| `#FFFFFF` / `rgb(255,255,255)` | `var(--kist-surface)` | body, modal, input background |
| `#000000` / `rgb(0,0,0)` | `var(--kist-ink)` | 본문 텍스트 |
| `#C8C8C8` / `rgb(200,200,200)` | `var(--kist-divider)` | footer top border, tab underline 등 |
| `#727069` | `var(--kist-warm-gray)` | logo_popup wordmark / `.bg_gray` / footer copyright / 본문 발췌 |

## 타이포그래피

| Raw font | Token |
|----------|-------|
| `"GmarketSans"` | `var(--kist-font-sans)` |
| `"KIMM_Bold"` | `var(--kist-font-display)` |
| `notokr, sans-serif` | `var(--kist-font-noto)` |
| `"Apple SD Gothic Neo"` | (포함됨 — `--kist-font-sans` 폴백 체인 내부) |

| Raw size/lh/weight | Token |
|--------------------|-------|
| `font-size: 16px` | `var(--kist-fs-body)` |
| `font-size: 20px` | `var(--kist-fs-input)` |
| `font-size: 26px` | `var(--kist-fs-icon)` |
| `font-size: 36px` | `var(--kist-fs-display)` |
| `line-height: 16px` | `var(--kist-lh-tight)` |
| `line-height: 43px` | `var(--kist-lh-input)` |
| `line-height: 47px` | `var(--kist-lh-display)` |
| `font-weight: 400` | `var(--kist-fw-regular)` |
| `font-weight: 500` | `var(--kist-fw-medium)` |
| `font-weight: 700` | `var(--kist-fw-bold)` |

## Spacing

| Raw | Token |
|-----|-------|
| `0px` | `var(--kist-space-0)` |
| `5px` (input padding-top) | `var(--kist-space-px)` |
| `8px` | `var(--kist-space-2)` |
| `12px` | `var(--kist-space-3)` |
| `16px` | `var(--kist-space-4)` |
| `20px` (input padding-x) | `var(--kist-space-5)` |
| `24px` | `var(--kist-space-6)` |
| `25px` (header padding-top, .btn margin-top) | `var(--kist-space-7)` |
| `32px` | `var(--kist-space-8)` |

## Radius / Shadow / Effects / Z-index

| Raw | Token |
|-----|-------|
| `border-radius: 0px` | `var(--kist-radius-none)` |
| `box-shadow: none` | `var(--kist-shadow-none)` |
| `z-index: 1111` (header) | `var(--kist-z-header)` |
| `z-index > 1111` (modal) | `var(--kist-z-modal)` |
| `opacity: 0.4` (disabled) | `var(--kist-opacity-disabled)` |
| focus ring 제안 | `var(--kist-shadow-focus)` |

## 컴포넌트 파일별 치환 요약

| 파일 | 치환된 raw 패턴 |
|------|----------------|
| header.md | z-index 1111, padding 25px, font-family GmarketSans, font 16px/500, hover `#1750a2`, divider rgb(200,200,200) |
| hero.md | input bg/border (`#d84725`), `KIMM_Bold` 표기, dot color, surface white |
| card.md | category `#d84725`→brand-primary, fonts, focus outline |
| button.md | primary `#d84725`→cta(brand-primary), secondary cyan, gray bg, icon, disabled opacity |
| tab.md | active `#d84725`→brand-primary, hover cyan→ui-blue, divider, fonts |
| form.md | input border, label kimm, focus ring, error |
| footer.md | divider, fonts, copyright color, family-site border |
| layout.md | body bg, .main bg, ASCII diagram color refs, header z-index |
| section_title.md | KIMM_Bold→font-display, sizing tokens |
| quick_menu.md | spacing tokens, hover color |
| popup.md | z-modal, surface, ink, link cyan, fonts |

## 미치환 항목 (의도적 유지)

- **숫자 폭/높이**: `156px`, `52px`, `65px`, `45px`, `26px`, `32px`, `219px`, `479/368/363px` 등 컴포넌트 고유 치수는 토큰화하지 않음 (개별 픽셀, 토큰화 대상 아님)
- **CSS variables 이름 자체**: `--k_color1`, `--k_color2`, `--hv_color`, `--dot_color` — 원본 KIST 사이트의 CSS 변수는 매핑 비고로만 언급
- **placeholder 텍스트**: `[BRAND_NAME]`, `[NAV_1]`, `[CTA_LABEL]` 등 슬롯은 그대로 유지
- **URL/asset 경로**: `[LOGO_URL]`, `[HERO_IMG_1]` 등 placeholder URL은 그대로 유지
- **외부 라이브러리 마커**: `slick-slide`, `material-icons-round`, `fas fa-search` 등 외부 라이브러리 클래스는 그대로 유지
