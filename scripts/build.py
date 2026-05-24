"""Render static site from JSON data + Jinja2 templates.

Also bundles + minifies CSS into a single asset and minifies each JS
file individually, so the live site serves one .min.css + small .min.js
files (templates reference the minified paths).
"""
from __future__ import annotations
import json
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import rcssmin
import rjsmin
from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape

from scripts.validate import validate_resume

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "templates"
DATA = ROOT / "data"
ASSETS = ROOT / "assets"

SITE_URL = "https://raiaman15.github.io"

# CSS bundle ORDER matters (cascade): tokens → base → components → motion → print
# resume-3d is conditionally loaded only on resume.html so it stays separate.
CSS_BUNDLE_ORDER = [
    "tokens.css",
    "base.css",
    "components.css",
    "motion.css",
    "print.css",
]
JS_FILES = ["theme.js", "portfolio-v2.js", "resume-3d.js"]


@dataclass
class BuildOutput:
    written: list[Path] = field(default_factory=list)


def _load_json(name: str) -> dict[str, Any]:
    return json.loads((DATA / name).read_text())


def _env() -> Environment:
    return Environment(
        loader=FileSystemLoader(str(TEMPLATES)),
        autoescape=select_autoescape(["html", "xml"]),
        undefined=StrictUndefined,
        trim_blocks=True,
        lstrip_blocks=True,
    )


def _render(env: Environment, template: str, context: dict[str, Any]) -> str:
    return env.get_template(template).render(**context)


def _write(output_dir: Path, name: str, content: str, out: BuildOutput) -> None:
    path = output_dir / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    out.written.append(path)


def _build_sitemap(pages: list[str]) -> str:
    today = datetime.now(timezone.utc).date().isoformat()
    urls = "\n".join(
        f"  <url><loc>{SITE_URL}/{p}</loc><lastmod>{today}</lastmod></url>"
        for p in pages
    )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{urls}\n"
        "</urlset>\n"
    )


def _minify_assets(output_dir: Path, out: BuildOutput) -> None:
    """Bundle CSS in cascade order → portfolio.min.css.
    Minify each JS file individually → *.min.js.
    Also minify resume-3d.css separately (conditionally loaded on resume).
    Writes into <output_dir>/assets/css/ and <output_dir>/assets/js/.
    """
    css_dir = output_dir / "assets" / "css"
    js_dir = output_dir / "assets" / "js"
    css_dir.mkdir(parents=True, exist_ok=True)
    js_dir.mkdir(parents=True, exist_ok=True)

    # Bundle: concatenate in declared cascade order, then minify the result
    src_css = ASSETS / "css"
    bundle_parts = []
    for name in CSS_BUNDLE_ORDER:
        text = (src_css / name).read_text()
        bundle_parts.append(f"/* {name} */\n{text}")
    bundle_min = rcssmin.cssmin("\n".join(bundle_parts))
    bundle_path = css_dir / "portfolio.min.css"
    bundle_path.write_text(bundle_min, encoding="utf-8")
    out.written.append(bundle_path)

    # Resume-only stylesheet (kept separate so home page doesn't pay for it)
    resume_css = (src_css / "resume-3d.css").read_text()
    resume_min_path = css_dir / "resume-3d.min.css"
    resume_min_path.write_text(rcssmin.cssmin(resume_css), encoding="utf-8")
    out.written.append(resume_min_path)

    # JS minification (each file individually — small enough that bundling
    # wouldn't help much, and resume-3d is conditional)
    src_js = ASSETS / "js"
    for name in JS_FILES:
        src = src_js / name
        if not src.exists():
            continue
        min_text = rjsmin.jsmin(src.read_text())
        min_path = js_dir / name.replace(".js", ".min.js")
        min_path.write_text(min_text, encoding="utf-8")
        out.written.append(min_path)


def build_site(repo_root: Path | None = None, output_dir: Path | None = None) -> BuildOutput:
    """Render full site. Returns BuildOutput listing written files."""
    output_dir = output_dir or ROOT
    out = BuildOutput()

    resume = _load_json("resume.json")
    projects = _load_json("projects.json")
    writing = _load_json("writing.json")
    validate_resume(resume)

    # Minify CSS + JS before rendering templates (templates reference .min paths)
    _minify_assets(output_dir, out)

    env = _env()
    ctx = {
        "site_url": SITE_URL,
        "resume": resume,
        "projects": projects.get("projects", []),
        "writing": writing,
        "title": f"{resume['name']} — {resume['tagline']}",
        "build_year": datetime.now(timezone.utc).year,
    }

    _write(output_dir, "index.html",
           _render(env, "index.html.jinja", ctx | {"page": "home"}), out)
    _write(output_dir, "resume.html",
           _render(env, "resume.html.jinja", ctx | {"page": "resume"}), out)
    _write(output_dir, "404.html",
           _render(env, "404.html.jinja", ctx | {"page": "404"}), out)
    _write(output_dir, "sitemap.xml",
           _build_sitemap(["index.html", "resume.html"]), out)
    # README.md is the GitHub profile card — generated from the same data
    # so 'years_experience', skills, projects, etc. never drift between
    # the site and the profile.
    _write(output_dir, "README.md",
           _render(env, "README.md.jinja", ctx | {"page": "readme"}), out)

    return out


def main() -> int:
    out = build_site()
    print(f"✅ Built {len(out.written)} files")
    for p in out.written:
        print(f"   {p.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
