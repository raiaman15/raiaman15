# Personal Portfolio + Resume Generator — Design Spec

**Owner:** Aman Rai (`raiaman15`)
**Repo:** `github.com/raiaman15/raiaman15`
**Date:** 2026-05-23
**Status:** Approved (pending user review of this spec)

---

## 1. Purpose

Transform the existing `raiaman15/raiaman15` GitHub profile repository into a **personal portfolio + resume generator** that:

1. Serves recruiters, long-term visitors, and prospective clients equally well.
2. Doubles as a *demonstration* of UI/UX craft (the site itself proves the skill).
3. Is **100% static** and hosted on **GitHub Pages** (no backend, no third-party hosting).
4. Maintains the existing `README.md` as the GitHub profile "About me" card.

### Non-goals

- Server-rendered apps, databases, or any runtime backend.
- A CMS or admin UI (content edits happen in JSON files committed to git).
- Multiple resume variants in v1 (single resume page only; deferred).
- A blog engine in v1 (only static "Writing" listing pulling from `writing.json`).
- **Any mention, link, or visual reference to Infroid anywhere in user-facing output.**

---

## 2. Vision: "The Engineer's Notebook"

The portfolio presents Aman's career as a digital lab notebook — warm cream paper, ink headings, hand-drawn underlines, margin annotations in a handwriting font, and animated reveals timed to feel like a real notebook is being filled in front of the visitor.

This is a **concept** (not just a "style"), and the concept itself is the UI/UX signal: every design decision can be justified against the metaphor.

### Personality
- Researcher + builder. Not a designer-portfolio. Not a corporate site. A *practitioner's* notebook.
- Warm, confident, quiet. Personal without being twee.

### Anti-patterns we explicitly avoid
- Generic "minimal portfolio" with Inter everywhere and a single blue accent.
- Maximalist animation/parallax that hurts performance or accessibility.
- Caveat handwriting font used as body or headings (only as annotation accent).
- Anything that breaks ATS parsing on the resume page.

---

## 3. Design System

### 3.1 Typography (4 fonts, each with a clear semantic role)

| Font | Role | Usage |
|------|------|-------|
| **Instrument Serif** | Display / hero / section H1 | Editorial weight, warm |
| **Inter** | Body, UI, navigation | ATS-safe, neutral substrate |
| **JetBrains Mono** | Code, tags, dates, metadata | "I ship code" signal |
| **Caveat** | Handwritten margin annotations *only* | Underline scribbles, "← favorite project", signature |

Fallback: System serif / sans / mono. All fonts loaded from Google Fonts with `font-display: swap` and `preconnect`. Critical subset preloaded.

### 3.2 Color tokens — "Warm Notebook"

| Token | Light | Dark | Role |
|-------|-------|------|------|
| `--bg` | `#FAF7F0` | `#15110D` | Page background (paper) |
| `--fg` | `#1A1815` | `#F2EBE0` | Primary ink |
| `--ink-light` | `#6B6660` | `#9C958A` | Secondary text |
| `--accent` | `#D97757` | `#E58A6E` | Terracotta — primary accent |
| `--link` | `#2563EB` | `#7AA2F7` | Cobalt — links only |
| `--highlight` | `#FFF3A3` | `#5C4F1A` | Highlighter behind annotations |
| `--muted` | `#E8E2D5` | `#2A2620` | Dividers, subtle surfaces |
| `--border` | `#D8D0BE` | `#3A332B` | Card / section borders |
| `--destructive` | `#DC2626` | `#F87171` | Errors (rarely used) |

All foreground/background pairs verified to meet WCAG AA (4.5:1 for body, 3:1 for large text).

### 3.3 Spacing & rhythm
- 4/8 px scale: 4, 8, 12, 16, 24, 32, 48, 64, 96, 128.
- Vertical rhythm: 1.6 line-height body, 1.15 line-height headings.
- Container max-width: `min(1100px, 92vw)` on desktop.
- Sections: 96–128px vertical padding desktop, 48–64px mobile.

