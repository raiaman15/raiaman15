# Status

Updated 31 Dec 2026.

The site, the one-page resume, the GitHub profile README and `llms.txt` are all built from `data/` by `python -m scripts.build`.

| To change | Edit |
|---|---|
| Jobs, skills, education, summary | `data/resume.json` |
| The words in the film: each layer, its parts and the proof under each part | `data/layers.json` |
| Products: words, the layers they use, on the resume or not | `data/projects.json` |
| Show or hide a product | `show` in `data/projects.json`. A hidden product leaves every page, and layers no longer name it |
| The 3D models | `art/plates/` (one file for each plate), then `python -m art.export` (the command is at the top of the file) |
| Camera, moments and moves of the film | `film/src/plot.js` (what is seen when) and `film/src/acts/` (what moves), then `npm ci && npm run build` in `film/` |
| Layout and style | `templates/`, `assets/css/site.css`, `assets/css/resume.css` |

## How it goes live

```text
data + templates ──> scripts.build ──> pages ──> scripts.resume_pdf ──> PDF ──> GitHub Pages
```

A merge to `main` runs this. The PDF is made during that run and is not kept in git. The run stops if the resume no longer fits on one page.

## The scroll film

```text
art/plates/*.py ──> art.export ──> assets/film/*.bin   (about 600 parts with soft light, 1.7 MB)
film/src/*.js ──> npm run build ──> assets/js/film.js   (three.js inside, 154 kB zipped)
scroll position ──> moment in the film ──> camera, parts, words, products
```

- The story: an idea lands on empty ground, six layers rise under it one after another, and the finished products stand on top. While a product is shown, the layers it uses light up.
- Scrolling moves the film. The Play button scrolls by itself until someone touches the page.
- Without 3D, without JavaScript, or with reduced motion set, the page shows the same story as six panels.
- The camera follows one curve. `film/src/path.js` shares the scroll out so that the picture never stops or jumps: its fastest moment is 1.6 times the average.
- Slow devices get fewer pixels first, then shadows that follow every third picture.
- `film.js` is kept in git, so the site build needs no Node.

## Pictures made by hand

`assets/film/start*.webp` (first view, README), `assets/img/stack/*.webp` (the six panels) and `assets/img/og-image.png` (link previews) come from the film: run `node film/pictures.cjs` after the models, the first view or the headline change. `art/stack.py` renders quick pictures of a plate while you model it.
