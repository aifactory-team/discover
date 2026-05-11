# CSS-Verified Corrections (post-T9 refinement)

> **Source**: `_workspace/01_raw/css/` (downloaded by T3 — sub.css, main.css, main-renew.css, cms-common.css, board.css)
> **Date**: 2026-05-12
> **Status**: T8 + T9 + sub-page extension already complete and `components_ready` already sent. This file lists **authoritative corrections** from external CSS that supersede any estimated values in the component .md files. The skill author should treat this as ground truth for the affected components.

## Selected file references

| Selector pattern | CSS file | Line |
|------------------|----------|------|
| `.location` breadcrumb | `cms-common.css` | 421-433 |
| `.sub_tit`, `.tab_select` | `sub.css` | 5 |
| `.tab_wrap` sub-nav | `cms-common.css` | 270-281 |
| `.b-paging01.type01` | `board.css` | 607-617 |
| `.table_basic` th/td | `cms-common.css` | 219-231 |
| `.notice_wrap .tab_button-list` | `main-renew.css` | 372-403 |
| `.notice_slide li` card | `main-renew.css` | 458-628 |
| `.hash_tag a` chip | `main-renew.css` | 148-188 |
| `.control_wrap` slider arrows | `main-renew.css` | 426-457 |
| `.search_btn` icon button | `main-renew.css` | 138-147 |

---

## 1) Breadcrumb (`.location`) — MAJOR CORRECTION

**Was assumed**: white bar with gray text + sub-page header divider.
**Reality**: **dark `#454444` bar**, height 60px, position `absolute; top:156px` (overlaps below sticky header). Text is `rgba(255,255,255,0.6)` semitransparent white; current depth (`:last-child`) is solid white.

```css
.container .location { background-color: #454444; }
.location { position: absolute; top: 156px; left: 0; width: 100%; height: 60px; }
.location .home { width: 60px; height: 100%; border-left: 1px solid #737272; }
.location .depth { position: relative; border-left: 1px solid #737272; }
.location .depth:last-child { border-right: 1px solid #737272; }
.location .depth a {
  display: flex; align-items: center;
  width: 100%; height: 100%;
  padding: 0px 150px 0 30px;
  color: rgba(255, 255, 255, 0.6);
  font-weight: 400;
  background: url('.../icon_clampDown_off.png') no-repeat 90% center;
}
.location .depth:last-child > a {
  color: #fff;
  background: url('.../icon_clampDown_on.png') no-repeat 90% center;
}
.location .depth.active > a {
  background: url('.../icon_clampUp.png') no-repeat 90% center;
}
.location .depth ul {
  display: none; position: absolute; top: 60px; left: 0;
  width: 101%; padding: 0; margin-left: -1px;
  background-color: #fff;
  border: 1px solid #d2d2d2; border-top: none; border-bottom: none;
  z-index: 100;
}
.location .depth ul li { height: 60px; border-bottom: 1px solid #d2d2d2; }
.location .depth ul a { width: 100%; height: 100%; padding: 0 0 0 20px; color: #000; }
```

**Token mapping fix for breadcrumb.md**:
- bar bg: `#454444` → propose new token `--kist-ink-bar` or use raw with comment
- divider lines on bar: `#737272`
- depth dropdown panel bg: `var(--kist-surface)`, border `#d2d2d2` (close to `var(--kist-divider)`)

---

## 2) Sub Nav (`.tab_wrap a`) — MAJOR CORRECTION

**Was assumed**: outline rounded-pill style.
**Reality**: **filled gray rectangle (square), height 65px, font 18px**, active = white bg + 2px brand border + 5px/7px/20px shadow. Color uses `#e03c16` (a 3rd brand-red variant — slightly different from `#E03710` and `#d84725`).

