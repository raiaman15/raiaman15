# Status

Updated 31 Dec 2026.

The site, the one-page resume, the GitHub profile README and `llms.txt` are all built from `data/` by `python -m scripts.build`.

| To change | Edit |
|---|---|
| Jobs, skills, education, summary | `data/resume.json` |
| The cards in the film: for each part its line, the proof, the details and the links | `data/layers.json` |
| Products: words, the layers they use, on the resume or not, and `url` for a public page. Without a `url` the card offers a demo by email | `data/projects.json` |
| Show or hide a product | `show` in `data/projects.json`. A hidden product leaves every page, and layers no longer name it |
| The 3D models | `art/plates/` (one file for each plate), `art/things.py` (plants, books, lamps), `art/person.py`, then `python -m art.export` (the command is at the top of the file) |
| What stands on screens, labels and paper in the models | `art/prints/<plate>.html`, then `node art/prints/shoot.cjs <plate>` and the export of that plate |
| Wood, stone, cloth and metal | `art/surfaces.py` |
| Camera, moments and moves of the film | `film/src/plot.js` (what is seen when) and `film/src/acts/` (what moves), then `npm ci && npm run build` in `film/` |
| Layout and style | `templates/`, `assets/css/site.css`, `assets/css/resume.css` |

## How it goes live

```text
data + templates ──> scripts.build ──> pages ──> scripts.resume_pdf ──> PDF ──> GitHub Pages
```

A merge to `main` runs this. The PDF is made during that run and is not kept in git. The run stops if the resume no longer fits on one page.

## The scroll film

```text
art/plates/*.py ──> art.export ──> assets/film/*.bin          (about 600 parts with soft light; all files of the film: 4.5 MB)
art/prints/*.html ──> shoot.cjs ──> assets/film/*-prints.webp   (screens, labels, paper)
art/surfaces.py ──> assets/film/surfaces.webp                   (wood, linen, marble, slate, terrazzo, metal, leather)
film/src/*.js ──> npm run build ──> assets/js/film.js           (three.js inside)
one flick ──> the next stop ──> camera, objects, card
```

- The story: an idea lands on empty ground, six layers rise under it one after another, and the finished products stand on top. While a product is shown, the layers it uses light up.
- The film has 34 stops, listed in `film/src/plot.js`. One flick of the wheel, one swipe or one key goes to the next one (`film/src/steps.js`), and the object stays pinned there with its card. After the last stop the page scrolls on as usual. The buttons and Play do the same, and the small stack at the side jumps to a layer.
- Each card has a line, the proof, more details and links. A test checks that no part is without them.
- Without 3D, without JavaScript, or with reduced motion set, the page shows the same story, details and links as six panels.
- The camera follows one curve through all stops (`film/src/path.js`). It starts and ends softly and never jumps.
- Slow devices get fewer pixels first, then shadows that follow every third picture.
- `film.js` is kept in git, so the site build needs no Node.

## Pictures made by hand

`assets/film/start*.webp` (first view, README), `assets/img/stack/*.webp` (the six panels) and `assets/img/og-image.png` (link previews) come from the film: run `node film/pictures.cjs` after the models, the first view or the headline change.
