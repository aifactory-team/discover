# KIST Design Guide

본 스킬은 **한국과학기술연구원(KIST, https://kist.re.kr)** 공식 사이트에서 자동 추출한 디자인 가이드입니다. 메인 페이지 + 5개 서브 페이지(intro/research/notice/intro_org/promote)의 실제 빌드 산출물(`main.css`, `main-renew.css`, `sub.css`, `font.css` 등)과 6개 로고 PNG의 픽셀 분석에 기반합니다.

## 빠른 시작

### 1) CSS 변수만으로

```html
<link rel="stylesheet" href="./reference/tokens.css">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet">
<style>
  body { font-family: var(--kist-font-sans); color: var(--kist-ink); background: var(--kist-surface); }
  .cta { background: var(--kist-cta); color: white; padding: 12px 24px; border: 0; border-radius: 0; }
  a    { color: var(--kist-link); }
  a:hover { color: var(--kist-link-hover); }
</style>
```

### 2) 핵심 토큰 한눈에

| 역할 | 토큰 | 값 |
|---|---|---|
| Brand primary (로고·CTA·active) | `--kist-brand-primary` | `#E03710` |
| Brand primary hover | `--kist-brand-primary-dark` | `#98260F` |
| Link / Outline button | `--kist-ui-blue` | `#2A82D5` |
| Link hover | `--kist-ui-blue-hover` | `#1750A2` |
| **Input border 전용** | `--kist-ui-accent` | `#D84725` |
| Ink (본문) | `--kist-ink` | `#000000` |
| Body text | `--kist-text` | `#555555` |
| Warm gray (카피라이트) | `--kist-warm-gray` | `#727069` |
| Divider (푸터 상단) | `--kist-divider` | `#C8C8C8` |
| Surface | `--kist-surface` | `#FFFFFF` |
| Signature gradient | linear | `#FF7E00 → #E03710` |

### 3) Shape / Surface 규칙

- **`border-radius: 0`** (KIST = sharp). 카드·버튼·입력 모두 직각.
- **`box-shadow: none`** (KIST = flat). 그림자 없음이 기본.
- 폰트: `GmarketSans` (UI) / `KIMM_Bold` (display, `.kimm` 모디파이어) / `notokr` (icon 버튼).

## 디렉토리

```
~/.claude/skills/kist-brand-guidelines/
├── SKILL.md                        — 디자인 가이드 본문 (11 섹션)
├── README.md                       — 본 파일
├── LICENSE_NOTICE.md               — KIST 자산 소유권 + 폰트 라이선스
├── tokens/
│   ├── colors.json                 — 컬러 토큰 + evidence (revision 3)
│   ├── typography.json             — 폰트 패밀리·스케일
│   ├── spacing.json                — 13-step + xs..3xl
│   ├── radius.json                 — default 0
│   ├── shadows.json                — default none
│   ├── effects.json                — transitions·opacity·z-index
│   └── evidence.json               — 토큰별 (file, selector, property) traceback
├── reference/
│   ├── tokens.css                  — 즉시 import용 단일 :root 블록
│   ├── tokens.json                 — 모든 토큰 합본 JSON
│   └── components/                 — 12개 컴포넌트 패턴 .md 상세
├── assets/
│   ├── logos/                      — 6 PNG (main / main_on / white / footer / popup / 60anniversary)
│   ├── icons/                      — 32 (소셜·인증·UI·breadcrumb·research-domain·board·인라인 SVG)
│   ├── favicons/                   — 2 (.ico)
│   ├── og/                         — 비어있음 (KIST 사이트 미설정)
│   ├── manifest.json               — 40 자산 메타 + 27 폰트 URL meta
│   ├── aliases.json
│   └── SUMMARY.md
├── examples/
│   ├── signature-page.html         — KIST 룩 풀 페이지 한 장
│   └── component-gallery.html      — 컴포넌트 갤러리
└── screenshots/
    └── source_*.png                — KIST 원본 스크린샷 (5장 @1440)
```

## 라이센스

본 스킬에 포함된 자산(로고·아이콘·favicon·스크린샷)의 소유권은 KIST에 있습니다. 자세한 내용은 `LICENSE_NOTICE.md` 참조.

폰트(GmarketSans / KIMM_Bold / NotoKr / Material Icons)는 각각 별도 라이선스를 따릅니다. 본 스킬에는 폰트 파일이 포함되어 있지 않으며, 메타데이터만 `assets/manifest.json`의 `fonts` 필드에 기록되어 있습니다.

## 사용 범위

본 스킬은 KIST와 동일한 룩&필의 웹페이지/랜딩/대시보드/슬라이드/제안서/이메일을 만들거나 리브랜딩할 때 토큰·컴포넌트·예시 코드를 즉시 제공하는 **참조 디자인 시스템**입니다.

**KIST 명의의 공식 산출물(보도자료, 공식 홈페이지, 명함, 공식 발표자료) 제작 용도가 아닙니다**. 그러한 용도라면 KIST 공식 채널(https://kist.re.kr)을 통해 공식 브랜드 자산을 별도로 요청하십시오.

## 생성 정보

- **생성 일시**: 2026-05-12
- **출처**: https://kist.re.kr/ko/index.do + 5개 서브 페이지
- **추출 페이지 수**: 6 (index, intro, research, notice, intro_org, promote)
- **추출 자산 수**: 40 (logos 6, icons 32, favicons 2, og 0)
- **추출 토큰 수**: colors 26 + typography 12 + spacing 13 + radius 6 + shadows 5 + effects (transitions/opacity/z-index) = ~68 CSS variables
- **수집 워크플로우**: `kist-brand-build` 6-agent 팀 (web-investigator → token-extractor + asset-collector + component-pattern-analyzer → brand-skill-author → visual-qa-reviewer)
