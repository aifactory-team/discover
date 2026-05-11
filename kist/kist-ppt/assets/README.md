# Assets

이 폴더는 분석 시 추출된 KIST 템플릿 자산을 저장하는 위치입니다.

## 예상 파일

- `kist_logo.png` — analyst가 템플릿에서 추출한 KIST 로고
- (선택) `kist_campus_bg.jpg` — 타이틀 슬라이드 배경 이미지

## 동작 방식

- `kist-template-analyst` 에이전트가 KIST_template.pptx 실행 시 자동으로 `_workspace/01_assets/` 에 추출
- 이 폴더는 빈 상태로 시작 (스킬 배포 시 라이선스 이슈 회피)
- 사용자가 KIST 공식 로고를 별도 보유한 경우 이 폴더에 직접 배치 가능 (이름: `kist_logo.png`)
