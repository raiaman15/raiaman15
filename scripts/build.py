"""Render static site from JSON data + Jinja2 templates.

Also minifies each CSS file, so the live site serves the .min files (templates
reference the minified paths). The film's script is bundled separately, see film/.
"""
from __future__ import annotations
import hashlib
import json
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import rcssmin
from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape

from scripts.validate import validate_resume

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "templates"
DATA = ROOT / "data"
ASSETS = ROOT / "assets"

SITE_URL = "https://raiaman15.github.io/raiaman15"  # the repository has the name of its owner, so the site lies one level down
PDF_NAME = "aman-rai-resume.pdf"  # printed from resume.html by scripts/resume_pdf.py

CSS_FILES = ["site.css", "resume.css"]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


@dataclass
class BuildOutput:
    written: list[Path] = field(default_factory=list)


def _load_json(name: str) -> dict[str, Any]:
    return json.loads((DATA / name).read_text())


def _month(value: str) -> str:
    """Format '2022-05' as 'May 2022', '2015' as '2015' and 'present' as 'now'."""
    if value == "present":
        return "now"
    year, _, month = value.partition("-")
    return f"{MONTHS[int(month) - 1]} {year}" if month else year


def _env() -> Environment:
    env = Environment(
        loader=FileSystemLoader(str(TEMPLATES)),
        autoescape=select_autoescape(["html", "xml"]),
        undefined=StrictUndefined,
        trim_blocks=True,
        lstrip_blocks=True,
    )
    env.filters["month"] = _month
    return env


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
    """Minify every CSS file into <output_dir>/assets/css/*.min.css"""
    for name in CSS_FILES:
        text = (ASSETS / "css" / name).read_text(encoding="utf-8")
        _write(output_dir, f"assets/css/{name.replace('.', '.min.')}", rcssmin.cssmin(text), out)


def _film_version() -> str:
    """Changes with the film's script or models, so that browsers fetch the new ones."""
    digest = hashlib.sha256()
    for path in [ASSETS / "js" / "film.js", *sorted((ASSETS / "film").glob("*"))]:
        digest.update(path.read_bytes())
    return digest.hexdigest()[:8]


def _layers(layers: list[dict[str, Any]], products: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """The layers, without the names of products that are switched off in projects.json."""
    hidden = [p["name"] for p in products if not p["show"]]
    unnamed = {"proof": "From one of my own products"}
    return [
        layer | {"parts": [{"text": part["text"]} | unnamed if any(name in json.dumps(part) for name in hidden) else part
                           for part in layer["parts"]]}
        for layer in layers
    ]


def _products(products: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """The products that are switched on, each with a link to its page, or to a demo when it has no public one."""
    return [
        p | {"links": [{"label": p["url"].split("//")[1], "url": p["url"]} if "url" in p else {"label": "Ask for a demo", "demo": p["name"]}]}
        for p in products if p["show"]
    ]


def build_site(repo_root: Path | None = None, output_dir: Path | None = None) -> BuildOutput:
    """Render full site. Returns BuildOutput listing written files."""
    output_dir = output_dir or ROOT
    out = BuildOutput()

    resume = _load_json("resume.json")
    projects = _load_json("projects.json")
    stack = _load_json("layers.json")
    validate_resume(resume)

    # Minify CSS before rendering templates (templates reference .min paths)
    _minify_assets(output_dir, out)

    env = _env()
    ctx = {
        "site_url": SITE_URL,
        "pdf_name": PDF_NAME,
        "resume": resume,
        "products": _products(projects["products"]),
        "projects": projects["projects"],
        "layers": _layers(stack["layers"], projects["products"]),
        "opening": stack["opening"],
        "finished": stack["products"],
        "ending": stack["ending"],
        "film_version": _film_version(),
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
    # so skills, projects, etc. never drift between the site and the profile.
    _write(output_dir, "README.md",
           _render(env, "README.md.jinja", ctx | {"page": "readme"}), out)
    _write(output_dir, "llms.txt",
           _render(env, "llms.txt.jinja", ctx | {"page": "llms"}), out)

    return out


def main() -> int:
    out = build_site()
    print(f"✅ Built {len(out.written)} files")
    for p in out.written:
        print(f"   {p.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
