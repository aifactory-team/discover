# Board List (게시물 리스트 / 그리드)

## 요약
KIST 서브 페이지의 게시판 리스트 영역. 상단에 메타 행(총 게시물 수 + 정렬 dropdown + 검색 input + 검색 버튼) + 카드/행 그리드 + 페이지네이션으로 구성된 표준 보드 리스트 패턴.

## 발견 위치
- pages/notice (게시판형 리스트)
- pages/promote (KISToday 카드형 리스트 — 발간물)
- pages/research (연구소 카드형 리스트)

## HTML 골격 (메타 행)

```html
<div class="kist-board-list">

  <!-- 상단 메타 행: 총 게시물 + 필터 + 검색 -->
  <div class="kist-board-list__meta row">
    <p class="total-count">총 게시물 <span class="kimm">[TOTAL_COUNT]</span></p>

    <div class="kist-board-list__search row">
      <select name="boardSortFilter">
        <option>[FILTER_LABEL_ALL]</option>
        <option>[FILTER_OPTION_1]</option>
        <option>[FILTER_OPTION_2]</option>
      </select>
      <input type="text" placeholder="[SEARCH_PLACEHOLDER]">
      <button type="button" class="search_btn">
        <span class="blind">검색</span>
        <svg viewBox="0 0 512 512" aria-hidden="true"><!-- magnifier --></svg>
      </button>
    </div>
  </div>

  <!-- 카드 그리드 (variant: cards) -->
  <ul class="kist-board-list__cards">
    <li>
      <a href="#">
        <div class="img"><img src="[THUMB_URL]" alt="[ALT]"></div>
        <div class="txt">
          <p class="tit">[ITEM_TITLE]</p>
          <p class="date">[ITEM_DATE]</p>
        </div>
      </a>
      <!-- promote 페이지 보조 액션 -->
      <div class="btn-row">
        <a href="#" class="kist-btn kist-btn--secondary">PDF 보기</a>
        <a href="#" class="kist-btn kist-btn--secondary">[ACTION_2]</a>
      </div>
    </li>
    <!-- ... 더 많은 카드 -->
  </ul>

  <!-- (variant: table) — notice 게시판 -->
  <!-- 별도 table.md 참조 -->

  <!-- 페이지네이션 -->
  <!-- 별도 pagination.md 참조 -->
</div>
```

## 핵심 스타일 (토큰)

### `.kist-board-list__meta`
| 속성 | 값 |
|------|---|
| display | flex / space-between |
| align-items | center |
| padding | `var(--kist-space-4) var(--kist-space-0)` |
| border-bottom | `1px solid var(--kist-divider)` (옵션) |
| font-family | `var(--kist-font-sans)` |
| font-size | `var(--kist-fs-body)` |

### `.total-count`
- 총 게시물 수 라벨 + 숫자
- 숫자 부분(.kimm)은 `var(--kist-font-display)` 강조

### `.kist-board-list__search select`
| 속성 | 값 |
|------|---|
| border | `1px solid var(--kist-divider)` |
| padding | `var(--kist-space-2) var(--kist-space-4)` |
| background | `var(--kist-surface)` |
| color | `var(--kist-ink)` |
| font-family | `var(--kist-font-sans)` |
| height | `~40px` |
| border-radius | `var(--kist-radius-none)` |

### `.kist-board-list__search input[type=text]`
| 속성 | 값 |
|------|---|
| border | `1px solid var(--kist-divider)` (메타 영역 검색은 액센트 보더 미사용, hero search와 다름) |
| padding | `var(--kist-space-2) var(--kist-space-4)` |
| height | `~40px` |
| font-family | `var(--kist-font-sans)` |
| font-size | `var(--kist-fs-body)` |

### `.kist-board-list__cards` (그리드)
| 속성 | 값 |
|------|---|
| display | grid |
| grid-template-columns | `repeat(4, 1fr)` 또는 `repeat(5, 1fr)` (스크린샷 5칸) |
| gap | `var(--kist-space-6)` |
| padding | `var(--kist-space-6) var(--kist-space-0)` |

### `.kist-board-list__cards li .img img`
- aspect-ratio: 일정 비율(약 3:4 세로 또는 정사각형)
- object-fit: cover

### `.kist-board-list__cards li .tit`
| 속성 | 값 |
|------|---|
| font-family | `var(--kist-font-sans)` |
| font-weight | `var(--kist-fw-medium)` |
| font-size | `var(--kist-fs-body)` |
| line-clamp | 2 |

### `.kist-board-list__cards li .date`
- color: `var(--kist-warm-gray)`
- font-size: `~14px`

### `.btn-row` (promote 페이지 카드 하단 보조 액션)
- 두 개의 `.kist-btn--secondary` 가로 배치, `gap: var(--kist-space-2)`

## 상태/변종
- **variant: cards** — 그리드(promote 발간물, research 연구소)
- **variant: table** — 행 리스트(notice 공지사항) — table.md 참조
- 모바일 → grid 2칸 또는 1칸 stack

## 시각 참조
- `_workspace/01_raw/screenshots/promote_1440.png` — 5칸 카드 그리드 ("KISToday Vol.015 ~ Vol.011")
- `_workspace/01_raw/screenshots/notice_1440.png` — table 변종(스크롤 영역, 메타 행만 노출)
