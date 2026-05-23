"""Render static site from JSON data + Jinja2 templates."""
from __future__ import annotations
import json
import shutil
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape

from scripts.validate import validate_resume

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "templates"
DATA = ROOT / "data"
ASSETS = ROOT / "assets"

SITE_URL = "https://raiaman15.github.io"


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


def build_site(repo_root: Path | None = None, output_dir: Path | None = None) -> BuildOutput:
    """Render full site. Returns BuildOutput listing written files."""
    output_dir = output_dir or ROOT
    out = BuildOutput()

    resume = _load_json("resume.json")
    projects = _load_json("projects.json")
    writing = _load_json("writing.json")
    validate_resume(resume)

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

    return out


def main() -> int:
    out = build_site()
    print(f"✅ Built {len(out.written)} files")
    for p in out.written:
        print(f"   {p.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
