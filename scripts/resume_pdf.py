"""Print resume.html to a one-page PDF with the Chrome that is already installed.

Run after `python -m scripts.build`. Fails when the resume no longer fits on
one page, so a longer resume is noticed before it is live.
"""
from __future__ import annotations

import logging
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

from scripts.build import PDF_NAME, ROOT

LOG = logging.getLogger(__name__)
BROWSERS = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome"]


class PdfError(Exception):
    """Raised when the PDF can't be made or isn't one page."""


def find_browser() -> str:
    """Return the browser named in CHROME, or the first installed one."""
    named = os.environ.get("CHROME")
    for name in [named] if named else BROWSERS:
        path = shutil.which(name)
        if path:
            return path
    raise PdfError("No Chrome or Chromium found. Install one, or set CHROME to its path.")


def count_pages(pdf: bytes) -> int:
    return len(re.findall(rb"/Type\s*/Page\b(?!s)", pdf))


def print_resume(source: Path, target: Path) -> None:
    """Print `source` to `target` and check that it is one page."""
    command = [find_browser(), "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
               "--virtual-time-budget=10000", f"--print-to-pdf={target}", source.resolve().as_uri()]
    try:
        subprocess.run(command, check=True, capture_output=True, timeout=120)
    except subprocess.CalledProcessError as error:
        raise PdfError(f"Chrome failed: {error.stderr.decode(errors='replace')[-500:]}") from error
    except subprocess.TimeoutExpired as error:
        raise PdfError("Chrome took longer than two minutes.") from error
    if not target.exists():
        raise PdfError("Chrome finished but wrote no PDF.")
    pages = count_pages(target.read_bytes())
    if pages != 1:
        raise PdfError(f"The resume is {pages} pages. Shorten it to fit one page.")


def main() -> int:
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    target = ROOT / PDF_NAME
    try:
        print_resume(ROOT / "resume.html", target)
    except PdfError as error:
        LOG.error("%s", error)
        return 1
    LOG.info("Printed %s (%d kB, one page)", target.name, target.stat().st_size // 1024)
    return 0


if __name__ == "__main__":
    sys.exit(main())
