"""Configuración compartida de pytest.

La API crea el esquema al arrancar (`db.create_all()`). Para las pruebas se
usa SQLite en memoria en lugar de MySQL para no depender de un servidor real.
"""

import config

config.SQLALCHEMY_DATABASE_URI = "sqlite://"