```css
#content .tab_wrap > button {
  width: 100%; height: 60px; margin: 0 auto; padding: 0 10%;
  color: #000; font-size: 1.1rem; font-weight: 400;
  border: 1px solid #ddd; text-align: left;
  background: #f5f5f5 url('.../icon_clampDown.png') no-repeat 95% center;
}
.tab_wrap a, .tab_list li a {
  position: relative;
  display: flex; align-items: center; justify-content: center;
  width: 100%; height: 65px;
  font-size: 18px; color: #555;
  background-color: #f5f5f5;
}
.tab_wrap a + a, .tab_list li + li { margin-left: 1px; }
.tab_wrap a.on, .tab_list a.on {
  font-size: 20px; font-weight: 500;
  color: #e03c16;
  border: 2px solid #e03c16;
  background-color: #fff;
}
.tab_wrap a.on:before {
  position: absolute; top: 0; left: 0;
  width: 100%; height: 100%; z-index: 1;
  box-shadow: 5px 7px 20px rgba(0, 0, 0, 0.15);
  font-weight: 600; content: "";
}
.tab_wrap.tab2 a { flex: 49.9%; }
.tab_wrap.tab3 a { flex: 33.2%; }
.tab_wrap.tab4 a, .tab_list.tab_list4 li, .tab_wrap.tab8 a { flex: 24.9%; }
.tab_wrap.tab5 a, .tab_wrap.tab10 a, .tab_list.tab_list5 li { flex: 19.9%; }
```

