# Footer

## 요약
KIST 푸터는 3행 구조 — (1) 좌측: 정책 링크 행(`ft_nav`) + 만족도 collapse(`satis_info`) + 로고/주소/카피라이트(`ft_info`), (2) 우측: Family Site 드롭다운(`site_wrap`) + SNS 마크(`ft_mark`) + 인증 마크(`ft_mark`). 상단 1px 회색 보더로 본문과 구분.

## 발견 위치
- pages/index `<footer>` (line 4687 ~ 4845) — 모든 페이지에 공통

## HTML 골격

```html
<footer class="kist-footer">
  <div class="ft_bottom">
    <div class="ft_inner">

      <!-- 좌측 영역 -->
      <div class="ft_left">

        <!-- 정책/약관 링크 -->
        <ul class="ft_nav">
          <li class="ft_nav_item">
            <a href="#" class="ft_link popup">개인정보처리방침</a>
          </li>
          <li class="ft_nav_item">
            <a href="#" class="ft_link popup" data-id="service_pop02">이메일무단수집거부</a>
          </li>
          <li class="ft_nav_item">
            <a href="#" class="ft_link popup" data-id="service_pop03">소비자안내</a>
          </li>
          <li class="ft_nav_item">
            <a href="#" class="ft_link popup" data-id="service_pop04">고객헌장</a>
          </li>
          <li class="ft_nav_item">
            <a href="#" class="ft_link popup" data-id="service_pop05">서비스이행표준</a>
          </li>
          <li class="ft_nav_item">
            <a href="#" class="ft_link satis_open">정보만족도</a>
          </li>
        </ul>

        <!-- 만족도 평가 영역(collapse — form.md 참조) -->
        <div class="satis_info"><!-- 평가 라디오 + 입력 + 버튼 --></div>

        <!-- 로고 + 주소 + 카피라이트 -->
        <div class="ft_info">
          <div class="ft_logo">
            <a href="/">
              <img src="[FOOTER_LOGO_URL]" alt="[BRAND_NAME]">
            </a>
          </div>
          <div class="ft_info">
            <div class="ft_adr_text">
              <p>[ADDRESS]</p>
              <p>[TEL_FAX]</p>
              <p class="ft_copyright">[COPYRIGHT_NOTICE]</p>
            </div>
          </div>
        </div>
      </div>

      <!-- 우측 영역 -->
      <div class="ft_right">
        <div class="ft_util">

          <!-- Family Site 드롭업 -->
          <div class="site_wrap">
            <button class="site_btn" aria-expanded="false">Family Site</button>
            <ul>
              <li><a href="#" target="_blank">[FAMILY_SITE_1]</a></li>
              <li><a href="#" target="_blank">[FAMILY_SITE_2]</a></li>
              <li><a href="#" target="_blank">[FAMILY_SITE_3]</a></li>
              <!-- ... -->
            </ul>
          </div>

          <!-- SNS 아이콘 마크 -->
          <div class="ft_mark">
            <ul>
              <li class="facebook"><a href="#" target="_blank"><img src="[SNS_FB_URL]" alt="[SNS_FB]"></a></li>
              <li class="youtube"><a href="#" target="_blank"><img src="[SNS_YT_URL]" alt="[SNS_YT]"></a></li>
              <li class="insta"><a href="#" target="_blank"><img src="[SNS_IG_URL]" alt="[SNS_IG]"></a></li>
              <li class="blog"><a href="#" target="_blank"><img src="[SNS_BLOG_URL]" alt="[SNS_BLOG]"></a></li>
            </ul>
          </div>

          <!-- 인증/어워드 마크 -->
          <div class="ft_mark">
            <ul>
              <li><img src="[CERT_MARK_1]" alt="[CERT_1]"></li>
              <li><img src="[CERT_MARK_2]" alt="[CERT_2]"></li>
              <li><img src="[CERT_MARK_3]" alt="[CERT_3]"></li>
            </ul>
          </div>

        </div>
      </div>

    </div>
  </div>
</footer>
```

## 핵심 스타일 (computed)

### `footer` (루트)
| 속성 | 값 |
|------|---|
| position | `relative` |
| width | `100%` |
| height | `273px` |
| border-top | `1px solid var(--kist-divider)` |
| border-right | `0` |
| border-bottom | `0` |
| background | transparent (body `var(--kist-surface)`) |
| font-family | `var(--kist-font-sans)` |
| font-size | `var(--kist-fs-body)` |
| font-weight | `var(--kist-fw-medium)` |
| line-height | `var(--kist-lh-tight)` |
| color | `var(--kist-ink)` |

### `.ft_nav li a.ft_link`
| 속성 | 값 |
|------|---|
| color | `var(--kist-ink)` |
| font-weight | `var(--kist-fw-medium)` |
| padding | `var(--kist-space-0) var(--kist-space-4)` (구분자 또는 gap) |

`개인정보처리방침` 항목은 일반적으로 굵게/강조됨 — 첫 항목 강조 처리 권장.

### `.ft_copyright`
| 속성 | 값 |
|------|---|
| color | `var(--kist-warm-gray)` |
| font-size | `~12px` |
| font-family | `var(--kist-font-sans)` |

### `.site_wrap .site_btn`
| 속성 | 값 |
|------|---|
| background | transparent |
| border | `1px solid var(--kist-divider)` |
| padding | `var(--kist-space-3) var(--kist-space-4)` |
| cursor | pointer |
| color | inherit |
| aria-expanded | `"false"` 기본 / `"true"` 펼침 |

### `.ft_mark img`
| 속성 | 값 |
|------|---|
| height | `~40~50px` |
| filter | none |
| object-fit | contain |

## 상태/변종
- **Family Site 드롭업** → `aria-expanded="true"`로 토글, `ul`이 위로 펼쳐짐
- **정보만족도 클릭** → `.satis_info` collapse 펼침 (form.md radio 그룹 노출)
- **SNS 아이콘 hover** → 별도 `_on.png` 변종 이미지 swap (원본 코드 주석에 흔적 — 현 버전은 단일 이미지)
- **모바일** → 좌/우 컬럼이 세로로 stack, Family Site 풀폭 셀렉트

## 시각 참조
- 스크린샷 미포함 (footer는 페이지 최하단 — `_workspace/01_raw/screenshots/index_1440.png`는 상단 영역만 캡쳐)
- 원본 마크업 위치: `_workspace/01_raw/pages/index/index.html` line 4687~4845
