# Status

Updated 31 Dec 2026.

The site, the one-page resume, the GitHub profile README and `llms.txt` are all built from `data/` by `python -m scripts.build`.

| To change | Edit |
|---|---|
| Jobs, skills, education, summary | `data/resume.json` |
| What each layer proves, and its colours | `data/layers.json` |
| Products on the resume, earlier projects in the README | `data/projects.json` |
| The words in the film, the projects on each layer, what one person can do | `beats`, `work`, `mine` and `ending` in `data/layers.json` |
| The 3D models | `art/stack.py`, then `python -m art.export` (commands are at the top of both files) |
| Camera, moments and moves of the film | `film/src/plot.js` (what is seen when) and `film/src/acts.js` (what moves), then `npm ci && npm run build` in `film/` |
| Layout and style | `templates/`, `assets/css/site.css`, `assets/css/resume.css` |

## How it goes live

```text
data + templates ──> scripts.build ──> pages ──> scripts.resume_pdf ──> PDF ──> GitHub Pages
```

A merge to `main` runs this. The PDF is made during that run and is not kept in git. The run stops if the resume no longer fits on one page.

## The scroll film

```text
art/stack.py ──> art.export ──> assets/film/*.bin   (about 300 parts with soft light, 1.1 MB)
film/src/*.js ──> npm run build ──> assets/js/film.js (three.js inside, 151 kB zipped)
scroll position ──> moment in the film ──> camera, parts, words, project names
```

- Scrolling moves the film. The Play button scrolls by itself until someone touches the page.
- Without 3D, without JavaScript, or with reduced motion set, the page shows the same story as five panels.
- Slow devices get fewer pixels first, then shadows that follow every third picture.
- `film.js` is kept in git, so the site build needs no Node.

## Pictures made by hand

`assets/film/start*.webp` (first view) and `assets/img/og-image.png` (link previews) come from the film: run `node film/pictures.cjs` after the first view or the headline changes. `assets/img/stack.webp` (README), `assets/img/stack/*.webp` (the five panels) and the icons are made with `art/stack.py`.
