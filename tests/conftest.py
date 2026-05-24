"""Shared pytest fixtures."""
from pathlib import Path
import json
import pytest

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture
def repo_root() -> Path:
    return ROOT


@pytest.fixture
def schema() -> dict:
    return json.loads((ROOT / "data" / "resume.schema.json").read_text())


@pytest.fixture
def valid_resume() -> dict:
    """Minimum-valid resume document."""
    return {
        "name": "Aman Rai",
        "tagline": "Staff ML Engineer & Senior Python Developer",
        "years_experience": "10+",
        "career_start_year": 2017,
        "summary": "Developer and Data Processing enthusiast.",
        "contact": {
            "email": "raiaman15@gmail.com",
            "location": "Noida, India",
            "links": [
                {"label": "LinkedIn", "url": "https://linkedin.com/in/raiaman15"},
                {"label": "GitHub", "url": "https://github.com/raiaman15"},
            ],
        },
        "skills": [
            {"group": "Languages", "items": ["Python", "SQL"]},
        ],
        "experience": [
            {
                "company": "Acquia",
                "title": "Staff Machine Learning Engineer",
                "location": "Maharashtra, India",
                "start": "2022-05",
                "end": "present",
                "bullets": ["Did ML things."],
            }
        ],
        "education": [
            {
                "institution": "Liverpool John Moores University",
                "credential": "M.Sc. Data Science",
                "location": "Liverpool, UK",
                "end": "2020-06",
                "honors": "Distinction",
            }
        ],
        "publications": [],
        "awards": [],
        "consulting": [],
        "freelance": [],
    }
