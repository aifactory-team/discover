#!/usr/bin/env python3
"""
KIST raw HTML → structured indexes 파서.

입력: ~/.claude/skills/kist-finder/data/raw/*.html
출력:
  data/structured/org_tree.json    조직 트리 (KIST > 본부 > 부서)
  data/structured/people.json      인물 레코드
  data/structured/keyword_index.json  name·dept·keyword 역색인

정책:
  - 모든 인물 레코드에 source_url + evidence_quote 필수
  - 휴대전화/개인 이메일 자동 마스킹
  - 동명이인 분리 (이름+소속으로 고유 id)
"""
import re, json, os, datetime, hashlib
from html import unescape
from pathlib import Path

DATA = Path.home() / '.claude/skills/kist-finder/data'
RAW = DATA / 'raw'
STRUCT = DATA / 'structured'

# 마스킹 정규식
PHONE_RE = re.compile(r'01[016789][-\.\s]?\d{3,4}[-\.\s]?\d{4}|\+82[-\.\s]?10[-\.\s]?\d{3,4}[-\.\s]?\d{4}')
PERSONAL_EMAIL_RE = re.compile(r'\b[\w\.-]+@(gmail|naver|hanmail|daum|kakao|yahoo)\.(com|net)\b', re.I)

def mask(text):
    if not text: return text
    text = PHONE_RE.sub('[전화]', text)
    text = PERSONAL_EMAIL_RE.sub('[이메일]', text)
    return text

def strip_tags(s):
    return unescape(re.sub(r'<[^>]+>', '', s)).replace('\xa0', ' ').replace('&nbsp;', ' ').strip()

def slugify(name):
    return re.sub(r'[^a-zA-Z0-9가-힣]', '_', name)[:40]


# === 1) 조직도 파싱 ===
def parse_org_tree():
    f = RAW / 'ko_intro_organization-chart.html'
    if not f.exists():
        return {'root': {'id': 'kist', 'name': '한국과학기술연구원', 'children': []}}
    html = f.read_text()

    # 본부/연구소 박스 추출 (class="box type04"): 상위 노드
    # depth03/depth04 li: 하위 부서/연구단/연구실
    # 같은 frame 안의 박스가 본부, 그 아래 ul li가 자식

    frames = re.findall(r'<div class="frame">(.*?)</div>\s*</div>', html, re.DOTALL)

    root = {
        'id': 'kist',
        'name': '한국과학기술연구원',
        'name_en': 'Korea Institute of Science and Technology',
        'type': 'institute',
        'url': 'https://kist.re.kr/ko/index.do',
        'children': []
    }

    # 본부/연구소(orgz_depth01의 box type04) 추출
    units = re.findall(
        r'<div class="orgz_depth01"><a class="box type04"[^>]*href="([^"]*)"[^>]*>([^<]+)</a>(.*?)(?=<div class="orgz_depth01"|</div>\s*</div>)',
        html, re.DOTALL
    )

    for url, name, body in units:
        name = unescape(name).replace('&nbsp;', ' ').strip()
        unit_id = 'org-' + slugify(name)
        children = []

        # 안쪽의 depth02/03/04 항목들
        # depth02는 흔히 부서 단위, 그 안의 depth03/04는 팀
        # 단순화: 모든 li 텍스트와 href 수집
        items = re.findall(r'<a class="depth(\d{2})"[^>]*href="([^"]*)"[^>]*>([^<]+)</a>', body)
        cur_dept = None
        for depth, href, label in items:
            label = unescape(label).replace('&nbsp;', ' ').strip()
            href_full = 'https://kist.re.kr' + href.replace('&amp;', '&') if href.startswith('/') else href.replace('&amp;', '&')
            if depth in ('02',):
                cur_dept = {
                    'id': 'org-' + slugify(label),
                    'name': label,
                    'type': 'department',
                    'url': href_full,
                    'children': [],
                }
                children.append(cur_dept)
            elif depth in ('03', '04'):
                node = {
                    'id': 'org-' + slugify(label),
                    'name': label,
                    'type': 'team',
                    'url': href_full,
                    'children': [],
                }
                if cur_dept:
                    cur_dept['children'].append(node)
                else:
                    children.append(node)

        root['children'].append({
            'id': unit_id,
            'name': name,
            'type': 'headquarters' if '본부' in name else 'research_institute',
            'url': 'https://kist.re.kr' + url if url.startswith('/') else url,
            'children': children,
        })

    return {
        'version': datetime.date.today().isoformat(),
        'source_url': 'https://kist.re.kr/ko/intro/organization-chart.do',
        'last_built': datetime.datetime.now(datetime.UTC).isoformat(),
        'root': root,
    }