### 3.4 Motion language

| Pattern | Implementation | Notes |
|---------|---------------|-------|
| Section fade-up on scroll | IntersectionObserver + CSS class toggle | 600ms ease-out, 30ms stagger |
| Hand-drawn underline reveal | SVG `<path>` + `stroke-dashoffset` animation | 1.2s ease-in-out; triggers on enter viewport |
| Caveat annotation entrance | Fade + 2deg rotation jitter | 400ms; staggered |
| Hero name reveal | Stagger letters / word reveal | One orchestrated entrance; not looping |
| Project card hover | `transform: translateY(-3px)` + soft shadow | 250ms |
| Theme switch | CSS `transition: background-color 300ms, color 300ms` | |
| **Reduced motion** | `@media (prefers-reduced-motion: reduce)` strips all entrance animations; static reveals only | **Hard requirement** |

### 3.5 Effects
- Subtle paper grain (CSS `background-image` SVG noise, ~3% opacity) on `--bg`.
- Soft warm shadows: `box-shadow: 0 2px 4px rgba(26,24,21,0.05), 0 8px 24px rgba(26,24,21,0.06);`
- No glassmorphism, no neon glows, no gradients except the highlighter sweep.

---

## 4. Information Architecture

### 4.1 Portfolio (`index.html`) section order

1. **Hero** — Name (serif), role (mono), Caveat tagline, scroll cue.
2. **Now** — One sentence: "Currently building X at Y" (sourced from `resume.json`).
3. **Story** — 2–3 paragraphs: researcher + builder identity, what you care about.
4. **Work** — Vertical timeline of roles. Each entry: company, title, date, 2–3 bullets, optional Caveat margin note.
5. **Projects** — Polaroid/index-card grid (from `projects.json`). Hover reveals more.
6. **Writing** — Publications + articles list (from `writing.json`). Links out.
7. **Skills** — Grouped tag clouds (Languages, Frameworks, Data, Cloud, Practices).
8. **Contact** — Handwritten "let's talk" header, list of links (email, LinkedIn, GitHub, ResearchGate).

Single-page scroll with a thin sticky header (logo + nav + theme toggle + "Resume" link).

### 4.2 Resume page (`resume.html`)

Single column, ordered for ATS parsing:

1. Name + contact line (phone, email, location, LinkedIn, GitHub, ResearchGate)
2. **Summary** (3–4 lines)
3. **Skills** (grouped, flat list — ATS-friendly)
4. **Professional Experience** (reverse chronological)
5. **Consultation Experience**
6. **Freelance Experience** (without mentioning Infroid — see §7)
7. **Awards**
8. **Publications**
9. **Education**

On-screen: notebook aesthetic preserved (warm bg, serif headings, tasteful).
On print (`@media print`): strips background/colors/decorations → black text on white, 11pt body, 14pt section headers, 1cm margins, single column. ATS-safe.

### 4.3 GitHub profile `README.md`

Rewritten to match site tone:
- Short warm intro (2–3 lines, no emoji icons).
- "Now" line (current focus).
- 2–3 featured projects with one-line context.
- Stats widget (kept, theme aligned).
- Prominent link to portfolio.
- Drop the broken visitor-badge.

---

## 5. Repository Structure

