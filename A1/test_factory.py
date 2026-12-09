
from api import create_app


class DevelopmentConfig:
    APP_NAME = "Development App"


class TestConfig:
    APP_NAME = "Testing App"


app1 = create_app(DevelopmentConfig)
app2 = create_app(TestConfig)

print(app1.config["APP_NAME"])
print(app2.config["APP_NAME"])

print(app1 is app2)