# === 2) 인물 디렉터리 파싱 ===
def parse_people():
    people = []
    name_dept_to_id = {}

    # 부서명 lookup: ste 번호 → 부서명 (조직도에서 추출)
    org_html_path = RAW / 'ko_intro_organization-chart.html'
    ste_to_dept = {}
    parent_chain = {}  # ste → list of parent names
    if org_html_path.exists():
        org_html = org_html_path.read_text()
        # 각 key-contacts link와 그 텍스트
        matches = re.findall(r'href="(/ko/intro/key-contacts\.do\?[^"]+)"[^>]*>([^<]+)<', org_html)
        for href, label in matches:
            href = href.replace('&amp;', '&')
            m = re.search(r'ste=(\d+)', href)
            if m:
                ste_to_dept[m.group(1)] = unescape(label).replace('&nbsp;', ' ').strip()
        # 부모 본부 매핑: 본부 box 안의 모든 ste 수집
        unit_blocks = re.findall(
            r'<a class="box type04"[^>]*>([^<]+)</a>(.*?)(?=<div class="orgz_depth01"|</div>\s*</div>\s*</div>)',
            org_html, re.DOTALL
        )
        for unit_name, body in unit_blocks:
            unit_name = unescape(unit_name).replace('&nbsp;', ' ').strip()
            for s in re.findall(r'ste=(\d+)', body):
                parent_chain.setdefault(s, []).append(unit_name)

    # 각 key-contacts*.html 파싱
    for f in sorted(RAW.glob('ko_intro_key-contacts*.html')):
        slug = f.stem
        meta_path = f.with_suffix('.meta.json')
        meta = json.loads(meta_path.read_text()) if meta_path.exists() else {}
        url = meta.get('url', '')
        m = re.search(r'ste=(\d+)', url)
        ste = m.group(1) if m else None
        dept_from_org = ste_to_dept.get(ste)

        html = f.read_text()
        # 표 추출: <tr><td>이름</td><td>부서</td><td>직급(직책)</td><td>담당업무</td>...</tr>
        # KIST 사이트는 모든 인물 row를 <tr class="" data-template=""> 로 마크하고 JS로 채운다.
        # 실제 데이터가 채워진 row는 class=""(빈 문자열)이며, JS가 채우지 못한 placeholder는 class="hide"로 남는다.
        # → class="hide"인 row만 무시하고 나머지(class="" 포함)는 모두 유효한 인물로 본다.
        rows_with_attrs = re.findall(r'<tr([^>]*)>(.*?)</tr>', html, re.DOTALL)
        rows = [body for attrs, body in rows_with_attrs if 'class="hide"' not in attrs]
        for row in rows:
            cells = re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>', row, re.DOTALL)
            if len(cells) < 4: continue
            clean = [strip_tags(c) for c in cells]
            name = clean[0]
            # skip header rows and obviously bad rows
            if not name or name == '이름' or len(name) > 6 or len(name) < 2: continue
            if not re.fullmatch(r'[가-힣]{2,4}', name): continue

            dept   = clean[1] if clean[1] else dept_from_org or '(부서 미상)'
            title  = clean[2]
            duties = mask(clean[3]) if len(clean) > 3 else ''

            # role 추출 (실장/단장/팀장/그룹장/소장)
            role = None
            rm = re.search(r'(소장|단장|실장|그룹장|팀장|센터장|본부장)', title)
            if rm: role = rm.group(1)

            # org_path
            parents = parent_chain.get(ste, [])
            org_path = ['KIST'] + parents + [dept] if dept != '(부서 미상)' else ['KIST'] + parents

            # 동명이인 분리: name + dept
            person_id = f"person-{slugify(name)}-{slugify(dept)}"
            if person_id in name_dept_to_id:
                continue  # 중복 페이지 동일 인물
            name_dept_to_id[person_id] = True

            raw_kws = [k.strip() for k in re.split(r'[,，;/]', duties) if k.strip() and len(k.strip()) < 50]
            evidence = mask(f"{name} | {dept} | {title} | {duties}")

            people.append({
                'id': person_id,
                'name': name,
                'title': re.sub(r'\(.*?\)', '', title).strip() or title,
                'title_raw': title,
                'role': role,
                'org_id': 'org-' + slugify(dept),
                'org_path': org_path,
                'research_keywords_raw': raw_kws,
                'research_keywords_normalized': [],  # filled later
                'source_url': url,
                'evidence_quote': evidence,
                'fetched_at': meta.get('fetched_at', ''),
            })

    return {
        'version': datetime.date.today().isoformat(),
        'last_built': datetime.datetime.now(datetime.UTC).isoformat(),
        'people': people,
    }


