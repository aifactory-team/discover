# KIST Component Patterns — Index

> **Status (T9, 2026-05-12)**: T8 raw 추출 완료 → T9 토큰 치환 완료. 모든 컴포넌트 .md 파일은 `_workspace/02_tokens/tokens.css`의 `var(--kist-...)` 참조를 사용한다.

## 컴포넌트 카탈로그

| # | 컴포넌트 | 파일 | 핵심 클래스 (원본) | KIST-namespaced (제안) | 변종/상태 |
|---|---------|------|-------------------|-----------------------|----------|
| 1 | **Header (GNB)** | [header.md](header.md) | `header#cms-gnb`, `.hd_top`, `.hd_bot`, `.nav_list`, `.depth01/02/03` | `.kist-header`, `.kist-header__top`, `.kist-header__nav`, `.kist-header__megamenu` | scroll-down, hover megamenu, mobile hamburger |
| 2 | **Hero / Main Visual** | [hero.md](hero.md) | `section#section1 .main_slide`, `.search_wrap` | `.kist-hero`, `.kist-hero__slide`, `.kist-hero__search` | 3 slide, autoplay/pause, hashtag chips |
| 3 | **Section Title** | [section_title.md](section_title.md) | `.section_title.kimm`, `.count.kimm` | `.kist-section-title`, `.kist-section-title--with-control` | with slider counter variant |
| 4 | **Card** | [card.md](card.md) | `.notice_slide li`, `.service_slide li`, `.interview_slide li` | `.kist-card--news`, `.kist-card--publication`, `.kist-card--interview` | 3 variants (text-first / thumb / image-first) |
| 5 | **Button** | [button.md](button.md) | `.btn_bl.kimm`, `.btn.border1.f_cyan`, `.btn.bg_gray`, `button` (icon) | `.kist-btn--primary`, `.kist-btn--secondary`, `.kist-btn--gray`, `.kist-btn--icon` | primary / secondary outline / gray / icon-only / (proposed) disabled |
| 6 | **Tab** | [tab.md](tab.md) | `.tab_button-list`, `.tab_contents` | `.kist-tabs`, `.kist-tabs__list`, `.kist-tabs__panel` | active (`.on`), hover |
| 7 | **Form / Input** | [form.md](form.md) | `.search_wrap .input`, `.satis_info` radios | `.kist-search`, `.kist-rating` | search + icon button, radio group |
| 8 | **Quick Menu** | [quick_menu.md](quick_menu.md) | `.quick_wp ul` | `.kist-quick-grid` | 8칸 grid |
| 9 | **Popup / Modal** | [popup.md](popup.md) | `.pop-wrap`, `.pop-bg`, `.abstract_cont` | `.kist-modal`, `.kist-modal__backdrop`, `.kist-modal__body` | service_pop01~06 |
| 10 | **Footer** | [footer.md](footer.md) | `<footer>`, `.ft_nav`, `.satis_info`, `.ft_info`, `.site_wrap`, `.ft_mark` | `.kist-footer`, `.kist-footer__left`, `.kist-footer__right`, `.kist-footer__family-site` | satis collapse, family-site dropup |
| 11 | **Layout / Grid** | [layout.md](layout.md) | `.section`, `.section_inner`, `.inner` (max-width 1400) | `.kist-section`, `.kist-container` | section 7개 패턴별 |
| 12 | **Breadcrumb / Location** | [breadcrumb.md](breadcrumb.md) | `.location#cms-lnb`, `.depth > a.path-selected`, `.home` | `.kist-breadcrumb`, `.kist-breadcrumb__depth` | depth-1/2/3 드롭다운, current `.active` |
| 13 | **Sub Nav (page tab)** | [sub_nav.md](sub_nav.md) | `.tab_wrap.row.tab4/5`, `a.active.on`, `a.depth2Last` | `.kist-sub-nav` | pill outline (메인 `.tab_button-list`와 다른 패턴) |
| 14 | **Page Title** | [page_title.md](page_title.md) | `<h2 class="sub_tit">` | `.kist-page-title` | 서브 페이지 헤딩 (메인 `.section_title.kimm`과 분리) |
| 15 | **Board List** | [board_list.md](board_list.md) | 메타 행(total + select + search) + cards/table grid | `.kist-board-list`, `.kist-board-list__meta`, `.kist-board-list__cards` | cards / table 2 variants |
| 16 | **Pagination** | [pagination.md](pagination.md) | `.b-paging01.type01`, `.b-paging-wrap > ul`, `li a.active`, `li.next.pager` | `.kist-pagination` | active 필 + prev/next/first/last pager |
| 17 | **Table** | [table.md](table.md) | `.table_wrap`, `table.table_basic` (caption / colgroup / thead / tbody) | `.kist-table` | row-header / colspan 변종 |

## 추가 미관측 컴포넌트 (관측 페이지 범위 밖)

다음은 본 추출 범위(index + 5개 서브 페이지)에서 관측되지 않음:

