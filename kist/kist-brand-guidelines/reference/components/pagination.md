# Pagination

## 요약
서브 페이지 리스트 하단의 페이지 번호 네비게이션. `.b-paging01.type01` 컨테이너 + `.b-paging-wrap` 내부 `<ul>`에 페이지 번호 + prev/next/last pager 링크. 현재 페이지는 `.active` 클래스로 강조.

## 발견 위치
- pages/promote `.b-paging01.type01` (line 3680~3745)
- pages/intro_org `.b-paging01.type01` (line 3962~)
- pages/notice / pages/research — 동일 패턴 추정

## HTML 골격

```html
<nav class="kist-pagination b-paging01 type01" aria-label="페이지 네비게이션">
  <div class="b-paging-wrap">
    <ul>
      <!-- (옵션) first / prev pager — 페이지 수가 많을 때 -->
      <li class="first pager" title="처음으로 이동">
        <a href="?article.offset=0"><span class="hide">처음 페이지로 이동하기</span></a>
      </li>
      <li class="prev pager" title="이전으로 이동">
        <a href="?article.offset=0"><span class="hide">이전 페이지로 이동하기</span></a>
      </li>

      <!-- 페이지 번호 -->
      <li><a href="#curPage" class="active" aria-current="page">1</a></li>
      <li><a href="?article.offset=10">2</a></li>
      <li><a href="?article.offset=20">3</a></li>
      <li><a href="?article.offset=30">4</a></li>
      <li><a href="?article.offset=40">5</a></li>

      <!-- next / last pager -->
      <li class="next pager" title="다음으로 이동">
        <a href="?article.offset=10"><span class="hide">다음 페이지로 이동하기</span></a>
      </li>
      <li class="last pager" title="마지막으로 이동">
        <a href="?article.offset=40"><span class="hide">마지막 페이지로 이동하기</span></a>
      </li>
    </ul>
  </div>
</nav>
```

## 핵심 스타일 (토큰)

### `.b-paging01` (래퍼)
| 속성 | 값 |
|------|---|
| width | `100%` |
| margin | `var(--kist-space-8) var(--kist-space-0)` |
| text-align | center |

### `.b-paging-wrap ul`
| 속성 | 값 |
|------|---|
| display | `inline-flex` |
| gap | `var(--kist-space-1)` (4px) |
| list-style | none |
| padding | `var(--kist-space-0)` |

### `.b-paging-wrap li a` (페이지 번호 기본)
| 속성 | 값 |
|------|---|
| display | inline-flex / center |
| width | `~40px` |
| height | `~40px` |
| color | `var(--kist-ink)` |
| background | transparent |
| border | `1px solid var(--kist-divider)` |
| border-radius | `var(--kist-radius-none)` |
| font-family | `var(--kist-font-sans)` |
| font-weight | `var(--kist-fw-medium)` |
| text-decoration | none |

### `.b-paging-wrap li a.active` (현재 페이지)
| 속성 | 값 |
|------|---|
| background | `var(--kist-brand-primary)` |
| color | `var(--kist-surface)` |
| border-color | `var(--kist-brand-primary)` |
| font-weight | `var(--kist-fw-bold)` |
| aria-current | `"page"` |

### `.pager` (first / prev / next / last)
- `<span class="hide">` 텍스트 + 백그라운드 이미지/SVG 아이콘으로 화살표 표시
- 같은 40×40 크기, border 동일

## 상태/변종
- **hover** → `border-color: var(--kist-brand-primary)`, `color: var(--kist-brand-primary)` (active 제외)
- **disabled pager** (첫 페이지에서 prev 비활성화) → `opacity: var(--kist-opacity-disabled)`, `pointer-events: none`

## 시각 참조
- 스크린샷 미포함 (리스트 하단 — promote_1440.png는 카드 그리드만 노출)
- 원본 마크업: `_workspace/01_raw/pages/promote/index.html` line 3680~3745
