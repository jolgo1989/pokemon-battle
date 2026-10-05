import os

from dotenv import load_dotenv

# override=True: los valores de .env siempre prevalecen sobre
# cualquier variable de entorno ya existente en la sesión.
load_dotenv(override=True)


class Config:
    """Configuración de la aplicación, leída desde variables de entorno."""

    SECRET_KEY = os.getenv("SECRET_KEY", "clave-solo-para-desarrollo")
    DEBUG = os.getenv("FLASK_DEBUG", "0") == "1"

    POKEAPI_BASE_URL = os.getenv("POKEAPI_BASE_URL", "https://pokeapi.co/api/v2")
    POKEAPI_TIMEOUT = float(os.getenv("POKEAPI_TIMEOUT", "5"))