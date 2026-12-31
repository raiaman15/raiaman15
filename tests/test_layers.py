"""The layers tie skills, roles, products, proof and pictures together: check the ties hold."""
import json

import pytest

from scripts.build import _layers

PLATES = ("products", "maker")  # in the film, but not a layer of their own


def _load(repo_root, name: str) -> dict:
    return json.loads((repo_root / "data" / f"{name}.json").read_text())


@pytest.fixture
def layers(repo_root) -> list[dict]:
    return _load(repo_root, "layers")["layers"]


@pytest.fixture
def resume(repo_root) -> dict:
    return _load(repo_root, "resume")


@pytest.fixture
def products(repo_root) -> list[dict]:
    return _load(repo_root, "projects")["products"]


def test_every_layer_has_proof_skills_and_a_picture(layers, resume, repo_root):
    with_skills = {group.get("layer") for group in resume["skills"]}
    for layer in layers:
        assert 3 <= len(layer["parts"]) <= 4, f"{layer['id']} needs three or four parts"
        assert all(part["text"] and part["proof"] for part in layer["parts"]), f"{layer['id']} has a part without proof"
        assert layer["id"] in with_skills, f"{layer['id']} has no skills group"
        assert (repo_root / "assets" / "img" / "stack" / f"{layer['id']}.webp").exists()


def test_every_plate_is_in_the_film(layers, repo_root):
    for plate in (*(layer["id"] for layer in layers), *PLATES):
        for ending in ("bin", "webp"):
            assert (repo_root / "assets" / "film" / f"{plate}.{ending}").exists()
    assert (repo_root / "assets" / "js" / "film.js").exists()


def test_roles_skills_and_products_name_real_layers(layers, resume, products):
    known = {layer["id"] for layer in layers}
    roles = resume["experience"] + resume["consulting"] + resume["freelance"]
    used = {name for item in roles + products for name in item["layers"]}
    used |= {group["layer"] for group in resume["skills"] if "layer" in group}
    assert used <= known


def test_a_product_that_is_switched_off_is_not_named(layers, products):
    everything_off = [product | {"show": False} for product in products]
    proofs = [part["proof"] for layer in _layers(layers, everything_off) for part in layer["parts"]]
    assert not [proof for proof in proofs if any(product["name"] in proof for product in products)]


def test_the_film_shows_the_products_that_are_switched_on(products, repo_root):
    page = (repo_root / "index.html").read_text()
    for product in products:
        assert isinstance(product["show"], bool), f"{product['slug']} needs a switch"
        assert (f'data-product="{product["slug"]}"' in page) == product["show"], f"{product['slug']}: rebuild the pages"
