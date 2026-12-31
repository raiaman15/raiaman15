"""Tests for the static-site build pipeline."""
import json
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


def test_index_html_shows_every_layer_with_its_proof(built, tmp_path, repo_root):
    soup = BeautifulSoup((tmp_path / "index.html").read_text(), "html.parser")
    layers = json.loads((repo_root / "data" / "layers.json").read_text())["layers"]
    for layer in layers:
        panel = soup.find(id=layer["id"])
        text = panel.get_text(" ", strip=True)
        assert layer["name"] in text
        for part in layer["parts"]:
            assert part["text"] in text


def test_index_html_lists_every_role(built, tmp_path, repo_root):
    text = BeautifulSoup((tmp_path / "index.html").read_text(), "html.parser").get_text()
    resume = json.loads((repo_root / "data" / "resume.json").read_text())
    for role in resume["experience"] + resume["consulting"] + resume["freelance"]:
        assert role["short"] in text


def test_resume_html_renders_every_role(built, tmp_path, repo_root):
    text = BeautifulSoup((tmp_path / "resume.html").read_text(), "html.parser").get_text()
    resume = json.loads((repo_root / "data" / "resume.json").read_text())
    for role in resume["experience"] + resume["consulting"] + resume["freelance"]:
        for bullet in role.get("resume_bullets", role["bullets"]):
            assert bullet in text


def test_resume_html_renders_products_and_languages(built, tmp_path):
    content = (tmp_path / "resume.html").read_text()
    assert "EaseMyLease" in content
    assert "English" in content
    assert "Hindi" in content


def test_readme_and_llms_txt_come_from_the_data(built, tmp_path, repo_root):
    layers = json.loads((repo_root / "data" / "layers.json").read_text())["layers"]
    for name in ("README.md", "llms.txt"):
        content = (tmp_path / name).read_text()
        assert "Staff Machine Learning Engineer" in content
        for layer in layers:
            assert layer["name"] in content
            assert layer["parts"][0]["text"] in content
