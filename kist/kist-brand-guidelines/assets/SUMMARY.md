# KIST Brand Assets — SUMMARY

- **수집 시점**: 2026-05-11T15:01:42+00:00
- **출처**: https://kist.re.kr/
- **총 자산 수**: 39개 (메인 23 + 서브페이지 16)
- **수집 에이전트**: kist-asset-collector (T6/T7)
- **수집 페이지**: index, intro, research, notice, intro_org, promote (6 pages)

## 디렉토리 구조
```
_workspace/02_assets/
├── logos/         # 6개 PNG (main / main_on / footer / white / popup / 60anniversary)
├── icons/         # 32개: 소셜·인증마크·UI·breadcrumb·research-domain·board·인라인 SVG
├── favicons/      # favicon.ico
├── og/            # 비어있음
├── manifest.json  # 39개 자산 메타데이터
├── aliases.json   # hash 중복 매핑 (현재 0)
├── LICENSE_NOTICE.md
└── SUMMARY.md
```

## Role별 자산 (23개 role)

| Role | 개수 | 파일 |
|------|------|------|
| `board-icon-dropdown` | 1 | board_icon_clampDown.png |
| `board-icon-pagination` | 2 | board_icon_clampNext.png, board_icon_clampLast.png |
| `board-icon-search` | 1 | board_icon_finder.png |
| `breadcrumb-depart` | 1 | icon_depart_home.png |
| `breadcrumb-home` | 1 | icon_home.png |
| `certification-mark` | 3 | mark_ieco_award.png, mark_web_accessibility.png, mark_web_award.png |
| `favicon` | 1 | favicon.ico |
| `footer-logo-mono` | 1 | logo_footer.png |
| `logo-large-light-bg` | 1 | logo_white.png |
| `popup-logo-mini` | 1 | logo_popup.png |
| `primary-logo-color` | 1 | logo_main.png |
| `primary-logo-color-on-dark` | 1 | logo_main_on.png |
| `research-domain-icon` | 5 | icon_semiconductor_common_01.png, icon_semiconductor_common_02.png, icon_semiconductor_common_03.png, icon_semiconductor_01.png, icon_semiconductor_02.png |
| `social-icon` | 4 | social_facebook.png, social_instagram.png, social_naverblog.png, social_youtube.png |
| `special-60th-anniversary` | 1 | logo_60anniversary.png |
| `ui-icon-chevron` | 1 | ico_depth.png |
| `ui-icon-clamp-off` | 1 | icon_clampDown_off.png |
| `ui-icon-clamp-on` | 1 | icon_clampDown_on.png |
| `ui-icon-close` | 2 | svg_times.svg, icon_btnClose.png |
| `ui-icon-control` | 2 | slide_pause.png, slide_play.png |
| `ui-icon-link` | 5 | ico_blog.png, ico_facebook.png, ico_insta.png, ico_youtube.png, icon_email.png |
| `ui-icon-search` | 1 | svg_search.svg |
| `ui-icon-sitemap` | 1 | ico_site.png |

## 핵심 발견

### 브랜드 컬러 (로고 픽셀 빈도)
- **Primary**: `#E03710` (vivid red/orange) — 헤더·팝업·메인 로고 일관
- **Variants** (60주년 한정): `#E54125` / `#E14024` / `#98260F`
- **Footer mono**: `#CBCBCB`
- **Light/dark toggle**: `#FFFFFF` ↔ `#000000` (logo_main vs logo_main_on)

### 서브페이지에서 발견한 신규 자산 (16개)
- **Breadcrumb**: icon_home, icon_depart_home (홈 / 부서 홈 분리)
- **Research domain icons**: 5개 semiconductor 계열 (research 페이지에서 도메인 분류 시각화)
- **Board**: clampDown, clampNext, clampLast, finder (게시판 페이지네이션/검색)
- **UI**: ico_site (사이트맵 트리거), clampDown_off/on (드롭다운 토글)
- **email/btnClose**: 부가 UI

### 인라인 SVG (FontAwesome) — 메인+서브 동일
- `svg_search.svg` (검색), `svg_times.svg` (닫기) — `fill="currentColor"` (토큰 친화)

### 제외 자산
- 뉴스 콘텐츠 이미지 (`/board/attach/image/...`) — KISToday 표지, 인물 인터뷰
- 시설 사진 (KIST-LLNL.jpg, main2026_NN.jpg) — 룩&필 추출에 불필요
- popup_banner02.jpg, media_banner02.jpg — 일회성 광고 배너

## 완료 상태

- T6 (로고/심볼/아이콘 수집): COMPLETED
- T7 (manifest.json + dedup + LICENSE_NOTICE.md): COMPLETED
- 6 페이지 통합 후 자산 추가 append: COMPLETED