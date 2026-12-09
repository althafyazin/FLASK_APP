from flask import Flask


def create_app(config_object='config.DevelopmentConfig') -> Flask:
    app = Flask(__name__)

    app.config.from_object(config_object)

    from api.routes.trainees import trainees_bp
    from api.routes.batches import batches_bp

    app.register_blueprint(
        trainees_bp,
        url_prefix=f"{app.config['API_PREFIX']}/trainees"
    )

    app.register_blueprint(
        batches_bp,
        url_prefix=f"{app.config['API_PREFIX']}/batches"
    )

    return app