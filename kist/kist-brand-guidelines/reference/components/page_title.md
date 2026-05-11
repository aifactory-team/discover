# Page Title (서브 페이지 H2 타이틀)

## 요약
서브 페이지의 콘텐츠 영역 상단에 위치하는 큰 페이지 타이틀. `<h2 class="sub_tit">`로 마크업되며 breadcrumb 직후에 가운데 정렬로 배치된다. 메인 페이지의 `.section_title.kimm`과는 다른 컴포넌트(서브 페이지 전용).

## 발견 위치
- 모든 서브 페이지 — pages/intro, pages/intro_org, pages/notice, pages/promote, pages/research
- 예시: "글로벌KIST", "발간물", "차세대반도체연구소"

## HTML 골격

```html
<div class="kist-page-head">
  <div class="title" data-cms-content="/ko/_content/title-parent">
    <h2 class="sub_tit">[PAGE_TITLE]</h2>
  </div>
</div>
```

## 핵심 스타일 (토큰)

### `.sub_tit`
| 속성 | 값 |
|------|---|
| font-family | `var(--kist-font-display)` (KIMM_Bold) 또는 `var(--kist-font-sans)` + `var(--kist-fw-bold)` |
| font-size | `~36~44px` (메인 `.section_title`보다 살짝 크게 — 스크린샷상 가장 두꺼운 텍스트) |
| line-height | `~1.2` |
| color | `var(--kist-ink)` |
| text-align | center |
| margin | `var(--kist-space-8) auto var(--kist-space-6)` |
| padding | `var(--kist-space-0)` |

## 상태/변종
- 단일 변종 (모든 서브 페이지 동일 마크업)
- 모바일 → font-size 축소(`~28px`), margin 축소

## 시각 참조
- `_workspace/01_raw/screenshots/notice_1440.png` — "글로벌KIST" 가운데 큰 텍스트
- `_workspace/01_raw/screenshots/promote_1440.png` — "발간물"
- `_workspace/01_raw/screenshots/intro_org_1440.png` — 페이지 타이틀
