# KIST_template.pptx — 디자인 DNA 사양서 (v2 Modern)

KIST 공식 발표 템플릿의 정밀 디자인 사양 + 모던 디자인 토큰. analyst가 추출에 실패했을 때의 폴백 기준이자, 빌더/사람이 디자인을 이해하기 위한 참조 문서.

## 슬라이드 크기

| 속성 | 값 |
|------|----|
| Width | 12,192,000 EMU = 13.33 inches |
| Height | 6,858,000 EMU = 7.50 inches |
| Aspect ratio | 16:9 |

## 레이아웃 마스터 (원본 템플릿)

| Index | 내부 이름 | 카테고리 | 용도 |
|-------|----------|---------|------|
| 0 | `2_제목 슬라이드` | content | 본문 슬라이드 마스터 |
| 1 | `제목 슬라이드` | title | 타이틀 슬라이드 마스터 |

## 모던 디자인 토큰 (Required)

빌더는 모든 텍스트·도형에 다음 토큰을 사용한다. 임의 색상 금지.

```python
COLORS = {
    'primary':       '1F497D',  # KIST 다크 네이비 — 제목/강조
    'primary_light': '4F81BD',  # 보조 블루
    'text_strong':   '111827',  # 본문 강조
    'text_body':     '374151',  # 본문 기본
    'text_muted':    '6B7280',  # 보조 텍스트/푸터
    'text_subtle':   '9CA3AF',  # 캡션
    'border_light':  'E5E7EB',  # 카드 외곽선/섹션 번호
    'bg_subtle':     'F9FAFB',  # placeholder 배경
    'white':         'FFFFFF',
}
KOREAN_FONT = '맑은 고딕'
```

## 폰트 강제 통일 정책

PowerPoint의 latin 폰트가 Cambria/Times로 fallback되어 영문('AI', 'I') 만 Serif로 렌더링되는 사고를 방지하기 위해, **모든 run의 latin/eastAsia/cs 세 attribute에 동시에 맑은 고딕을 강제 설정**한다.

```python
# 빌더의 set_font 함수가 자동 적용
def set_font(run, name='맑은 고딕', size_pt=14, bold=False, color_hex='374151'):
    rPr = run._r.find(qn('a:rPr'))
    for tag in ('a:latin', 'a:ea', 'a:cs'):
        existing = rPr.find(qn(tag))
        if existing is not None:
            existing.set('typeface', name)
        else:
            el = etree.SubElement(rPr, qn(tag))
            el.set('typeface', name)
    # ... size/bold/color
```

## 슬라이드 크기 사양

원본 4장의 시각 자산은 빌더가 슬라이드 통째 복제(`clone_slide`)로 자동 보존하므로, 상세 좌표는 신규 합성 카테고리에만 필요하다.

## 공통 Chrome 패턴 (본문 슬라이드)

원본 Slide 2/3/4의 chrome은 clone 시 자동 보존. 신규 합성 시 다음 좌표 적용.

