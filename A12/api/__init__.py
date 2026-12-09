from flask import Flask


def create_app(config_object='config.DevelopmentConfig') -> Flask:
    app = Flask(__name__)

    app.config.from_object(config_object)

    @app.route("/", methods=["GET"])
    def index():
        return {"message": "Flask application using factory pattern"}

    return app
