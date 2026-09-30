def calculate_winner(pokemon1, pokemon2):
    """
    Compara el ataque de dos Pokémon.

    Recibe dos diccionarios (como los que devuelve get_pokemon) y
    devuelve un dict con el resultado: {winner, loser, is_tie, message}
    """
    attack1 = pokemon1["attack"]
    attack2 = pokemon2["attack"]

    if attack1 == attack2:
        return {
            "winner": None,
            "loser": None,
            "is_tie": True,
            "message": "La batalla termina en empate.",
        }

    if attack1 > attack2:
        winner, loser = pokemon1, pokemon2
    else:
        winner, loser = pokemon2, pokemon1

    return {
        "winner": winner,
        "loser": loser,
        "is_tie": False,
        "message": (
            f"{winner['name'].capitalize()} gana la batalla porque tiene "
            f"mayor poder de ataque."
        ),
    }