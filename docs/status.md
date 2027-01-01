# Status

Updated 1 Jan 2027.

The site, the one-page resume, the GitHub profile README and `llms.txt` are all built from `data/` by `python -m scripts.build`.

| To change | Edit |
|---|---|
| Jobs, skills, education, summary | `data/resume.json` |
| The cards in the film: for each part its line, the proof, the details and the links | `data/layers.json` |
| Products: words, the layers they use, on the resume or not, and `url` for a public page. Without a `url` the card offers a demo by email | `data/projects.json` |
| Show or hide a product | `show` in `data/projects.json`. A hidden product leaves every page, and layers no longer name it |
| The 3D models | `art/plates/` (one file for each plate), `art/things.py` (robots, visors, plants, books, lamps), then `python -m art.export` (the command is at the top of the file) |
| What stands on screens, labels and paper in the models | `art/prints/<plate>.html`, then `node art/prints/shoot.cjs <plate>` and the export of that plate |
| Colours of the objects | the names at the top of `art/kit.py`; for each plate `LOOKS` in `art/plates/plates.py`; the light and the wall behind it in `film/src/plot.js` |
| Camera, moments and moves of the film | `film/src/plot.js` (what is seen when) and `film/src/acts/` (what moves), then `npm ci && npm run build` in `film/` |
| Layout and style | `templates/`, `assets/css/site.css`, `assets/css/resume.css` |

## How it goes live

```text
data + templates ──> scripts.build ──> pages ──> scripts.resume_pdf ──> PDF ──> GitHub Pages
```

A merge to `main` runs this. The PDF is made during that run and is not kept in git. The run stops if the resume no longer fits on one page.

## The scroll film

```text
art/plates/*.py ──> art.export ──> assets/film/*.bin          (about 620 parts with soft light; all files of the film: 4.2 MB)
art/prints/*.html ──> shoot.cjs ──> assets/film/*-prints.webp   (screens, labels, paper)
film/src/*.js ──> npm run build ──> assets/js/film.js           (three.js inside)
scroll ──> film/src/walk.js ──> place on the way ──> camera, objects, card
```

- The story: an idea lands on empty ground, six layers rise under it one after another, and the finished products stand on top. While a product is shown, the layers it uses light up.
- The film has 34 stops, listed in `film/src/plot.js`. The page scrolls as usual and the film follows it softly (`film/src/walk.js`). At every stop it holds until its card was on screen for a moment (`SEEN` and `KEEPS`, longer where there is text to read), also when a gesture is still running. A very small scroll is pulled back to the stop, and when the hand rests between two stops it glides on to the next one. Keys (`film/src/steps.js`), the buttons, Play and the small stack at the side go to the same stops.
- The first scroll starts it, also before the models have loaded: the place is kept, and the film plays up to it once they are here. What the opening shows loads first, then one plate after another.
- A small light bulb, the idea (`film/src/idea.js`), leads from stop to stop.
- Each card has a line, the proof, more details and links. A test checks that no part is without them.
- Without 3D, without JavaScript, or with reduced motion set, the page shows the same story, details and links as six panels.
- The camera follows one curve through all stops (`film/src/path.js`). It starts and ends softly and never jumps.
- Slow devices get fewer pixels first, then shadows that follow every third picture.
- `film.js` is kept in git, so the site build needs no Node.

## Pictures made by hand

`assets/film/start*.webp` (first view, README), `assets/img/stack/*.webp` (the six panels) and `assets/img/og-image.png` (link previews) come from the film: run `node film/pictures.cjs` after the models, the first view or the headline change.
