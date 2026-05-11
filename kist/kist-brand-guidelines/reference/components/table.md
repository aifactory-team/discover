# Table

## 요약
KIST 서브 페이지(특히 공지/약관 등)에서 사용하는 데이터 테이블. `.table_wrap` 래퍼 + `<table class="table_basic">` 본체. `<colgroup>`으로 컬럼 폭 지정, `<thead>` + `<tbody>` 표준 구조.

## 발견 위치
- pages/notice `.table_wrap.mt_2 > table.table_basic` (line 3303~)
- pages/research 동일 패턴 (line 3315~)
- popup의 소비자안내 / 서비스이행표준 약관 내부에서도 동일 마크업 사용

## HTML 골격

```html
<div class="table_wrap mt_2">
  <table class="kist-table table_basic">
    <caption>[TABLE_CAPTION]</caption>
    <colgroup>
      <col style="width:20%">
      <col style="width:auto">
    </colgroup>
    <thead>
      <tr>
        <th colspan="2" scope="col">[TABLE_HEADER]</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">[ROW_LABEL_1]</th>
        <td>[ROW_VALUE_1]</td>
      </tr>
      <tr>
        <th scope="row">[ROW_LABEL_2]</th>
        <td>[ROW_VALUE_2]</td>
      </tr>
    </tbody>
  </table>
</div>
```

## 핵심 스타일 (토큰)

### `.table_wrap`
| 속성 | 값 |
|------|---|
| width | `100%` |
| margin-top | `var(--kist-space-4)` (`.mt_2` modifier) |
| overflow-x | auto |

### `table.table_basic`
| 속성 | 값 |
|------|---|
| width | `100%` |
| border-collapse | `collapse` |
| font-family | `var(--kist-font-sans)` |
| font-size | `var(--kist-fs-body)` |
| color | `var(--kist-ink)` |

### `table.table_basic caption`
| 속성 | 값 |
|------|---|
| position | absolute / `clip-path: inset(100%)` (시각 숨김, 스크린리더 전용) |

### `table.table_basic thead th`
| 속성 | 값 |
|------|---|
| background | tinted gray (스크린샷 기준 `var(--kist-divider)` 인근) — 토큰 `var(--kist-warm-gray)` 사용 가능 |
| color | `var(--kist-surface)` 또는 `var(--kist-ink)` (배경 톤에 따라) |
| padding | `var(--kist-space-3) var(--kist-space-4)` |
| font-weight | `var(--kist-fw-bold)` |
| text-align | center |
| border | `1px solid var(--kist-divider)` |

### `table.table_basic tbody th` (row header)
| 속성 | 값 |
|------|---|
| background | very-light gray (e.g., `#F5F5F5` — 토큰 미정의, `var(--kist-divider)`보다 옅음) |
| padding | `var(--kist-space-3) var(--kist-space-4)` |
| font-weight | `var(--kist-fw-medium)` |
| text-align | center |
| border | `1px solid var(--kist-divider)` |

### `table.table_basic tbody td`
| 속성 | 값 |
|------|---|
| padding | `var(--kist-space-3) var(--kist-space-4)` |
| text-align | left (또는 center for short values) |
| border | `1px solid var(--kist-divider)` |
| vertical-align | middle |

## 상태/변종
- `<th colspan>` / `<td colspan>` — 행 병합 (예: 마크업 line 3312의 colspan=2 header)
- 모바일 → 가로 스크롤 (`.table_wrap` overflow-x auto), 또는 stacked 카드로 reflow
- caption은 시각적으로 숨김(스크린리더 접근성용)

## 시각 참조
- 스크린샷 미포함 (notice 내부 테이블은 페이지 하단 또는 모달 내부)
- 원본 마크업: `_workspace/01_raw/pages/notice/index.html` line 3303~3334
