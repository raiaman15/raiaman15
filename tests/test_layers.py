"""The layers tie skills, roles, proof and pictures together: check the ties hold."""
import json

import pytest


@pytest.fixture
def layers(repo_root) -> list[dict]:
    return json.loads((repo_root / "data" / "layers.json").read_text())["layers"]


@pytest.fixture
def resume(repo_root) -> dict:
    return json.loads((repo_root / "data" / "resume.json").read_text())


def test_every_layer_has_proof_skills_and_a_picture(layers, resume, repo_root):
    with_skills = {group.get("layer") for group in resume["skills"]}
    for layer in layers:
        assert layer["proof"], f"{layer['id']} has no proof"
        assert layer["id"] in with_skills, f"{layer['id']} has no skills group"
        assert (repo_root / "assets" / "img" / "stack" / f"{layer['id']}.webp").exists()


def test_roles_and_skills_name_real_layers(layers, resume):
    known = {layer["id"] for layer in layers}
    roles = resume["experience"] + resume["consulting"] + resume["freelance"]
    used = {name for role in roles for name in role["layers"]}
    used |= {group["layer"] for group in resume["skills"] if "layer" in group}
    assert used <= known
