from flask import render_template


def register_error_handlers(app):
    """Registra páginas amigables para errores no capturados por las rutas."""

    @app.errorhandler(404)
    def not_found(_error):
        return render_template("error.html", message="Página no encontrada."), 404

    @app.errorhandler(500)
    def server_error(_error):
        return render_template(
            "error.html",
            message="Ocurrió un problema inesperado. Inténtalo de nuevo.",
        ), 500