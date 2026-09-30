from flask import Blueprint, render_template

pokemon_bp = Blueprint("pokemon", __name__)


@pokemon_bp.route("/")
def index():
    """Página principal con el formulario de búsqueda."""
    return render_template("index.html")