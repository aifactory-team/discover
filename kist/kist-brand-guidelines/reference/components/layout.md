# Layout / Container / Grid

## 요약
KIST 사이트의 레이아웃 골격. body는 풀폭(white), 메인 콘텐츠는 `.section` 7개가 세로로 쌓이고, 각 `section` 안의 `.section_inner`가 최대폭을 컨트롤한다. `.inner`는 `max-width: 1400px`(footer/popup 등)를 적용한다.

## 발견 위치
- pages/index 전 구조

## 컨테이너 스택

```
<body>                 width: 100% (1913px @1440 viewport, full-bleed)
  <header>             position: absolute; top: 0; height: 156px; z-index: var(--kist-z-header)
  <div class="main">   position: relative; background: var(--kist-surface)
    <div class="main_content">
      <section class="section" id="section1..7">
        <div class="section_inner">      ← 콘텐츠 컨테이너 (최대폭 적용)
          ... 섹션별 마크업
        </div>
      </section>
    </div>
    <footer>           border-top: 1px solid var(--kist-divider)
      <div class="ft_bottom">
        <div class="ft_inner">  ← 동일한 최대폭
      </div>
    </footer>
  </div>
</body>
```

## 핵심 스타일 (computed)

### `body`
| 속성 | 값 |
|------|---|
| background | `var(--kist-surface)` |
| font-family | `var(--kist-font-sans)` |
| font-size | `var(--kist-fs-body)` |
| font-weight | `var(--kist-fw-medium)` |
| line-height | `var(--kist-lh-tight)` |
| color | `var(--kist-ink)` |
| margin/padding | `0` |

### `.section` (full-bleed 섹션 컨테이너)
| 속성 | 값 |
|------|---|
| width | `100%` (`1913px` @1440 viewport) |
| height | `946px` (섹션별 가변) |
| background | transparent |
| display | block |

### `.inner` / `.section_inner` / `.ft_inner` (콘텐츠 최대폭 박스)
| 속성 | 값 |
|------|---|
| max-width | `1400px` |
| width | `auto` (자식 콘텐츠에 맞춰 — but 보통 컨텐츠가 채움) |
| margin | `0 auto` (가로 중앙 정렬, 인라인 측정 안됨 but 표준 패턴) |
| padding | `0 ~24~40px` (모바일/태블릿 가변) |
| overflow | `hidden` |

### `.main`
| 속성 | 값 |
|------|---|
| position | `relative` |
| background | `var(--kist-surface)` |
| width | `100%` |

## 그리드 패턴 (섹션별)

| 섹션 | 그리드 | 설명 |
|------|--------|------|
| section1 (hero) | full-bleed 1열 | 슬라이더가 100% 폭 |
| section2 (KIST 소식) | 2 컬럼 — 좌: 타이틀+탭, 우: 카드 슬라이드 | `notice_wrap` 내부 좌우 분할 추정 (card width 479px 기준 가로 슬라이드) |
| section3 (발간물) | 2 컬럼 — 좌: 타이틀+탭, 우: 카드 슬라이드 | card width 368px |
| section4 (QUICK MENU) | 8칸 그리드 (`quick_wp ul`) | 한 줄 8개 아이콘 메뉴 |
| section5 (POPUPZONE + MEDIA) | 2 컬럼 (`side_wrap`) | 좌: 팝업 배너, 우: 미디어 배너 |
| section6 (연구인터뷰) | 슬라이드 (`interview_slide`) | 3~4 카드 가로 노출 (363px) |
| section7 (서울바이오 + KIST 소개 + 부가 카드 3개) | 좌측 2칸(support_biz li×2) + 우측 3칸(rating_docu li×3) | 그리드 5칸 분할 |
| footer | 좌(ft_left) + 우(ft_right) | 2 컬럼 |

## Breakpoints (관측 + 휴리스틱)

| 이름 | min/max | 동작 |
|------|---------|------|
| mobile | < 768px | 햄버거 메뉴, 슬라이더 1카드, 그리드 1열 |
| tablet | 768 ~ 1024px | 메가메뉴 collapse 가능, 그리드 2~4열 |
| desktop | > 1024px | 메가메뉴 펼침, 풀 그리드 |
| desktop-xl | > 1440px | `.inner` 1400px 고정, 좌우 여백 |

## 시각 참조
- 컨테이너 폭: `_workspace/01_raw/screenshots/index_1440.png` (1440 캡쳐 — 좌우 양 사이드 약 20~50px 여백 추정)
- main 영역 background: 흰색 base

## Notes
- 외부 CSS에서 `.inner { max-width: 1400px; margin: 0 auto; }` 규칙이 정의되어 있을 가능성 높음 (T3 외부 CSS 다운로드 시 확인 권장)
- 모바일 사이드 영역 처리 — `body { overflow-x: hidden }` 또는 `.main` overflow 처리 권장