```
raiaman15/
├── README.md                    # GitHub profile card
├── index.html                   # Portfolio (generated)
├── resume.html                  # Resume (generated)
├── 404.html                     # Custom 404 (notebook-styled)
├── llms.txt                     # AI agent discovery file
├── robots.txt
├── sitemap.xml                  # (generated)
│
├── data/
│   ├── resume.json              # SINGLE SOURCE OF TRUTH
│   ├── resume.schema.json       # JSON Schema for validation
│   ├── projects.json            # Project cards
│   └── writing.json             # Publications & articles
│
├── templates/
│   ├── base.html.jinja
│   ├── index.html.jinja
│   ├── resume.html.jinja
│   └── partials/                # hero, timeline-entry, card, tag, annotation
│
├── assets/
│   ├── css/
│   │   ├── tokens.css           # Design tokens (colors, type, motion vars)
│   │   ├── base.css             # Reset + typography
│   │   ├── components.css       # Cards, timeline, annotations, buttons
│   │   ├── motion.css           # Animations + reduced-motion fallback
│   │   └── print.css            # @media print rules for resume
│   ├── js/
│   │   ├── motion.js            # IntersectionObserver, scroll reveals
│   │   └── theme.js             # Light/dark toggle (respects prefers-color-scheme)
│   └── img/
│       ├── og-image.png         # Social preview
│       └── icons/               # SVG only (no PNG icons, no emoji)
│
├── scripts/
│   ├── build.py                 # Jinja2 render: data + templates → HTML
│   └── validate.py              # jsonschema validation
│
├── .github/
│   └── workflows/
│       ├── build-and-deploy.yml # Build → GitHub Pages on push to main
│       └── validate-pr.yml      # Run validate.py on PR
│
└── docs/
    └── superpowers/
        ├── specs/               # Design specs (this file)
        └── plans/               # Implementation plans
```

---

## 6. Technical Choices

| Concern | Choice | Rationale |
|---------|--------|-----------|
| Templating | **Python 3.11+ with Jinja2** | Aman's primary language; Jinja is mature, well-documented, ideal for static sites |
| Schema validation | **`jsonschema` (Python)** | Catches typos in `resume.json` before deploy |
| CSS | **Hand-written, custom properties, no framework** | Better print control, smaller bundle, stronger UX signal |
| JS | **Vanilla ES6+** for motion & theme | Minimal; consider GSAP only if a specific animation justifies the weight |
| Fonts | **Google Fonts** with `preconnect` + `font-display: swap` | Acceptable; can swap to self-hosted later |
| Hosting | **GitHub Pages** (Actions deployment, not branch-based) | Native; no CNAME needed in v1 |
| CI | **GitHub Actions** | Validate JSON on PR; build + deploy on push to `main` |
| Analytics | **None in v1** | Privacy-first; can add GoatCounter / Plausible later |

### Build script behavior (`scripts/build.py`)
1. Load `data/resume.json`, `data/projects.json`, `data/writing.json`.
2. Validate `resume.json` against `data/resume.schema.json`.
3. Render `index.html` from `templates/index.html.jinja`.
4. Render `resume.html` from `templates/resume.html.jinja`.
5. Generate `sitemap.xml`.
6. Output to repo root.

Build must be **idempotent** and **deterministic** (same input → byte-identical output, so diffs are meaningful).

---

## 7. Content Sourcing

Initial content seeded from:
- `/Users/amanrai/Documents/Resume/Aman Rai Resume.pdf` (provided)
- Public GitHub profile (`github.com/raiaman15`)
- ResearchGate publications (linked in resume)

**Content exclusions (hard rule):**
- **Infroid must not appear anywhere** — not in experience, freelance section, GitHub profile link references, projects, or any user-visible text or metadata. The resume PDF lists "Freelance Team Lead – Infroid" — this entry will be reframed without naming the organization (e.g., "Freelance Team Lead — NGO Web & Mobile App, India").
- Any link to `infroid.com`, `infroid.in`, or `github.com/infroid` is excluded.

---

## 8. Discoverability & Machine-Readability

### For search engines
- Semantic HTML5 elements (`<header>`, `<main>`, `<article>`, `<section>`, `<nav>`).
- `<title>`, `<meta description>`, OpenGraph & Twitter Card tags.
- `sitemap.xml` generated by build.
- Canonical URLs.

### For ATS bots
- Resume page: no text-as-image, no layout via tables, no critical content in pseudo-elements, standard section names (Summary / Experience / Education / Skills).

