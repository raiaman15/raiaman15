"""Tests for the resume JSON schema validator."""
import pytest
from scripts.validate import validate_resume, ValidationError


def test_valid_resume_passes(valid_resume):
    validate_resume(valid_resume)  # no exception


def test_missing_name_fails(valid_resume):
    valid_resume.pop("name")
    with pytest.raises(ValidationError, match="name"):
        validate_resume(valid_resume)


def test_invalid_email_fails(valid_resume):
    valid_resume["contact"]["email"] = "not-an-email"
    with pytest.raises(ValidationError, match="email"):
        validate_resume(valid_resume)


def test_invalid_date_format_fails(valid_resume):
    valid_resume["experience"][0]["start"] = "May 2022"
    with pytest.raises(ValidationError):
        validate_resume(valid_resume)


def test_date_present_is_valid(valid_resume):
    valid_resume["experience"][0]["end"] = "present"
    validate_resume(valid_resume)


def test_experience_must_have_at_least_one_bullet(valid_resume):
    valid_resume["experience"][0]["bullets"] = []
    with pytest.raises(ValidationError):
        validate_resume(valid_resume)