- **Accordion** — 일부 약관/FAQ에 사용 가능성 (현 추출 페이지에는 없음)
- **Tag / Chip** — `.hash_tag` (히어로 검색 하단)을 chip 변종으로 정리 가능 (별도 파일로 분리하지 않고 hero.md에 포함)
- **Detail view** — 게시물 상세 뷰는 별도 페이지(`?mode=view`)에서만 노출 — 본 추출 범위 외

## 색상 매핑 (T9 치환 완료)

| raw 값 | 의미 | 토큰 (최종) |
|--------|------|------------|
| `#E03710` (KIST 로고 wordmark) | 브랜드 시그니처 레드 — CTA, 카드 카테고리, 탭 active | `var(--kist-brand-primary)` / `var(--kist-cta)` |
| `#98260F` | 60주년 그라디언트 다크 스톱 — primary hover | `var(--kist-brand-primary-dark)` |
| `#E54125` | 60주년 그라디언트 라이트 스톱 | `var(--kist-brand-primary-light)` |
| `#2A82D5` (`--k_color1`) | 보조 UI 블루 / 링크 / outline button | `var(--kist-ui-blue)` / `var(--kist-link)` |
| `#1750A2` (`--hv_color`) | 링크 hover (depth01 hover, secondary hover) | `var(--kist-ui-blue-hover)` / `var(--kist-link-hover)` |
| `#D84725` (`--k_color2`, `--dot_color`) | 입력 보더 / slick dot 전용 액센트 (브랜드보다 약간 다운톤) | `var(--kist-ui-accent)` |
| `#FFFFFF` | 표면 / surface | `var(--kist-surface)` |
| `#000000` | 본문 텍스트 | `var(--kist-ink)` |
| `#C8C8C8` (footer top border) | divider | `var(--kist-divider)` |
| `#727069` (logo_popup wordmark) | 따뜻한 그레이 — `.bg_gray`, copyright, 본문 발췌 | `var(--kist-warm-gray)` |

> **중요한 발견**: KIST의 진짜 브랜드 컬러는 로고 wordmark `#E03710`이며, 사이트 CSS의 `--k_color2: #d84725`는 입력 보더 등에 사용되는 액센트로 분리되어 있다. 본 가이드는 토큰 추출기의 분류를 따라 두 색을 명확히 구분(`brand-primary` vs `ui-accent`).

## 폰트 매핑 (T9 치환 완료)

| raw font-family | 사용처 | 토큰 |
|-----------------|--------|------|
| `GmarketSans` | body, nav, button label, footer | `var(--kist-font-sans)` |
| `KIMM_Bold` | section title, `.kimm` modifier (큰 헤드라인 + 숫자 카운터) | `var(--kist-font-display)` |
| `notokr, sans-serif` | button 기본 (icon button — Material Icons 등) | `var(--kist-font-noto)` |
| `Apple SD Gothic Neo` | :root/html 시스템 폴백 | `--kist-font-sans` 폴백 체인 내부 |

## 폰트 사이즈/라인하이트 매핑

| raw | 토큰 |
|-----|------|
| `16px` (body, nav, button) | `var(--kist-fs-body)` |
| `20px` (form input) | `var(--kist-fs-input)` |
| `26px` (icon button) | `var(--kist-fs-icon)` |
| `36px` (`p` 기본, hero headline) | `var(--kist-fs-display)` |
| `16px` line-height (UI tight) | `var(--kist-lh-tight)` |
| `43px` line-height (form input) | `var(--kist-lh-input)` |
| `47px` line-height (display) | `var(--kist-lh-display)` |
| `400/500/700` weights | `var(--kist-fw-regular/medium/bold)` |

## Spacing 매핑

| raw | 토큰 |
|-----|------|
| `0px` | `var(--kist-space-0)` |
| `5px` (input padding-top) | `var(--kist-space-px)` |
| `8px` | `var(--kist-space-2)` |
| `12px` | `var(--kist-space-3)` |
| `16px` | `var(--kist-space-4)` |
| `20px` (input padding-x) | `var(--kist-space-5)` |
| `24px` | `var(--kist-space-6)` |
| `25px` (header padding-top) | `var(--kist-space-7)` |
| `32px` | `var(--kist-space-8)` |

## 효과 매핑

| raw | 토큰 |
|-----|------|
| `border-radius: 0px` | `var(--kist-radius-none)` |
| `box-shadow: none` | `var(--kist-shadow-none)` |
| `z-index: 1111` (header) | `var(--kist-z-header)` |
| `z-index: > 1111` (modal) | `var(--kist-z-modal)` |
| `opacity: 0.4` (disabled) | `var(--kist-opacity-disabled)` |
| focus ring (제안) | `var(--kist-shadow-focus)` |

## 통신 (완료)

- ✅ T8 raw 추출 완료
- ✅ T9 토큰 참조 일괄 치환 완료
- ✅ 자산 매니페스트(`_workspace/02_assets/manifest.json`)에서 hero 흰색 로고, 푸터 로고, SNS 마크, 인증 마크 URL 모두 수집됨 (별도 icon_url_discovered 메시지 불필요)
- ⏭️ 다음: `kist-brand-skill-author`에게 `components_ready` 통보 → T10 진행
