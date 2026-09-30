from flask import Blueprint, render_template, request

from app.services.exceptions import PokeAPIConnectionError, PokemonNotFoundError
from app.services.pokeapi_service import (
    get_evolution_chain,
    get_pokemon,
    get_pokemon_species,
)

pokemon_bp = Blueprint("pokemon", __name__)

# Traducción de tipos al español, usada solo por las plantillas.
TYPE_NAMES_ES = {
    "normal": "Normal", "fire": "Fuego", "water": "Agua",
    "electric": "Eléctrico", "grass": "Planta", "ice": "Hielo",
    "fighting": "Lucha", "poison": "Veneno", "ground": "Tierra",
    "flying": "Volador", "psychic": "Psíquico", "bug": "Bicho",
    "rock": "Roca", "ghost": "Fantasma", "dragon": "Dragón",
    "dark": "Siniestro", "steel": "Acero", "fairy": "Hada",
}


@pokemon_bp.route("/")
def index():
    """Página principal con el formulario de búsqueda."""
    return render_template("index.html")


@pokemon_bp.route("/search")
def search():
    """Busca dos Pokémon por nombre y muestra sus tarjetas."""
    name1 = request.args.get("pokemon1", "").strip()
    name2 = request.args.get("pokemon2", "").strip()

    if not name1 or not name2:
        return render_template(
            "error.html",
            message="Debes ingresar el nombre de ambos Pokémon.",
        )

    try:
        pokemon1 = get_pokemon(name1)
        pokemon2 = get_pokemon(name2)
    except PokemonNotFoundError as exc:
        return render_template(
            "error.html",
            message=f'No encontramos el Pokémon "{exc.name}". '
                    "Verifica el nombre e inténtalo nuevamente.",
        )
    except PokeAPIConnectionError:
        return render_template(
            "error.html",
            message="No pudimos conectarnos con la base de datos de "
                    "Pokémon. Inténtalo de nuevo en unos momentos.",
        )

    return render_template(
        "results.html",
        pokemon1=pokemon1,
        pokemon2=pokemon2,
        type_names=TYPE_NAMES_ES,
    )


@pokemon_bp.route("/pokemon/<name>/evolutions")
def evolutions(name):
    """Muestra la cadena evolutiva de un Pokémon."""
    try:
        pokemon = get_pokemon(name)
        species = get_pokemon_species(pokemon["species_url"])
        chain = get_evolution_chain(species["evolution_chain_url"])
    except PokemonNotFoundError as exc:
        return render_template(
            "error.html",
            message=f'No encontramos el Pokémon "{exc.name}".',
        )
    except PokeAPIConnectionError:
        return render_template(
            "error.html",
            message="No pudimos consultar la cadena evolutiva. "
                    "Inténtalo de nuevo en unos momentos.",
        )

    return render_template("evolutions.html", pokemon=pokemon, chain=chain)