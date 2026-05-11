# Popup / Modal

## 요약
KIST 사이트의 푸터 약관/방침 링크에서 호출되는 풀-스크린 오버레이 모달. 상단에 KIST 로고, 우측 상단 닫기 버튼, 가운데 컨텐츠 영역(`abstract_cont`)에 약관 본문이 들어간다.

## 발견 위치
- pages/index `<div class="pop-wrap">` (line 4846~)
- 트리거: footer `.ft_link.popup` 클릭

## HTML 골격

```html
<div class="pop-wrap" hidden>
  <div class="pop-bg"></div>
  <div class="pop-cont abstract_wrap">

    <!-- 모달 헤드: 로고 + 닫기 -->
    <div class="pop_logo">
      <img src="[POPUP_LOGO_URL]" alt="[BRAND_NAME]">
    </div>
    <div class="btn-wrap close">
      <button title="팝업 닫기" type="button">
        <span class="hidden">팝업 닫기</span>
      </button>
    </div>

    <!-- 본문 (탭별 ID) -->
    <div class="abstract_cont" id="service_pop01">
      <p class="tit pb_3">[POPUP_TITLE]</p>
      <div class="cont">
        <span class="tit f_cyan ta_c mb_4">[SUBTITLE]</span>
        <p class="txt mb_2">[BODY_PARA_1]</p>

        <span class="f_cyan txt mb_1">[SECTION_HEADER]</span>
        <p class="txt mb_2">[BODY_PARA_2]</p>

        <ul class="lists bar mb_4">
          <li>[LIST_ITEM_1] <a class="f_cyan" href="#" target="_blank">[LINK_TEXT]</a></li>
        </ul>

        <!-- 보조 CTA -->
        <p class="txt mt_2">
          <a class="btn w_large fw_500 border1 f_cyan popup close_all" data-id="service_pop01_1" href="#service_pop01_1" title="팝업 열림">
            [SECONDARY_CTA]
          </a>
        </p>
      </div>
    </div>

  </div>
</div>
```

## 핵심 스타일

### `.pop-wrap` (오버레이 컨테이너)
| 속성 | 값 |
|------|---|
| position | `fixed` (전체 화면 덮기) |
| inset | `0` |
| z-index | `var(--kist-z-modal)` (헤더 `var(--kist-z-header)`보다 위) |
| display | `none` 기본 → trigger 시 `block` |

### `.pop-bg` (백드롭)
| 속성 | 값 |
|------|---|
| position | absolute (전체 채움) |
| background | `rgba(0,0,0,0.5)` (추정 — 원본 measurement 없음) |

### `.pop-cont.abstract_wrap` (콘텐츠 박스)
| 속성 | 값 |
|------|---|
| position | absolute 또는 fixed center |
| top | `0px` |
| bottom | `0px` (인라인 측정값) |
| background | `var(--kist-surface)` |
| max-width | `~960px` (콘텐츠 폭 추정) |
| overflow-y | auto |

### `.btn-wrap.close button`
| 속성 | 값 |
|------|---|
| position | absolute (우측 상단) |
| background | transparent |
| border | 0 |
| width | `~40px`, height `~40px` |
| svg/cross icon | `material-symbols-outlined` 또는 FontAwesome `fa-times` (원본 svg-inline--fa-times 발견) |

### `.tit.pb_3`
- 모달 메인 타이틀, 큰 텍스트
- font-family `var(--kist-font-display)` 또는 `var(--kist-font-sans)` + `var(--kist-fw-bold)`
- color: `var(--kist-ink)`, padding-bottom: `var(--kist-space-6)`

### `.tit.f_cyan` / `.f_cyan`
- color: `var(--kist-link)` (`--k_color1`, cyan 보조)
- 부제목/링크/포인트 텍스트에 사용

### `.cont .txt`
- font-family `var(--kist-font-sans)`, font-weight `var(--kist-fw-medium)`
- font-size `~14~16px`
- line-height `1.6~1.8`

### `.lists.bar li`
- 좌측에 `-` bar 마커 (CSS `::before` 또는 list-style)
- `.lists.num.cir` 변종 — 번호 + 원형 마커
- `.lists.num.comma` 변종 — 번호 + 콤마

## 상태/변종
- **service_pop01 ~ service_pop06** — 약관 종류별 모달 id
- `close_all` 클래스 — 모든 모달 닫기 트리거
- 모바일 → 컨텐츠 박스가 풀스크린 차지

## 시각 참조
- 스크린샷 미포함 (모달 클릭 시 활성)
- 원본 마크업: `_workspace/01_raw/pages/index/index.html` line 4846~
