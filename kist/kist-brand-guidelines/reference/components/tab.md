# Tab (탭 네비게이션)

## 요약
KIST 메인의 섹션 내부에서 사용되는 가로형 텍스트 탭. `tab_button-list` 안의 `<li>`에 `.on` 클래스로 활성 상태 표시. 탭 선택 시 `tab_contents tab_contentsNN` 컨테이너의 `display` 토글로 동작한다.

## 발견 위치
- pages/index `section#section2` (KIST 소식) — 4 탭: 최신연구성과 / 주요행사 및 인사동정 / 일반공지 / 채용공지
- pages/index `section#section3` (발간물) — 2 탭: KISToday / Defense Tech News

## HTML 골격

```html
<div class="kist-tabs">
  <div class="tab_button-wrap">
    <ul class="tab_button-list" role="tablist">
      <li class="on">
        <button type="button" role="tab" aria-selected="true" title="현재 선택된 탭">[TAB_1_LABEL]</button>
      </li>
      <li>
        <button type="button" role="tab" aria-selected="false">[TAB_2_LABEL]</button>
      </li>
      <li>
        <button type="button" role="tab" aria-selected="false">[TAB_3_LABEL]</button>
      </li>
      <li>
        <button type="button" role="tab" aria-selected="false">[TAB_4_LABEL]</button>
      </li>
    </ul>
  </div>

  <div class="tab_contents tab_contents01" role="tabpanel" style="display: block;">
    <!-- 탭 1 콘텐츠 -->
  </div>
  <div class="tab_contents tab_contents02" role="tabpanel" hidden>
    <!-- 탭 2 콘텐츠 -->
  </div>
  <div class="tab_contents tab_contents03" role="tabpanel" hidden>...</div>
  <div class="tab_contents tab_contents04" role="tabpanel" hidden>...</div>
</div>
```

## 핵심 스타일 (raw 추정 — 원본 외부 CSS T3에서 정밀화 예정)

### `.tab_button-list`
| 속성 | 값 |
|------|---|
| display | `flex` |
| gap | `var(--kist-space-8)` (탭 사이 간격 ~32px) |
| border-bottom | `1px solid var(--kist-divider)` (footer top과 동일 톤) |

### `.tab_button-list li button` (기본)
| 속성 | 값 |
|------|---|
| background | transparent |
| border | 0 |
| color | `var(--kist-ink)` |
| font-family | `var(--kist-font-sans)` |
| font-weight | `var(--kist-fw-medium)` |
| font-size | `~18~22px` (KIST 메인 섹션 타이틀급) |
| padding | `var(--kist-space-0) var(--kist-space-0) var(--kist-space-3) var(--kist-space-0)` |
| cursor | pointer |

### `.tab_button-list li.on button` (활성)
| 속성 | 값 |
|------|---|
| color | `var(--kist-brand-primary)` (시그니처 레드) |
| font-weight | `var(--kist-fw-bold)` |
| border-bottom | `2~3px solid var(--kist-brand-primary)` |
| position | relative (active underline 효과) |

### `.tab_contents`
| 속성 | 값 |
|------|---|
| display | `none` 기본 |
| display | `block` ( `.on` 또는 인라인 style ) |

## 상태/변종
- **active** → `li.on` + button color `var(--kist-brand-primary)` + bottom underline 레드
- **hover** → button color `var(--kist-link)` (보조 cyan) 또는 약한 underline
- **mobile (<768px)** → 가로 스크롤 또는 드롭다운 형태로 전환
- 활성 탭 panel과 inactive panel은 같은 마크업, `style="display: block"` vs `none` 토글 (또는 hidden 속성)

## 시각 참조
`_workspace/01_raw/screenshots/index_1440.png`
- `section#section2` 탭 영역: 약 770,200 ~ 1440,260 (스크린샷 스크롤 영역)
