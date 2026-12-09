#here create_app is stored in __init__ therefore when we call the package api it automatically call api/__init__.py
from api import create_app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
