from api import create_app
from flask import url_for

app = create_app()

with app.test_request_context():
    print(url_for('trainees.get_trainee', trainee_id=7))