**Notes**:
- `#e03c16` is a 3rd brand-red variant. Token `--kist-brand-primary` (`#E03710`) is close enough for skill use — propose using brand-primary; visual QA can decide.
- Item width is **stretched flex** equal-share (`24.9%`, `19.9%`, etc.) NOT centered. The hero-style alignment in screenshot is from flex distribution.
- Active state uses 2px border on a previously border-less item — slight layout shift expected (CSS author's bug, not ours to "fix").
- Inactive item bg `#f5f5f5` (very light gray) — not white. Propose new token `--kist-bg-soft` or use `var(--kist-divider)` softer alternative.

---

## 3) Page Title (`.sub_tit`) — EXACT VALUES

```css
.sub_tit, .tab_select {
  padding-top: 60px;
  margin-bottom: 50px;
  font-size: 44px;
  font-weight: 700;
  color: #000;
  text-align: center;
}
@media (max-width: 768px) {
  .sub_tit, .tab_select { font-size: 2rem; }
}
```

Maps to: `var(--kist-fw-bold)`, `var(--kist-ink)`, `padding-top: 60px` (close to `--kist-space-7 × 2.4`), `margin-bottom: 50px` (~`--kist-space-12 + 2`). Could add `--kist-space-15: 60px` and `--kist-space-13: 50px` to tokens, or accept raw px for now.

---

## 4) Pagination (`.b-paging01.type01`) — EXACT VALUES

```css
.b-paging01.type01 .b-paging-wrap ul {
  display: flex; justify-content: center; align-items: center;
  padding: 50px 0 0; width: 100%; text-align: center;
}
.b-paging01.type01 .b-paging-wrap ul li {
  margin: 0 -1px 0 0;
  width: 43px; height: 45px;
  border: 1px solid #dddddd;
}
.b-paging01.type01 .b-paging-wrap ul li a {
  display: flex; justify-content: center; align-items: center;
  position: relative; height: 100%;
  font-weight: 300; font-size: 14px; color: #000;
}
.b-paging01.type01 .b-paging-wrap ul li.first { border-radius: 3px 0 0 3px; }
.b-paging01.type01 .b-paging-wrap ul li.last  { border-radius: 0 3px 3px 0; }
.b-paging01.type01 .b-paging-wrap ul li.first a { background: url('.../icon_clampFirst.png') no-repeat center; }
.b-paging01.type01 .b-paging-wrap ul li.prev a  { background: url('.../icon_clampPrev.png')  no-repeat center; }
.b-paging01.type01 .b-paging-wrap ul li.next a  { background: url('.../icon_clampNext.png')  no-repeat center; }
.b-paging01.type01 .b-paging-wrap ul li.last a  { background: url('.../icon_clampLast.png')  no-repeat center; }
.b-paging01.type01 .b-paging-wrap ul li a.active {
  border: none;
  background: #e03710;
  color: #fff;
}
```

Confirms: page numbers are 43×45 square (1px overlap on margin), border `#dddddd` (close to `--kist-divider #C8C8C8` — propose using `--kist-divider`), font 14px weight 300, active **bg = `#e03710` = `var(--kist-brand-primary)`**. First/last have small 3px radius only on outer corners.

---

## 5) Table (`.table_basic`) — EXACT VALUES

```css
.table_basic th, .board_list th, .board_list_4 th {
  padding: 23px 0;
  background-color: #f7f6f6;
  border: 1px solid #dcdcdc;
  font-size: 18px;
  vertical-align: middle;
}
.table_basic th.th2 { background-color: #fbfafa; font-weight: 500; }
.table_basic td, .board_list td, .board_list_4 td {
  padding: 23px;
  border: 1px solid #dcdcdc;
  font-size: 18px;
  vertical-align: middle;
  line-height: 1.5em;
  text-align: center;
}
.table_basic td:first-child { border-left: none; }
.table_basic tr th:first-child { border-left: none; }
.table_basic tr th:last-child, .table_basic tr th[scope="col"]:last-child { border-right: none; }
.table_basic tr td:last-child { border-right: none; }
.table_basic .head th[scope="row"] { border-right: 1px solid #8a8a8a; }
```

Special variants:
- `.table_basic.notice { border-top: 2px solid #e03710 }` (notice table has a thick brand-primary top border)
- `.table_basic.people td[colspan="5"] + td { background: #e03710; color: #fff }`
- `.table_basic .flag.active { background: #e03710 }`, `.flag.end { background: #555555 }`

---

## 6) Main Tab (`.notice_wrap .tab_button-list`) — CORRECTION

**Was assumed**: active red underline.
**Reality**: active uses `var(--k_color1)` = **`#2A82D5` blue** for color + underline (NOT red). `font-family: 'KIMM_Bold' 22px`. Underline animates via `::after` width 0 → 100%.

```css
.notice_wrap .tab_button-list {
  display: flex; justify-content: center; gap: 50px;
}
.notice_wrap .tab_button-list li button {
  font-family: 'KIMM_Bold'; font-size: 22px;
  position: relative; padding-bottom: 9px;
  color: #000;
}
.notice_wrap .tab_button-list li button::after {
  content: ''; position: absolute; bottom: 0px;
  width: 0; height: 2px;
  background: var(--k_color1);
  left: 50%; transform: translateX(-50%);
  transition: all 0.3s;
}
.notice_wrap .tab_button-list li.on button { color: var(--k_color1); }
.notice_wrap .tab_button-list li.on button::after { width: 100%; }
```

→ Token: active color and underline = `var(--kist-ui-blue)` / `var(--kist-link)`, NOT `var(--kist-brand-primary)`. tab.md needs this correction.

---

## 7) Notice Card (`.notice_slide li`) — EXACT VALUES

```css
.notice_slide li { box-shadow: 2px 2px 14px -4px rgba(0, 0, 0, 0.2); }
.notice_slide li a {
  display: block; width: 100%; height: 100%;
  background: #fff; padding: 20px 28px 25px;
  border: 1px solid #d3d3d3;
  position: relative;
}
.notice_slide li a::before,
.notice_slide li a::after {
  content: ""; position: absolute;
  width: 100%; height: 100%;
  visibility: hidden;
}
.notice_slide li a::before {
  top: -3px; right: 0;
  border-top: 2px solid var(--k_color2);
  border-left: 2px solid var(--k_color2);
}
.notice_slide li a::after {
  bottom: 0; left: 0;
  border-bottom: 2px solid var(--k_color2);
  border-right: 2px solid var(--k_color2);
}
.notice_slide li a:hover:before,
.notice_slide li a:hover:after {
  visibility: visible;
  width: 100%; height: 100%;
  opacity: 1;
}
.notice_slide li .category {
  font-size: 20px;
  color: var(--k_color2);
  margin-bottom: 20px;
}
.notice_slide li .category::after {
  display: block; content: '';
  width: 100%; height: 1px;
  background: var(--k_color2);
  margin-top: 15px;
}
.notice_slide li .title {
  font-size: 20px; line-height: 28px;
  -webkit-line-clamp: 2; min-height: 56px;
  margin-bottom: 15px;
}
.notice_slide li .sub_con {
  font-size: 16px; line-height: 25px; font-weight: 300;
  color: #626262;
  -webkit-line-clamp: 3; min-height: 75px;
  margin-bottom: 40px;
}
.notice_slide li .date {
  font-size: 16px; color: #626262;
}
```

Corrections to card.md News variant:
- card has actual `box-shadow: 2px 2px 14px -4px rgba(0,0,0,0.2)` (NOT flat — earlier assumption that KIST is universally flat was too strong; cards have a soft shadow). Close to `var(--kist-shadow-md)` but slightly different.
- border `1px solid #d3d3d3` (close to `--kist-divider`)
- category color is `--k_color2` = **`#d84725`** (`var(--kist-ui-accent)`) NOT brand-primary (`#E03710`). **This is a meaningful distinction** — notice card uses the UI accent red, not the wordmark red.
- Title font-size 20px (not ~24 estimate), 2-line clamp `min-height: 56px`
- Sub-con color `#626262` (close to `--kist-warm-gray #727069`)
- Hover reveals diagonal 2px corner frames (var(--k_color2)) via `::before/::after`

---

## 8) Hash Tag (Hero chip) — NEW EXACT DEFINITION

```css
.hash_tag {
  display: flex; flex-wrap: wrap;
  margin-top: 18px; gap: 5px 10px;
}
.hash_tag a {
  display: inline-block;
  border: 1px solid #fff;
  border-radius: 5px;
  color: #fff;
  font-weight: 300; font-size: 16px;
  padding: 6px 10px 4px;
  position: relative; overflow: hidden;
}
.hash_tag a span::before { content: '#'; }
.hash_tag a::after {
  content: ''; position: absolute;
  width: 100%; height: 0;
  bottom: 0; left: 0;
  background: #fff;
  transition: all 0.3s;
}
.hash_tag a:hover:after { height: 100%; }
.hash_tag a:hover span { color: #000; }
```

Maps to: outline chip with `#fff` border + text on dark hero bg, `border-radius: 5px`, `#` prefix via pseudo-element, hover fills white. → Hero md "hashtag" section should be elevated to a proper chip variant.

---

## 9) Control button (slider arrows + more_link)

```css
.control_wrap :is(button, a) {
  display: block; width: 45px; height: 45px;
  background-position: center; background-repeat: no-repeat;
  border: 1px solid #bcbcbc;
  border-radius: 50%;
  transition: all 0.3s;
}
.control_wrap :is(button, a):hover {
  border-color: var(--k_color2);
  background-color: var(--k_color2);
  color: #fff;
}
```

→ Slider prev/next/more_link arrows are **45px circular**, default `1px solid #bcbcbc`, hover fills with `var(--k_color2)` (`#d84725`).

→ Card.md and button.md `--icon` variant should mention this 45 circular pattern as a variant.

---

## 10) Search button (hero) — EXACT

```css
.main_contents_wrap .search_wrap .input .search_btn {
  position: absolute; top: 50%; right: 30px;
  transform: translateY(-50%);
}
.main_contents_wrap .search_wrap .input .search_btn .fa-search {
  font-size: 30px;
  color: var(--k_color2);
}
```

→ Hero search icon: 30px, `var(--k_color2)` = `var(--kist-ui-accent)` red.

---

## Summary: Token additions/refinements suggested

Things from CSS that **don't quite map** to current tokens:

| Raw value | Where seen | Suggestion |
|-----------|------------|------------|
| `#454444` | breadcrumb bar bg | new `--kist-ink-bar` (dark surface for breadcrumb/sticky bars) |
| `#737272` | breadcrumb separators | could alias as `--kist-divider-on-dark` |
| `#f5f5f5` | sub-nav inactive bg, button bg | new `--kist-bg-soft` |
| `#f7f6f6` | table th bg | new `--kist-bg-table-head` or alias `--kist-bg-soft` |
| `#fbfafa` | table th2 bg | `--kist-bg-softer` (almost white) |
| `#d2d2d2` | breadcrumb dropdown border | close to `--kist-divider #C8C8C8` — accept |
| `#d3d3d3` | notice card border | close to `--kist-divider` — accept |
| `#dcdcdc` | table border | close to `--kist-divider` — accept |
| `#dddddd` | pagination border | close to `--kist-divider` — accept |
| `#bcbcbc` | control button border | new `--kist-divider-stronger` or accept divider |
| `#626262` | notice sub_con / date color | close to `--kist-warm-gray #727069` — accept |
| `#555` | sub-nav text inactive | new `--kist-ink-muted` or accept `--kist-warm-gray` |
| `#e03c16` | sub-nav active text/border | accept `--kist-brand-primary` (≈ same red, 1 hex digit off) |
| 2px2px14px shadow on notice card | card box-shadow | new `--kist-shadow-card: 2px 2px 14px -4px rgba(0,0,0,0.2)` or accept `--kist-shadow-md` |
| 5px/7px/20px shadow on tab active | active tab shadow | new `--kist-shadow-tab-active` or close to `--kist-shadow-lg` |

> **Recommendation for skill author**: For the public design guide, prefer using existing tokens (`var(--kist-divider)`, `var(--kist-warm-gray)`, `var(--kist-brand-primary)`, `var(--kist-ui-accent)`) and accept minor delta (1-2 hex digits) rather than minting many one-off tokens. The exception: **add `--kist-bg-soft: #f5f5f5`** because the gray softer-than-divider tone is used in multiple components (sub-nav, table, button).

## Files to update (skill author discretion)

| File | Change |
|------|--------|
| breadcrumb.md | Replace "white bar" description with **dark `#454444` bar**, white semi-transparent text, 60px height, position absolute top 156px |
| sub_nav.md | Replace "outline pill" with **filled gray rectangle, active = white + 2px red border + shadow**. Equal-share flex (24.9%, 19.9% etc.), not centered narrow pill. |
| page_title.md | Confirm: `padding-top:60px; margin-bottom:50px; font-size:44px; font-weight:700` — use `--kist-fw-bold`, `--kist-ink`, raw px or new spacing tokens |
| pagination.md | 43×45 square cells (not rounded), font 14px weight 300, active bg `var(--kist-brand-primary)` |
| table.md | Confirmed values: `th padding:23px 0; bg:#f7f6f6; border:1px solid #dcdcdc; font-size:18px`. `.notice` variant has `border-top:2px solid var(--kist-brand-primary)` |
| tab.md (main page notice tab) | **Active uses BLUE `var(--kist-ui-blue)` underline, NOT red**. Font `KIMM_Bold 22px`, underline 2px animated via `::after` |
| card.md (News variant) | Card has `box-shadow: 2px 2px 14px -4px rgba(0,0,0,0.2)`, border `1px solid #d3d3d3`. Category color is `var(--kist-ui-accent)` NOT `var(--kist-brand-primary)`. Title 20px line-clamp 2. Hover reveals diagonal 2px corner frames in ui-accent. |
| hero.md (hash_tag) | Confirm hashtag style: white border + text on dark hero, `border-radius: 5px`, `#` prefix via pseudo-element, hover fills white |
| button.md | Add circular control button variant (45px round, `1px solid #bcbcbc`, hover fills `var(--kist-ui-accent)`) |
