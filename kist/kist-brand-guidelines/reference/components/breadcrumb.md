# Breadcrumb / Location

## 요약
서브 페이지 상단에 위치한 1줄 위치표시기. 홈 아이콘(`.home`) + depth-1~3 메뉴(드롭다운 가능, `.path-selected`). 각 depth는 `<div class="depth">`로 감싸이고 `aria-expanded` 토글로 같은 레벨의 형제 메뉴 목록을 펼친다. 화이트 헤더 직하에 분리선과 함께 표시.

## 발견 위치
- 모든 서브 페이지 — pages/intro, pages/intro_org, pages/notice, pages/promote, pages/research
- 컨테이너: `<div class="location" id="cms-lnb">` (HTML data-cms-content="/ko/_content/breadcrum")

## HTML 골격

```html
<div class="kist-breadcrumb" id="cms-lnb">
  <div class="inner row">

    <a href="/" class="home row" title="홈으로 이동">
      <img src="[ICON_HOME_URL]" alt="">
      <span class="hide">홈으로 이동</span>
    </a>

    <!-- depth 1: 펼침 메뉴 -->
    <div class="depth">
      <a href="javascript:void(0)" class="path-selected" aria-expanded="false" title="1차 메뉴">
        [DEPTH_1_LABEL]
      </a>
      <ul>
        <li class=""><a href="#" title="1차 메뉴">[NAV_SIBLING_1]</a></li>
        <li class="active"><a href="#" class="active" title="1차 메뉴">[CURRENT_DEPTH_1]</a></li>
        <li class=""><a href="#" title="1차 메뉴">[NAV_SIBLING_3]</a></li>
      </ul>
    </div>

    <!-- depth 2 -->
    <div class="depth">
      <a href="javascript:void(0)" class="path-selected" aria-expanded="false" title="2차 메뉴">
        [DEPTH_2_LABEL]
      </a>
      <ul>
        <li class=""><a href="#" title="2차 메뉴">[NAV_SIBLING_1]</a></li>
        <li class="active"><a href="#" class="active" title="2차 메뉴">[CURRENT_DEPTH_2]</a></li>
      </ul>
    </div>

    <!-- depth 3 (있을 때) -->
    <div class="depth">
      <a href="javascript:void(0)" class="path-selected" aria-expanded="false" title="3차 메뉴">
        [DEPTH_3_LABEL]
      </a>
      <ul>
        <li class="active"><a href="#" class="active" title="3차 메뉴">[CURRENT_DEPTH_3]</a></li>
      </ul>
    </div>

  </div>
</div>
```

## 핵심 스타일 (raw + 토큰)

### `.location`
| 속성 | 값 |
|------|---|
| width | `100%` |
| height | `~50~56px` |
| border-bottom | `1px solid var(--kist-divider)` |
| background | `var(--kist-surface)` |
| font-family | `var(--kist-font-sans)` |
| font-size | `var(--kist-fs-body)` (또는 `14px`) |

### `.home` (홈 아이콘 링크)
| 속성 | 값 |
|------|---|
| display | inline-flex (.row) |
| padding | `var(--kist-space-0) var(--kist-space-4)` |
| 아이콘 | `<img src="/_res/.../icon_home.png">` ~16~20px |

### `.depth > a.path-selected`
| 속성 | 값 |
|------|---|
| display | inline-flex (with ▼ chevron 추정) |
| padding | `var(--kist-space-0) var(--kist-space-4)` |
| color | `var(--kist-ink)` |
| font-weight | `var(--kist-fw-medium)` |
| cursor | pointer |
| border-left | `1px solid var(--kist-divider)` (구분선) |

### `.depth ul` (드롭다운)
| 속성 | 값 |
|------|---|
| display | `none` 기본 → `aria-expanded="true"` 시 `block` |
| position | absolute |
| background | `var(--kist-surface)` |
| border | `1px solid var(--kist-divider)` |
| min-width | `~180px` |
| box-shadow | `var(--kist-shadow-sm)` (옵션) |
| z-index | `var(--kist-z-dropdown)` |

### `.depth ul li.active a`
| 속성 | 값 |
|------|---|
| color | `var(--kist-brand-primary)` |
| font-weight | `var(--kist-fw-bold)` |

## 상태/변종
- 펼침 → `aria-expanded="true"`, `path-selected` 옆 chevron 회전
- 모바일 → home 아이콘만 표시 + ▼ 축약 또는 가로 스크롤

## 시각 참조
`_workspace/01_raw/screenshots/notice_1440.png` (영역: 0,80 ~ 1440,130 — 헤더 직하 회색 띠 영역)
"홈 > KIST 소식 > 글로벌KIST > KIST-LLNL" 패턴 확인
