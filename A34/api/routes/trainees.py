
from flask import request


def register_routes(app):

    # 1. GET - List all trainees
    @app.route("/api/v1/trainees", methods=["GET"])
    def list_trainees():
        status = request.args.get("status")

        return {
            "message": "List of trainees",
            "status_filter": status
        }, 200

    # 2. GET - Get one trainee
    @app.route("/api/v1/trainees/<int:trainee_id>", methods=["GET"])
    def get_trainee(trainee_id: int):
        return {
            "message": "Trainee details",
            "trainee_id": trainee_id
        }, 200

    # 3. POST - Create a trainee
    @app.route("/api/v1/trainees", methods=["POST"])
    def create_trainee():
        return {
            "message": "Trainee created"
        }, 201

    # 4. PUT - Replace a trainee
    @app.route("/api/v1/trainees/<int:trainee_id>", methods=["PUT"])
    def replace_trainee(trainee_id: int):
        return {
            "message": "Trainee replaced",
            "trainee_id": trainee_id
        }, 200

    # 5. DELETE - Delete a trainee
    @app.route("/api/v1/trainees/<int:trainee_id>", methods=["DELETE"])
    def delete_trainee(trainee_id: int):
        return "", 204

    
    @app.route("/api/v1/files/string/<string:filepath>", methods=["GET"])
    def get_string_file(filepath):
        return {"filepath": filepath}


    @app.route("/api/v1/files/path/<path:filepath>", methods=["GET"])
    def get_path_file(filepath):
        return {"filepath": filepath}

