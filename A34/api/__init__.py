
from flask import Flask


def create_app(config_object='config.DevelopmentConfig') -> Flask:
    app = Flask(__name__)

    app.config.from_object(config_object)

    from api.routes.trainees import register_routes
    register_routes(app)

    return app
