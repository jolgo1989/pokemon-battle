from flask import Blueprint, render_template, request

from app.services.battle_service import calculate_winner
from app.services.exceptions import PokeAPIConnectionError, PokemonNotFoundError
from app.services.pokeapi_service import get_pokemon

battle_bp = Blueprint("battle", __name__)


@battle_bp.route("/battle")
def battle():
    """Enfrenta a dos Pokémon comparando su ataque."""
    name1 = request.args.get("pokemon1", "").strip()
    name2 = request.args.get("pokemon2", "").strip()

    if not name1 or not name2:
        return render_template(
            "error.html",
            message="Faltan Pokémon para la batalla. Vuelve a intentarlo.",
        )

    try:
        # Se vuelven a consultar los datos en el servidor a partir del
        # nombre: nunca se confía en un ataque enviado por el navegador.
        pokemon1 = get_pokemon(name1)
        pokemon2 = get_pokemon(name2)
    except PokemonNotFoundError as exc:
        return render_template(
            "error.html",
            message=f'No encontramos el Pokémon "{exc.name}".',
        )
    except PokeAPIConnectionError:
        return render_template(
            "error.html",
            message="No pudimos conectarnos con la base de datos de "
                    "Pokémon. Inténtalo de nuevo en unos momentos.",
        )

    result = calculate_winner(pokemon1, pokemon2)

    return render_template(
        "battle.html",
        pokemon1=pokemon1,
        pokemon2=pokemon2,
        result=result,
    )