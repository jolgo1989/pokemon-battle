from app.services.battle_service import calculate_winner


def _pokemon(name, attack):
    """Crea un diccionario mínimo, como el que devuelve get_pokemon."""
    return {"name": name, "attack": attack}


def test_pokemon1_gana():
    pikachu = _pokemon("pikachu", 55)
    charmander = _pokemon("charmander", 52)

    result = calculate_winner(pikachu, charmander)

    assert result["is_tie"] is False
    assert result["winner"]["name"] == "pikachu"
    assert result["loser"]["name"] == "charmander"


def test_pokemon2_gana():
    weak = _pokemon("weak", 10)
    strong = _pokemon("strong", 90)

    result = calculate_winner(weak, strong)

    assert result["winner"]["name"] == "strong"


def test_empate():
    a = _pokemon("a", 50)
    b = _pokemon("b", 50)

    result = calculate_winner(a, b)

    assert result["is_tie"] is True
    assert result["winner"] is None
    assert "empate" in result["message"].lower()