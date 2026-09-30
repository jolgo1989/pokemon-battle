from flask import Flask

from config import Config


def create_app(config_class=Config):
    """Crea y configura la aplicación Flask."""
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Los blueprints se importan aquí adentro, no arriba del archivo,
    # para evitar importaciones circulares.
    from app.routes.pokemon_routes import pokemon_bp
    from app.routes.battle_routes import battle_bp

    app.register_blueprint(pokemon_bp)
    app.register_blueprint(battle_bp)

    return app