# Section Title

## 요약
KIST 메인 페이지의 각 섹션 헤더에 사용되는 큰 타이틀. `var(--kist-font-display)` (= `KIMM_Bold`, `.kimm` modifier)로 두꺼운 영문 느낌의 헤드라인. 한국어/영문 혼용 ("KIST 소식", "QUICK MENU", "MEDIA", "연구인터뷰", "발간물", "POPUPZONE").

## 발견 위치
- pages/index 모든 섹션의 `.title_wrap > p.section_title.kimm`

## HTML 골격

```html
<div class="kist-section-head">
  <p class="section_title kimm">[SECTION_TITLE]</p>
  <!-- 컨트롤 영역(슬라이더 도트/카운터)이 있는 경우 옆에 붙음 -->
</div>
```

옵션 — 컨트롤 결합 변종 (section5 POPUPZONE):

```html
<div class="kist-section-head kist-section-head--with-control">
  <div class="control">
    <p class="section_title kimm">[SECTION_TITLE]</p>
    <div class="dots"><!-- slick dots --></div>
    <button type="button" class="pause"></button>
    <button type="button" class="play"></button>
    <div class="count kimm">
      <span class="current">1</span> <span>/</span> <span class="total">3</span>
    </div>
  </div>
</div>
```

## 핵심 스타일

### `.section_title.kimm`
| 속성 | 값 |
|------|---|
| font-family | `var(--kist-font-display)` (h1/h2 자리지만 `<p>` 태그 사용) |
| font-weight | `var(--kist-fw-medium)` (실측 — KIMM_Bold weight 표현) |
| font-size | `var(--kist-fs-display)` (`p` 기본 36px) |
| line-height | `var(--kist-lh-display)` |
| color | `var(--kist-ink)` |
| margin-bottom | `var(--kist-space-6)` ~ `var(--kist-space-8)` |

### `.count.kimm` (슬라이더 진행 카운터)
| 속성 | 값 |
|------|---|
| font-family | `var(--kist-font-display)` |
| color | inherit |
| font-size | `~14~18px` |

## 상태/변종
- 기본형 — 단일 타이틀
- with-control — 슬라이드 컨트롤(도트/카운터/play/pause)과 같은 라인
- with-subtext — 일부 영역에 보조 텍스트(`.sub_text`) 결합 (section7 서울바이오 허브)

## 시각 참조
- 메인 슬라이드 카운터: `_workspace/01_raw/screenshots/index_1440.png` 우측 하단 "1 / 3"
- 섹션 타이틀 텍스트들 ("KIST 소식", "QUICK MENU" 등)은 스크린샷에서 페이지 스크롤 영역에 위치
