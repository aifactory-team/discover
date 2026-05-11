# Quick Menu (아이콘 그리드)

## 요약
홈 페이지의 `section#section4`에 위치한 8칸 아이콘 메뉴. 각 항목은 외부 사이트 또는 내부 페이지로 이동하는 단축 메뉴.

## 발견 위치
- pages/index `section#section4 .quick_menu_wrap .quick_wp`

## HTML 골격

```html
<section class="section" id="section-quick">
  <div class="section_inner">
    <div class="quick_menu_wrap">
      <div class="title_wrap">
        <p class="section_title kimm">QUICK MENU</p>
      </div>
      <div class="quick_wp">
        <ul class="kist-quick-grid">
          <li><a href="#" target="_blank" title="새창으로 열기">[QUICK_1]</a></li>
          <li><a href="#" target="_blank" title="새창으로 열기">[QUICK_2]</a></li>
          <li><a href="#" target="_blank" title="새창으로 열기">[QUICK_3]</a></li>
          <li><a href="#" target="_blank" title="새창으로 열기">[QUICK_4]</a></li>
          <li><a href="#" target="_blank" title="새창으로 열기">[QUICK_5]</a></li>
          <li><a href="#" target="_blank" title="새창으로 열기">[QUICK_6]</a></li>
          <li><a href="#" target="_blank" title="">[QUICK_7]</a></li>
          <li><a href="#" target="_blank" title="새창으로 열기">[QUICK_8]</a></li>
        </ul>
      </div>
    </div>
  </div>
</section>
```

## 핵심 스타일 (추정 — 외부 CSS T3에서 정밀화)

### `.quick_wp ul`
| 속성 | 값 |
|------|---|
| display | `grid` 또는 `flex` |
| grid-template-columns | `repeat(8, 1fr)` (1행 8칸) |
| gap | `var(--kist-space-6)` ~ `var(--kist-space-8)` |

### `.quick_wp ul li a`
| 속성 | 값 |
|------|---|
| display | flex column / center |
| text-align | center |
| color | inherit |
| font-family | `var(--kist-font-sans)` |
| font-size | `var(--kist-fs-body)` |
| padding | `var(--kist-space-6) var(--kist-space-0)` |
| 아이콘 자리 | `::before` 또는 별도 `<img>` (원본은 백그라운드 이미지 추정) |

## 상태/변종
- hover → color `var(--kist-brand-primary)`, 아이콘 강조
- 모바일 (<768px) → 그리드를 2~4 컬럼으로 reflow

## 메뉴 목록 (원본 — 가이드 사용 시 placeholder로 치환)
1. 분석의뢰
2. 창업지원
3. 기술상담
4. 미래융합 전략센터
5. 견학신청
6. 키스트 미래재단
7. KIST School
8. 홍릉 강소연구 개발특구

## 시각 참조
- 스크린샷 미포함 (페이지 중하단 — 1440 캡쳐는 hero만 노출)
