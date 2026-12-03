"""Pruebas mínimas de arranque de la API."""


def test_create_app_builds():
    """create_app() debe construir la aplicación sin depender de MySQL."""
    from app import create_app

    app = create_app()

    assert app is not None
    assert app.name == "app"
