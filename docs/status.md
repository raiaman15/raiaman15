# Status

Updated 31 Dec 2026.

The site, the one-page resume, the GitHub profile README and `llms.txt` are all built from `data/` by `python -m scripts.build`.

| To change | Edit |
|---|---|
| Jobs, skills, education, summary | `data/resume.json` |
| What each layer proves, and its colours | `data/layers.json` |
| Products on the resume, earlier projects in the README | `data/projects.json` |
| The 3D picture | `art/stack.py`, then render it again (the command is at the top of that file) |
| Layout and style | `templates/`, `assets/css/site.css`, `assets/css/resume.css` |

## How it goes live

```text
data + templates ──> scripts.build ──> pages ──> scripts.resume_pdf ──> PDF ──> GitHub Pages
```

A merge to `main` runs this. The PDF is made during that run and is not kept in git. The run stops if the resume no longer fits on one page.

## Pictures made by hand

`assets/img/stack.webp` (README), `og-image.png` (link previews) and the icons are pictures of the finished page. Remake them if the headline or the 3D picture changes.
