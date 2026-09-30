from functools import lru_cache

import requests
from flask import current_app

from app.services.exceptions import (
    PokeAPIConnectionError,
    PokemonNotFoundError,
)

_session = requests.Session()


def _get_json(url):
    """Hace un GET y devuelve el JSON, traduciendo errores de red/HTTP."""
    try:
        timeout = current_app.config["POKEAPI_TIMEOUT"]
        response = _session.get(url, timeout=timeout)
    except requests.exceptions.RequestException as exc:
        raise PokeAPIConnectionError(str(exc)) from exc

    if response.status_code == 404:
        raise PokemonNotFoundError(url)

    if response.status_code >= 400:
        raise PokeAPIConnectionError(f"PokéAPI respondió {response.status_code}")

    return response.json()


@lru_cache(maxsize=256)
def get_pokemon(name):
    """
    Consulta /pokemon/{name} y devuelve un diccionario limpio:
    {name, image, types, attack, stats, species_url}
    """
    normalized = name.strip().lower().replace(" ", "-")
    base_url = current_app.config["POKEAPI_BASE_URL"]

    data = _get_json(f"{base_url}/pokemon/{normalized}")

    return {
        "name": data["name"],
        "image": data["sprites"]["other"]["official-artwork"]["front_default"],
        "types": [t["type"]["name"] for t in data["types"]],
        "attack": _extract_stat(data["stats"], "attack"),
        "stats": {s["stat"]["name"]: s["base_stat"] for s in data["stats"]},
        "species_url": data["species"]["url"],
    }


def _extract_stat(stats, stat_name):
    """Busca un stat por nombre dentro de la lista 'stats' del Pokémon."""
    for stat in stats:
        if stat["stat"]["name"] == stat_name:
            return stat["base_stat"]
    return None


@lru_cache(maxsize=256)
def get_pokemon_species(species_url):
    """
    Consulta la URL de especie (obtenida de get_pokemon) y devuelve:
    {evolution_chain_url}
    """
    data = _get_json(species_url)
    return {
        "evolution_chain_url": data["evolution_chain"]["url"],
    }


@lru_cache(maxsize=256)
def get_evolution_chain(evolution_chain_url):
    """
    Consulta la cadena evolutiva y la aplana en una lista de nombres,
    siguiendo la primera rama de cada nivel (evolves_to[0]).
    Devuelve: ["pichu", "pikachu", "raichu"]
    """
    data = _get_json(evolution_chain_url)
    return _flatten_chain(data["chain"])


def _flatten_chain(chain_link):
    """Recorre el árbol de evolución de forma recursiva."""
    names = [chain_link["species"]["name"]]

    if chain_link["evolves_to"]:
        names.extend(_flatten_chain(chain_link["evolves_to"][0]))

    return names