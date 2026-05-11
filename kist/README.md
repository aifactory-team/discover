# KIST Skills

KIST(한국과학기술연구원, https://kist.re.kr) 도메인의 Claude Code 스킬 묶음.

## Skills

### [`kist-brand-guidelines`](./kist-brand-guidelines)

KIST 공식 사이트에서 추출한 디자인 가이드 — 시그니처 레드 `#E03710`, 오렌지→레드 시그니처 그라디언트, 직각(radius:0) + 플랫(shadow:none) shape language, 6종 로고 PNG, GmarketSans/KIMM_Bold/notokr 폰트 폴백, 17개 컴포넌트 패턴, 122개 CSS 변수 토큰. KIST 룩&필의 웹페이지·발표자료·문서·이메일을 작성할 때 사용.

**트리거 키워드:** `KIST 스타일`, `KIST 디자인`, `KIST 브랜드`, `KIST 룩앤필`, `kist-brand-guidelines`, `KIST 페이지 만들어`

### [`kist-finder`](./kist-finder)

KIST 사전 수집·구조화된 markdown 지식베이스(인물 1,347명·부서 117개·키워드 4,093개)를 grep + Read로 검색하여 자연어 질의(이름·분야·부서)에 매칭되는 담당자/연구책임자를 즉시 제시. 결정적 오프라인 동작(네트워크 호출 없음).

**트리거 키워드:** `KIST 전문가`, `KIST 담당자`, `KIST 누가`, `KIST PI`, `KIST 책임연구원`, `KIST에 ~ 전문가`, `/kist-finder`

### [`kist-ppt`](./kist-ppt)

KIST 공식 발표자료(PPTX)를 KIST_template.pptx의 디자인 톤앤매너에 맞춰 자동 생성. 4-에이전트 팀(template-analyst → outline-architect → slide-builder → qa-reviewer) 협업으로 학회 기조강연·세미나·R&D 보고용 슬라이드 덱을 산출. KIST 톤(맑은 고딕, 다크 네이비 #1F497D, 좌측 컬러바, 우상단 KIST 로고, 학회 푸터)을 보장.

**트리거 키워드:** `KIST 발표자료`, `KIST PPT`, `KIST 슬라이드`, `KIST 기조강연`, `KIST 세미나`, `kist-ppt`

## Install

```bash
cd discover
for d in kist/*/; do
  name=$(basename "$d")
  ln -sfn "$(pwd)/$d" "$HOME/.claude/skills/$name"
done
```

## License & data ownership

- **KIST 로고·심볼·아이콘·이미지·발표 템플릿**은 한국과학기술연구원 소유. 각 스킬 디렉터리 안의 `LICENSE_NOTICE.md`를 확인하세요.
- **인물 디렉터리(`kist-finder/data/`)**는 KIST 공식 홈페이지의 공개 정보를 재구조화한 것입니다. 원본 권리는 KIST에 있으며, 본 데이터셋은 검색·매칭 편의를 위한 참조 인덱스입니다. **개인정보 무단 수집·재배포 금지**.
- 본 폴더의 스킬은 **KIST 룩 참조용 디자인 시스템 / 정보 검색 도구**이며, **KIST 명의의 공식 산출물 제작 용도가 아닙니다.**
- KIST 명의로 발표자료·문서·홈페이지를 제작하려면 KIST의 별도 허가를 받으세요.

## Provenance

본 폴더의 스킬은 다음 자동화 하네스로 생성되었습니다 (2026-05-11 ~ 2026-05-12):

- `kist-brand-guidelines`: `kist-brand-build` 하네스의 6-에이전트 팀 (cheliped-browser로 kist.re.kr 크롤 → 토큰/자산/컴포넌트 추출 → 스킬 작성 → 시각 QA)
- `kist-finder`: KIST 조직도/연구소 페이지 크롤 + 구조화
- `kist-ppt`: KIST_template.pptx 분석 기반 4-에이전트 PPT 생성기

## Skill format

각 스킬은 `SKILL.md` (또는 `skill.md`) frontmatter를 가집니다:

```yaml
---
name: kist-brand-guidelines
description: "...트리거 키워드를 포함한 적극적 설명..."
---
```

`~/.claude/skills/<name>/`에 설치되면 Claude Code가 description의 키워드에 자동 트리거됩니다.
