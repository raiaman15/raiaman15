"""Tests for the static-site build pipeline."""
from pathlib import Path
import pytest
from bs4 import BeautifulSoup
from scripts.build import build_site, BuildOutput


@pytest.fixture
def built(tmp_path, repo_root) -> BuildOutput:
    return build_site(repo_root=repo_root, output_dir=tmp_path)


def test_build_writes_index_html(built, tmp_path):
    assert (tmp_path / "index.html").exists()


def test_build_writes_resume_html(built, tmp_path):
    assert (tmp_path / "resume.html").exists()


def test_build_writes_404_html(built, tmp_path):
    assert (tmp_path / "404.html").exists()


def test_build_writes_sitemap_xml(built, tmp_path):
    assert (tmp_path / "sitemap.xml").exists()


def test_index_html_contains_name(built, tmp_path):
    soup = BeautifulSoup((tmp_path / "index.html").read_text(), "html.parser")
    assert "Aman Rai" in soup.get_text()


def test_resume_html_is_well_formed(built, tmp_path):
    soup = BeautifulSoup((tmp_path / "resume.html").read_text(), "html.parser")
    assert soup.find("html") is not None
    assert soup.find("head") is not None
    assert soup.find("body") is not None