### For AI agents & LLM crawlers
- `data/resume.json` publicly fetchable.
- `llms.txt` at root listing primary URLs and pointing to `data/resume.json` for structured data.
- **JSON-LD `schema.org/Person`** embedded in both `index.html` and `resume.html` `<head>`, including `worksFor`, `alumniOf`, `award`, `knowsAbout`.

### For accessibility (WCAG 2.1 AA)
- Color contrast 4.5:1 body, 3:1 large text — verified.
- Visible focus rings on all interactive elements.
- Skip-to-main link.
- Heading hierarchy sequential (no skipped levels).
- `prefers-reduced-motion` respected (motion stripped, content remains).
- `prefers-color-scheme` respected (auto theme on first visit, then user-overridable).
- All images have meaningful `alt` text.
- Forms (if added later) have visible labels.

---

## 9. Performance Budget

| Metric | Target |
|--------|--------|
| Lighthouse Performance (mobile) | ≥ 95 |
| Lighthouse Accessibility | 100 |
| Lighthouse Best Practices | 100 |
| Lighthouse SEO | 100 |
| LCP | < 1.5s on 4G |
| CLS | < 0.05 |
| Total page weight (index.html) | < 200 KB (excluding fonts) |
| JS bundle | < 15 KB minified |

Achieved by: no framework, no images above-the-fold (text-driven hero), system-font fallback during font swap, font subsetting, lazy-loaded section images, no analytics scripts.

---

## 10. Out of Scope (v1)

- Multiple resume variants by audience (deferred; data shape already supports tagging if we add it later).
- A blog engine (only static "Writing" list).
- Custom domain (CNAME) — defer; `raiaman15.github.io` is fine for v1.
- Auto-built PDF via GitHub Actions — defer; `window.print()` covers it.
- Internationalization (English only).
- Comments / interactivity beyond theme + scroll reveals.

---

## 11. Decision Log

| # | Decision | Rationale |
|---|----------|-----------|
| 1 | Static, no SSG framework | Smallest dependency surface, full control, longevity |
| 2 | Python + Jinja2 build script | Aman's primary language; templating without framework lock-in |
| 3 | Vanilla CSS, no Tailwind | Better print control, smaller bundle, stronger UX signal |
| 4 | 4-font system (Instrument Serif / Inter / JetBrains Mono / Caveat) | Each has a semantic role; demonstrates typographic discipline |
| 5 | Caveat used *only* as margin annotation | Avoids "kindergarten" feel while honoring user's request |
| 6 | Single-page portfolio + separate `resume.html` | Reduces friction for recruiters; print-stylesheet is cleaner |
| 7 | No Infroid mention anywhere | User requirement |
| 8 | JSON-LD `schema.org/Person` + `llms.txt` | LLM/agent discoverability is a core requirement |
| 9 | "Engineer's Notebook" concept | Demonstrates UI/UX taste; differentiated from generic portfolios |
| 10 | `prefers-reduced-motion` is a hard requirement | Accessibility + showcases attention to detail |

---

## 12. Success Criteria

- ✅ Site loads at `raiaman15.github.io` and passes the §9 performance budget.
- ✅ `resume.html` prints cleanly to a single-column A4/Letter PDF parseable by common ATS systems (manual test with one resume parser).
- ✅ All Lighthouse scores hit targets.
- ✅ No Infroid references anywhere in the built output (automated check in CI).
- ✅ Editing `data/resume.json`, pushing to `main`, results in deployed site within ~2 minutes.
- ✅ A recruiter, a client, and a peer engineer each say "this looks good" (subjective but real).

---

## 13. Open Questions for Implementation Phase

- Exact wording for the "Story" section narrative (will draft from resume summary).
- Which 4–6 projects to feature on the Projects grid (curate from GitHub + freelance).
- Light or dark as the default theme (lean: respect `prefers-color-scheme`, default light).
- Whether to add GSAP for the hero entrance or keep vanilla (decide during build).
