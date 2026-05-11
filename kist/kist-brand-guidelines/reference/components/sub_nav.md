# Sub Nav / Page Tab (서브 페이지 가로 탭)

## 요약
서브 페이지의 페이지 타이틀(`.sub_tit`) 아래에 위치하는 가로 탭 네비게이션. 같은 depth-3 형제 페이지를 가로 pill 형태로 노출하고, 현재 페이지에 `.active.on` 클래스로 빨간 알약 강조. 메인 페이지의 `.tab_button-list`와는 다른 별도 컴포넌트(서브 페이지 전용).

## 발견 위치
- pages/notice — "국제협력현황 / VKIST 설립지원사업 / **KIST-LLNL** / K-BB센터" (4개 탭)
- pages/promote — "KIST 소개책자 / **KISToday** / 영문 저널 / KIST 60년사 / Defense Tech News" (5개 탭)
- pages/intro_org, pages/research, pages/intro — 동일 패턴 (`.tab_wrap`)

## HTML 골격

```html
<div class="kist-sub-nav">
  <div class="tab-wrap">
    <div class="tab_wrap row tab4"> <!-- tabN modifier — 탭 개수에 따라 tab2/tab3/tab4/tab5 -->
      <a href="#" id="tab-menu-1"       class=""           target="_self">[SUBNAV_ITEM_1]</a>
      <a href="#" id="tab-menu-2"       class="depth2Last" target="_self">[SUBNAV_ITEM_2]</a>
      <a href="#" id="tab-menu-current" class="active on"  target="_self" title="현재 선택된 탭">[CURRENT_PAGE]</a>
      <a href="#" id="tab-menu-3"       class=""           target="_self">[SUBNAV_ITEM_4]</a>
    </div>
  </div>
</div>
```

## 핵심 스타일 (토큰)

### `.tab_wrap.row` (래퍼)
| 속성 | 값 |
|------|---|
| display | `flex` (`.row`) |
| gap | `var(--kist-space-4)` |
| justify-content | `center` |
| margin | `var(--kist-space-6) auto var(--kist-space-8)` |

### `.tab_wrap > a` (기본 pill)
| 속성 | 값 |
|------|---|
| display | inline-flex / center |
| padding | `var(--kist-space-3) var(--kist-space-6)` |
| background | `var(--kist-surface)` |
| color | `var(--kist-ink)` |
| border | `1px solid var(--kist-divider)` |
| border-radius | `var(--kist-radius-full)` (알약형) |
| font-family | `var(--kist-font-sans)` |
| font-weight | `var(--kist-fw-medium)` |
| font-size | `var(--kist-fs-body)` |
| text-decoration | none |

### `.tab_wrap > a.active.on` (현재 페이지)
| 속성 | 값 |
|------|---|
| background | `var(--kist-surface)` |
| color | `var(--kist-brand-primary)` |
| border | `1px solid var(--kist-brand-primary)` |
| font-weight | `var(--kist-fw-bold)` |

> 참고: 스크린샷 측정 결과 active 상태는 **fill이 아닌 outline + 텍스트 컬러 강조** 패턴이다. (메인 페이지 `tab_button-list`의 underline 패턴과 다름)

## 상태/변종
- **hover** → `color: var(--kist-brand-primary)`, `border-color: var(--kist-brand-primary)` (filled 미적용)
- **focus** → `box-shadow: var(--kist-shadow-focus)`
- **`.tab2 / .tab3 / .tab4 / .tab5`** modifier — 탭 개수에 따른 간격 조정
- **`.depth2Last`** — depth-2 마지막 항목 표시(시각적 차이 미확인, 의미용 마커)
- 모바일 → 가로 스크롤 또는 한 줄 wrap

## 시각 참조
- `_workspace/01_raw/screenshots/notice_1440.png` — 4탭 ("KIST-LLNL" outline active)
- `_workspace/01_raw/screenshots/promote_1440.png` — 5탭 ("KISToday" outline active)
