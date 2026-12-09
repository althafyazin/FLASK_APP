
from flask import request,Blueprint

trainees_bp = Blueprint('trainees', __name__)

@trainees_bp.before_request
def log_trainee_request():
    print(f"{request.method} {request.path}")

# 1. GET - List all trainees
@trainees_bp.route("", methods=["GET"])
def list_trainees():
    status = request.args.get("status")

    return {
        "message": "List of trainees",
        "status_filter": status
    }, 200

# 2. GET - Get one trainee
@trainees_bp.route("/<int:trainee_id>", methods=["GET"])
def get_trainee(trainee_id: int):
    return {
        "message": "Trainee details",
        "trainee_id": trainee_id
    }, 200

# 3. POST - Create a trainee
@trainees_bp.route("", methods=["POST"])
def create_trainee():
    return {
        "message": "Trainee created"
    }, 201

# 4. PUT - Replace a trainee
@trainees_bp.route("/<int:trainee_id>", methods=["PUT"])
def replace_trainee(trainee_id: int):
    return {
        "message": "Trainee replaced",
        "trainee_id": trainee_id
    }, 200

# 5. DELETE - Delete a trainee
@trainees_bp.route("/<int:trainee_id>", methods=["DELETE"])
def delete_trainee(trainee_id: int):
    return "", 204 


@trainees_bp.route("/files/string/<string:filepath>", methods=["GET"])
def get_string_file(filepath):
    return {"filepath": filepath}


@trainees_bp.route("/files/path/<path:filepath>", methods=["GET"])
def get_path_file(filepath):
    return {"filepath": filepath}