### 슬라이드 제목 (헤더 바)
| 속성 | 값 |
|------|----|
| 좌표 | left=0.26, top=0.11 |
| 크기 | width=11.06, height=0.85 |
| 폰트 | 맑은 고딕, 32pt, Bold |
| 색상 | `primary` (#1F497D) |
| 정렬 | LEFT |

### Divider Line (제목 아래 가로선) — clone 시 보존
| 속성 | 값 |
|------|----|
| 위치 | (0.26, 1.94) → (13.34, 1.94) |
| 색상 | `primary` |
| 두께 | 1.0pt |

### KIST 로고 (우상단) — clone 시 보존
원본 슬라이드의 그룹 도형(KI 그래픽 + "Korea Institute of Science and Technology")을 그대로 보존. 별도 추출/합성하지 않는다.

### 좌측 컬러바 — clone 시 보존
원본 슬라이드의 좌측 컬러바(주황 짧은 라인 + 그린 짧은 라인)를 그대로 보존. 합성 시 신중하게 시도하지 않을 것.

### Footer (학회/행사명)
| 속성 | 값 |
|------|----|
| 좌표 | left=0.45, top=6.98 |
| 크기 | width=6.0, height=0.2 |
| 폰트 | 맑은 고딕, 10pt |
| 색상 | `text_muted` |

### Page Number (우하단)
| 속성 | 값 |
|------|----|
| 좌표 | left=12.6, top=6.93 |
| 크기 | width=0.4, height=0.4 |
| 폰트 | 맑은 고딕, 10pt |
| 정렬 | RIGHT |

## 모던 카드 스타일

빌더는 카드를 다음 사양으로 합성한다.

| 속성 | 값 | 비고 |
|------|----|------|
| Shape | `MSO_SHAPE.ROUNDED_RECTANGLE` | |
| Fill | `#FFFFFF` (white) | solid |
| Border color | `#E5E7EB` (border_light) | |
| Border width | 0.5pt | 얇은 외곽선 |
| Corner radius | adjustment 0.10 | 작은 모서리 |
| Shadow | XML `outerShdw` blur 63500 dist 25400 alpha 12% | 부드러운 그림자 |
| Vertical anchor | `MSO_ANCHOR.MIDDLE` | text 수직 가운데 |
| Padding (margin) | 0.35 inches | 사방 균등 |

## 모던 Bullet 마커

`▸` 텍스트 대신 작은 정사각형 사용. 색상은 `primary`, 크기는 본문보다 ~6pt 작게.

```python
# bullet 마커 + 텍스트 분리 패턴
rm = p.add_run()
rm.text = '■  '
set_font(rm, size_pt=9, color_hex=COLORS['primary'])
r = p.add_run()
r.text = bullet
set_font(r, size_pt=15, color_hex=COLORS['text_body'])
```

## 모던 Section Divider

Roman 'I'/'II' 대신 두자리 숫자 '01'/'02' 사용.

```python
roman_to_num = {'I': '01', 'II': '02', 'III': '03', 'IV': '04', 'V': '05',
                'VI': '06', 'VII': '07', 'VIII': '08', 'IX': '09', 'X': '10'}
```

| 속성 | 값 |
|------|----|
| 숫자 폰트 크기 | 130pt Bold |
| 숫자 색상 | `border_light` (#E5E7EB, 옅은 회색) |
| 수직 디바이더 | width=0.04 inches, height=1.8 inches, fill=`primary` |
| 제목 폰트 | 36pt Bold, `primary` |

## 슬라이드별 분류 (원본 4장)

### Slide 0 — Title (`category: title`)
- 풀-블리드 KIST 캠퍼스 야간 사진 (image1.png, 2000x1125)
- TextBox 8 (4.59, 1.23, 4.54x1.72): 메인 발표 제목 — "OOOOO, OOOOOO" placeholder
- 그룹 10 (8.13, 6.57): 우하단 발표자 직책/이름 — "한국과학기술연구원 원장" + "오상록"
- 빌더는 흰색 강제 + Bold 첫 줄로 치환

### Slide 1 — Agenda (`category: agenda`)
- 좌측 picture (그림 17, 6.50x7.37): sankey-like 추상 이미지
- TextBox 30 (0.45, 0.70): "목 차" 세로 라벨
- 그룹 1 (7.85, 2.67) 안에 TextBox 33/37/41: 항목 텍스트 3개
- 빌더는 그룹 내부 텍스트박스 중 길이 5+ 인 것을 top 좌표 정렬로 매칭

### Slide 2 — Content with Curved Timeline (`category: content-timeline`)
- 제목 + 디바이더 + 3-column 헤더 + 곡선 연결 사진 카드들
- 빌더는 통째 복제하고 제목만 치환 (복잡한 다이어그램은 사용자가 직접 편집)

### Slide 3 — Content with Year Timeline (`category: content-yearline`)
- 제목 + 가로 연도축(2004~2025) + 사건 박스 카드
- 통째 복제 + 제목만 치환

## 신규 카테고리 합성 시 베이스

| outline category | 베이스 슬라이드 | 처리 |
|------------------|---------------|------|
| `title` | 0 | 통째 복제 + TextBox 8/그룹 10 치환 |
| `agenda` | 1 | 통째 복제 + 항목 텍스트 3개 치환 |
| `content-timeline` | 2 | 통째 복제 + 제목 치환 |
| `content-yearline` | 3 | 통째 복제 + 제목 치환 |
| `content-section-divider` | 1 | 복제 → body zone 클리어 → 모던 섹션 합성 |
| `content-bullet` | 1 | 복제 → body 클리어 → 헤드라인 + bullet 합성 |
| `content-card-grid` | 1 | 복제 → body 클리어 → 모던 카드 합성 |
| `content-image-text` | 1 | 복제 → body 클리어 → 좌측 placeholder + 우측 텍스트 |
| `closing` | 1 | 복제 → body+title 클리어 → 중앙 vertical center |
| `content-comparison` | 1 | 복제 → body 클리어 → 2-card grid |

## 폰트 호환성 (한글 깨짐 방지)

빌더의 `set_font`는 다음 우선순위로 동작:

1. `맑은 고딕` (Windows 기본, macOS에 패키지로 설치 가능)
2. PowerPoint가 시스템에 맑은 고딕이 없으면 자동 폴백
3. 그러나 `latin` attribute에도 맑은 고딕을 강제 지정하여 영문이 Cambria로 fallback되는 사고 방지

## archive Cleanup 정책 (PowerPoint 호환성)

빌드 후 `cleanup_orphan_slides()`가 자동으로:
- `presentation.xml.rels`에 참조되지 않는 `slide*.xml` 제거
- 해당 슬라이드의 `_rels/slide*.xml.rels` 제거
- 그 슬라이드가 가리키던 orphan `notesSlide*.xml` 제거
- `[Content_Types].xml`의 Override 항목 정리 (regex 기반, namespace 보존)

이 정리 없이 빌드된 PPTX는 PowerPoint가 "프레젠테이션 복구가 시도될 수 있습니다" 경고를 띄움.