# === 3) 키워드 정규화 (thesaurus 적용) ===
def normalize_keywords(people):
    thesaurus = []
    thes_path = Path.home() / '.claude/skills/kist-finder/references/keyword-thesaurus.md'
    if thes_path.exists():
        # 단순 YAML 블록 파싱
        text = thes_path.read_text()
        blocks = re.findall(r'- canonical: (\S+)\s*\n\s*ko: \[([^\]]+)\]\s*\n\s*en: \[([^\]]+)\]\s*\n\s*aliases: \[([^\]]*)\]', text)
        for canonical, ko, en, aliases in blocks:
            forms = []
            for s in [ko, en, aliases]:
                for tok in s.split(','):
                    t = tok.strip().strip('"').strip("'")
                    if t: forms.append(t.lower())
            thesaurus.append((canonical.strip(), forms))

    def norm_one(raw):
        low = raw.lower().strip()
        for canonical, forms in thesaurus:
            for form in forms:
                if form and form in low:
                    return canonical
        # 폴백: kebab-case
        return re.sub(r'[\s/]+', '-', low)[:40] if low else None

    for p in people:
        norm = []
        for rk in p['research_keywords_raw']:
            n = norm_one(rk)
            if n and n not in norm: norm.append(n)
        p['research_keywords_normalized'] = norm
    return people


# === 4) 역색인 생성 ===
def build_index(people, org_tree):
    idx = {}

    def add(key, person_id=None, org_id=None):
        idx.setdefault(key, {'synonyms': [], 'people': [], 'orgs': []})
        if person_id and person_id not in idx[key]['people']:
            idx[key]['people'].append(person_id)
        if org_id and org_id not in idx[key]['orgs']:
            idx[key]['orgs'].append(org_id)

    for p in people:
        add(f"name:{p['name']}", person_id=p['id'])
        add(f"dept:{p['org_path'][-1]}", person_id=p['id'])
        for kw in p['research_keywords_normalized']:
            add(kw, person_id=p['id'])
        for raw in p['research_keywords_raw']:
            if 2 <= len(raw) <= 30:
                add(raw, person_id=p['id'])

    # 조직 트리 walk
    def walk_org(node):
        oid = node.get('id')
        name = node.get('name')
        if name: add(f"dept:{name}", org_id=oid)
        for c in node.get('children', []):
            walk_org(c)
    walk_org(org_tree['root'])

    return {
        'version': datetime.date.today().isoformat(),
        'last_built': datetime.datetime.now(datetime.UTC).isoformat(),
        'keywords': idx,
    }


# ─────────────────────────────────────────────────────────────────────
# Markdown 인덱스 생성 — find 모드가 grep/Read로 직접 검색하는 산출물
# ─────────────────────────────────────────────────────────────────────
INDEX = DATA / 'index'
LEAD_RANK = {'단장':1,'실장':1,'그룹장':1,'센터장':1,'본부장':1,'소장':2,'팀장':3,'책임연구원':4,'책임전문원':5,'선임연구원':6,'선임전문원':7}

def md_slugify(s):
    return re.sub(r'[^a-zA-Z0-9가-힣]+', '_', s or '').strip('_')[:60]

