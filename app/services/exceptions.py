class PokeAPIError(Exception):
    """Error base para cualquier problema al consultar PokéAPI."""


class PokemonNotFoundError(PokeAPIError):
    """El Pokémon (o su especie) no existe en PokéAPI."""

    def __init__(self, name):
        self.name = name
        super().__init__(f"Pokémon no encontrado: {name}")


class PokeAPIConnectionError(PokeAPIError):
    """Fallo de red, timeout, o PokéAPI respondió con un error del servidor."""