# Header (GNB)

## 요약
KIST 사이트의 글로벌 네비게이션(GNB). 2단 구조 — `hd_top`(SNS 링크 + 언어 토글, 다크 배경) + `hd_bot`(로고 + 1뎁스 메뉴, 화이트 배경). 전체 높이 156px, sticky 위치(`position: absolute; top: 0; z-index: 1111`). 1뎁스 메뉴 hover 시 2/3뎁스 메가메뉴가 펼쳐진다.

## 발견 위치
- pages/index 전 영역 상단 (1440px 뷰포트 기준 0,0 ~ 1440,156)

## HTML 골격

```html
<header id="cms-gnb" class="kist-header">
  <!-- 상단 유틸리티 바: SNS + 언어 -->
  <div class="hd_top">
    <div class="hd_inner">
      <div class="hd_right">
        <ul class="link_btn_list">
          <li><a href="#" class="link_btn blog"     target="_blank"><span class="blind">[SNS_BLOG]</span></a></li>
          <li><a href="#" class="link_btn youtube"  target="_blank"><span class="blind">[SNS_YOUTUBE]</span></a></li>
          <li><a href="#" class="link_btn insta"    target="_blank"><span class="blind">[SNS_INSTA]</span></a></li>
          <li><a href="#" class="link_btn facebook" target="_blank"><span class="blind">[SNS_FACEBOOK]</span></a></li>
        </ul>
        <ul class="link_menu_list">
          <li><a href="/eng/index.do" class="link03">ENGLISH</a></li>
        </ul>
      </div>
    </div>
  </div>

  <!-- 하단 메인 바: 로고 + 메가메뉴 -->
  <div class="hd_bot">
    <div class="hd_inner">
      <h1 class="logo">
        <a href="/">
          <img src="[LOGO_URL]"    alt="[BRAND_NAME]" class="basic">
          <img src="[LOGO_ON_URL]" alt="[BRAND_NAME]" class="on">
        </a>
      </h1>
      <nav aria-label="Global">
        <ul class="nav_list">
          <li>
            <a href="#" class="depth01">[NAV_1]</a>
            <div class="depth02_area">
              <ul>
                <li class="has_depth">
                  <a href="#" class="depth02" aria-expanded="false">[NAV_1_SUB_1]</a>
                  <div class="depth03_area">
                    <ul>
                      <li><a href="#" class="depth03">[NAV_1_SUB_1_LEAF_1]</a></li>
                      <li><a href="#" class="depth03">[NAV_1_SUB_1_LEAF_2]</a></li>
                    </ul>
                  </div>
                </li>
                <!-- ... -->
              </ul>
            </div>
          </li>
          <!-- ... more depth01 items ... -->
        </ul>
      </nav>
      <div class="hd_right">
        <button type="button" class="search_ico" title="통합검색 창열기"><span class="blind">SEARCH</span></button>
        <button type="button" class="ham_menu" aria-label="전체메뉴"><span class="blind">사이트맵</span></button>
      </div>
    </div>
  </div>
</header>
```

## 핵심 스타일 (토큰 참조)

### `header` (루트)
| 속성 | 값 |
|------|---|
| position | `absolute` (top: 0, left: 0) |
| z-index | `var(--kist-z-header)` |
| width | `100%` |
| height | `156px` |
| padding-top | `var(--kist-space-7)` |
| background | `transparent` (위에 hero가 깔림) |
| font-family | `var(--kist-font-sans)` |
| font-size | `var(--kist-fs-body)` |
| font-weight | `var(--kist-fw-medium)` |
| line-height | `var(--kist-lh-tight)` |

### `.hd_top`
| 속성 | 값 |
|------|---|
| background | 어두운 톤 (히어로와 합성 — 별도 색 없음) |
| color | `var(--kist-surface)` (SNS 아이콘 흰색) |

### `.hd_bot .logo`
| 속성 | 값 |
|------|---|
| width | `219px` |
| height | `52px` |
| font-weight | `var(--kist-fw-bold)` |

### `.nav_list > li > a.depth01`
| 속성 | 값 |
|------|---|
| color | `var(--kist-ink)` (스크롤 후) / `var(--kist-surface)` (hero 위) |
| font-family | `var(--kist-font-sans)` |
| font-size | `var(--kist-fs-body)` |
| font-weight | `var(--kist-fw-medium)` |
| padding | 1뎁스 각 항목 좌우 여백 |

### `.depth02_area` (메가메뉴)
- `display: none` 기본 → 1뎁스 hover/focus 시 `display: block`
- 배경: `var(--kist-surface)`, 1px 하단 보더(`var(--kist-divider)` — footer top과 동일)

## 상태/변종

- **1뎁스 hover** → 텍스트 컬러 `var(--kist-link-hover)` (KIST `--hv_color` 매핑)
- **메가메뉴 펼침** → `depth02_area` `display: block`, 자식 `depth03_area`도 같이 보임
- **현재 페이지** → `class="depth01"` 항목에 `.on` 또는 `.current` 추가 (사이트맵 패턴 참조)
- **scroll-down 상태** → `header`에 `.on` 또는 배경 white로 전환 (`logo .on` 이미지 활성)
- **모바일 (<768px)** → 햄버거 메뉴(`.ham_menu`)로 collapse, 전체 메뉴는 `.all_menu` / `.allmenu_inner` 오버레이로 노출

## 시각 참조
`_workspace/01_raw/screenshots/index_1440.png` (영역: 0,0,1440,80 — 헤더 상단 80px 영역)
