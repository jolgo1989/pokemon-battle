from flask import Flask

from config import Config


def create_app(config_class=Config):
    """Crea y configura la aplicación Flask."""
    app = Flask(__name__)
    app.config.from_object(config_class)

    from app.routes.pokemon_routes import pokemon_bp
    from app.routes.battle_routes import battle_bp

    app.register_blueprint(pokemon_bp)
    app.register_blueprint(battle_bp)

    from app.errors import register_error_handlers
    register_error_handlers(app)

    return app