def build_markdown_index(people, idx, org_tree):
    INDEX.mkdir(parents=True, exist_ok=True)
    by_dept = {}
    for p in people:
        d = p['org_path'][-1] if p['org_path'] else '(미배정)'
        by_dept.setdefault(d, []).append(p)

    # 1) all-people.md
    lines = [
        '# KIST 인물 디렉터리 (전체)', '',
        f'> 자동 생성 — KIST 공식 사이트 공개 페이지 기준. 총 {len(people)}명.',
        f'> 한 줄 = 한 사람. `grep`으로 이름·부서·키워드 즉시 검색 가능.', '',
        '| 이름 | 직책 | 본부 | 부서 | 담당 업무·키워드 | 출처 ste |',
        '|------|------|------|------|----------------|----------|',
    ]
    for p in people:
        path = p['org_path']
        kw = ', '.join(p.get('research_keywords_raw', [])) or '(미기재)'
        kw = kw.replace('|', '/').replace('\n', ' ')
        ste = re.search(r'ste=(\d+)', p.get('source_url', ''))
        ste = ste.group(1) if ste else ''
        head_office = path[1] if len(path) >= 2 else ''
        dept = path[-1] if path else ''
        lines.append(f"| {p['name']} | {p.get('title_raw','') or p.get('title','')} | {head_office} | {dept} | {kw} | {ste} |")
    (INDEX / 'all-people.md').write_text('\n'.join(lines))

    # 2) by-dept/<dept>.md + _index.md
    (INDEX / 'by-dept').mkdir(exist_ok=True)
    dept_index = ['# 부서별 인물 색인', '', f'> {len(by_dept)}개 부서', '']
    def rank(p):
        title = p.get('title_raw', '') + (p.get('role') or '')
        for k, v in LEAD_RANK.items():
            if k in title: return v
        return 99
    for d, plist in sorted(by_dept.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        slug = md_slugify(d)
        if not slug: continue
        dept_index.append(f'- [{d}](by-dept/{slug}.md) — {len(plist)}명')
        dlines = [f'# {d}', '', f"**조직 경로**: {' > '.join(plist[0]['org_path'])}", f'**인원**: {len(plist)}명', '', '## 명단', '']
        for p in sorted(plist, key=rank):
            dlines += [
                f"### {p['name']} — {p.get('title_raw','')}",
                f"- 키워드: {', '.join(p.get('research_keywords_raw',[])) or '(미기재)'}",
                f"- 출처: {p.get('source_url','')}",
                f"- 근거: {p.get('evidence_quote','')}",
                '',
            ]
        (INDEX / f'by-dept/{slug}.md').write_text('\n'.join(dlines))
    (INDEX / 'by-dept/_index.md').write_text('\n'.join(dept_index))

    # 3) org-tree.md
    def walk(node, depth=0):
        ind = '  ' * depth
        yield f"{ind}- **{node.get('name','?')}**" + (f" _{node.get('type','')}_" if node.get('type') else '')
        for c in node.get('children', []): yield from walk(c, depth + 1)
    tlines = ['# KIST 조직 트리', '', f"> 자동 생성 — {datetime.datetime.now(datetime.UTC).isoformat()[:10]}", '']
    tlines.extend(walk(org_tree['root']))
    (INDEX / 'org-tree.md').write_text('\n'.join(tlines))

    # 4) keywords.md
    person_by_id = {p['id']: p for p in people}
    def k_sort(k):
        if k.startswith('name:'): return (0, k)
        if k.startswith('dept:'): return (1, k)
        return (2, k)
    klines = ['# 키워드 색인 (역색인)', '', f"> {len(idx['keywords'])} keys.", '']
    for k in sorted(idx['keywords'].keys(), key=k_sort):
        pids = idx['keywords'][k].get('people', [])
        if not pids: continue
        members = []
        for pid in pids[:15]:
            p = person_by_id.get(pid)
            if p:
                dept = p['org_path'][-1] if p['org_path'] else ''
                members.append(f'{p["name"]}({dept})')
        extra = f' …(총 {len(pids)}명)' if len(pids) > 15 else ''
        klines.append(f'- **`{k}`** → {", ".join(members)}{extra}')
    (INDEX / 'keywords.md').write_text('\n'.join(klines))

    # 5) _TOC.md
    toc = [
        '# KIST 지식베이스 목차', '',
        f"> 자동 생성. 인물 {len(people)}명, 부서 {len(by_dept)}개, 키워드 색인 {len(idx['keywords'])}개", '',
        '## 파일 안내', '',
        '- [`all-people.md`](all-people.md) — 전체 인물 단일 표 (grep용)',
        '- [`org-tree.md`](org-tree.md) — KIST 조직 트리',
        '- [`keywords.md`](keywords.md) — 키워드 역색인',
        '- [`by-dept/_index.md`](by-dept/_index.md) — 부서별 파일 색인',
        '- `by-dept/<부서>.md` — 부서별 인물 상세', '',
    ]
    (INDEX / '_TOC.md').write_text('\n'.join(toc))
    print(f'  → data/index/  ({len(by_dept)} dept files + 4 root files)')


def main():
    print('Parsing org tree...')
    org_tree = parse_org_tree()
    STRUCT.mkdir(parents=True, exist_ok=True)
    (STRUCT / 'org_tree.json').write_text(json.dumps(org_tree, ensure_ascii=False, indent=2))
    print(f"  → org_tree.json ({len(org_tree['root']['children'])} top-level units)")

    print('Parsing people directories...')
    pdoc = parse_people()
    pdoc['people'] = normalize_keywords(pdoc['people'])
    (STRUCT / 'people.json').write_text(json.dumps(pdoc, ensure_ascii=False, indent=2))
    print(f"  → people.json ({len(pdoc['people'])} people)")

    print('Building keyword index...')
    idx = build_index(pdoc['people'], org_tree)
    (STRUCT / 'keyword_index.json').write_text(json.dumps(idx, ensure_ascii=False, indent=2))
    print(f"  → keyword_index.json ({len(idx['keywords'])} keys)")

    print('Generating markdown index (data/index/*.md)...')
    build_markdown_index(pdoc['people'], idx, org_tree)

    # update crawl_log
    log_path = DATA / 'meta/crawl_log.json'
    log = json.loads(log_path.read_text()) if log_path.exists() else {'runs': []}
    log['last_index_built'] = datetime.datetime.now(datetime.UTC).isoformat()
    log['stats'] = {
        'top_level_units': len(org_tree['root']['children']),
        'people': len(pdoc['people']),
        'keyword_entries': len(idx['keywords']),
    }
    log_path.write_text(json.dumps(log, ensure_ascii=False, indent=2))
    print('Done.')


if __name__ == '__main__':
    main()
