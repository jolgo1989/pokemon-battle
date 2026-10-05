import pytest

from app import create_app
from app.services.exceptions import PokemonNotFoundError
from app.services.pokeapi_service import get_pokemon


@pytest.fixture
def app():
    return create_app()


def test_get_pokemon_existente(app):
    with app.app_context():
        pikachu = get_pokemon("pikachu")

    assert pikachu["name"] == "pikachu"
    assert pikachu["attack"] > 0
    assert "electric" in pikachu["types"]


def test_get_pokemon_inexistente(app):
    with app.app_context():
        with pytest.raises(PokemonNotFoundError):
            get_pokemon("pikachuu-no-existe")