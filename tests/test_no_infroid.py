"""Hard requirement: 'Infroid' must not appear anywhere in user-visible output."""
from pathlib import Path
import re
import pytest
from scripts.build import build_site

FORBIDDEN_PATTERNS = [
    re.compile(r"infroid", re.IGNORECASE),
    re.compile(r"infroid\.com", re.IGNORECASE),
    re.compile(r"infroid\.in", re.IGNORECASE),
    re.compile(r"github\.com/infroid", re.IGNORECASE),
]

USER_VISIBLE_OUTPUTS = ["index.html", "resume.html", "404.html"]
DATA_FILES = ["resume.json", "projects.json", "writing.json"]
ROOT_FILES = ["README.md", "llms.txt", "robots.txt"]


@pytest.fixture
def built_site(tmp_path, repo_root):
    build_site(repo_root=repo_root, output_dir=tmp_path)
    return tmp_path


@pytest.mark.parametrize("filename", USER_VISIBLE_OUTPUTS)
def test_no_infroid_in_built_html(built_site, filename):
    content = (built_site / filename).read_text()
    for pat in FORBIDDEN_PATTERNS:
        match = pat.search(content)
        assert not match, f"Forbidden pattern {pat.pattern!r} found in {filename}"


@pytest.mark.parametrize("filename", DATA_FILES)
def test_no_infroid_in_data(repo_root, filename):
    path = repo_root / "data" / filename
    if not path.exists():
        pytest.skip(f"{filename} not present yet")
    content = path.read_text()
    for pat in FORBIDDEN_PATTERNS:
        assert not pat.search(content), f"Forbidden pattern {pat.pattern!r} in {filename}"


@pytest.mark.parametrize("filename", ROOT_FILES)
def test_no_infroid_in_root_files(repo_root, filename):
    path = repo_root / filename
    if not path.exists():
        pytest.skip(f"{filename} not present yet")
    content = path.read_text()
    for pat in FORBIDDEN_PATTERNS:
        assert not pat.search(content), f"Forbidden pattern {pat.pattern!r} in {filename}"
