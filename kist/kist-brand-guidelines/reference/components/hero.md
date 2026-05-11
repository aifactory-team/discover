# Hero / Main Visual (메인 슬라이더)

## 요약
홈 첫 화면의 풀 와이드 슬라이더(slick 기반). 풀 배경 이미지 + 좌측 상단 KIST 흰색 로고 + 우측 하단 슬라이드 도트/카운터 + 페이지 진입형 검색바(`search_wrap`)가 결합된 히어로. height = 화면 거의 풀.

## 발견 위치
- pages/index (section#section1) — 0,0 ~ 1440,720 영역 전체

## HTML 골격

```html
<section class="section on" id="section-hero">
  <div class="section_inner">
    <div class="main_contents_wrap">

      <!-- 슬라이더 본체 -->
      <div class="main_slide">
        <ul class="slick-initialized slick-slider slick-dotted">
          <li><img src="[HERO_IMG_1]" alt="" class="pc"><img src="[HERO_IMG_1_MOBILE]" alt="" class="mobile"></li>
          <li><img src="[HERO_IMG_2]" alt="" class="pc"><img src="[HERO_IMG_2_MOBILE]" alt="" class="mobile"></li>
          <li><img src="[HERO_IMG_3]" alt="" class="pc"><img src="[HERO_IMG_3_MOBILE]" alt="" class="mobile"></li>
        </ul>

        <!-- 좌측 상단 로고 오버레이 -->
        <div class="slide_inner">
          <div class="txt_wrap">
            <div class="img_add">
              <img src="[LOGO_WHITE_URL]" alt="[BRAND_NAME]">
            </div>
          </div>
        </div>

        <!-- 우측 하단 컨트롤: 도트 + 재생/정지 + 카운터 -->
        <div class="control">
          <div class="dots">
            <ul class="slick-dots" role="tablist">
              <li class="slick-active"><button type="button" aria-label="1 of 3">1</button></li>
              <li><button type="button" aria-label="2 of 3">2</button></li>
              <li><button type="button" aria-label="3 of 3">3</button></li>
            </ul>
          </div>
          <button type="button" class="pause"><span class="blind">정지</span></button>
          <button type="button" class="play"><span class="blind">재생</span></button>
          <div class="count kimm">
            <span class="current">1</span> <span>/</span> <span class="total">3</span>
          </div>
        </div>
      </div>

      <!-- 우측 하단 검색 바 -->
      <div class="search_wrap">
        <p class="txt kimm">SEARCH</p>
        <div class="input">
          <input type="text" placeholder="[SEARCH_PLACEHOLDER]">
          <button type="button" class="search_btn">
            <span class="blind">검색</span>
            <svg viewBox="0 0 512 512" aria-hidden="true"><!-- magnifier --></svg>
          </button>
        </div>
        <div class="hash_tag">
          <a href="#"><span>[HASHTAG_1]</span></a>
          <a href="#"><span>[HASHTAG_2]</span></a>
          <a href="#"><span>[HASHTAG_3]</span></a>
        </div>
      </div>

    </div>
  </div>
</section>
```

## 핵심 스타일 (raw)

### `section.on#section1`
| 속성 | 값 |
|------|---|
| width | `100%` (`1913px` @1440 viewport — full-bleed) |
| height | `946px` (1차 측정, 풀 뷰포트) |
| position | `static` |
| background | hero img full-cover (auto, 픽셀 단위) |

### `.search_wrap input`
| 속성 | 값 |
|------|---|
| background | `var(--kist-surface)` |
| border | `1px solid var(--kist-ui-accent)` (KIST 입력 보더 전용 액센트) |
| border-radius | `var(--kist-radius-none)` |
| height | `65px` |
| padding | `var(--kist-space-px) var(--kist-space-5) var(--kist-space-0) var(--kist-space-5)` |
| font-family | `var(--kist-font-sans)` |
| font-size | `var(--kist-fs-input)` |
| line-height | `var(--kist-lh-input)` |

### `.search_wrap .txt.kimm` ("SEARCH" 라벨)
| 속성 | 값 |
|------|---|
| font-family | `var(--kist-font-display)` |
| font-weight | `var(--kist-fw-medium)` (실측 — KIMM_Bold weight 표현) |
| font-size | `var(--kist-fs-display)` |
| line-height | `var(--kist-lh-display)` |

### `.control .count.kimm`
| 속성 | 값 |
|------|---|
| font-family | `var(--kist-font-display)` |
| color | `var(--kist-surface)` (히어로 위) |

## 상태/변종
- **slick 자동 재생**: `.pause` 표시, 클릭 시 `.play`로 전환
- **active dot**: `.slick-dots li.slick-active` — 채워진 도트(`var(--kist-ui-accent)` — KIST `--dot_color` 매핑)
- **PC/Mobile 이미지 분기**: `img.pc` / `img.mobile` 클래스로 viewport별 전환
- **AOS 애니메이션**: `data-aos="fade-right"|"fade-up"|"flip-up"` — 진입 시 등장
- **모바일 (<768px)**: 검색바(`search_wrap`)가 하단 분리, 도트 카운터가 가운데 정렬

## 시각 참조
`_workspace/01_raw/screenshots/index_1440.png` (영역: 0,0,1440,~720 — 히어로 풀 영역)
