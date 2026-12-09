
import os
from dotenv import load_dotenv

load_dotenv()


class MissingEnvironmentVariableError(Exception):
    pass


def get_required_env(variable_name):
    try:
        return os.environ[variable_name]
    except KeyError:
        raise MissingEnvironmentVariableError(
            f"Required environment variable '{variable_name}' is missing."
        )


class Config:
    SECRET_KEY = os.environ.get(
        "SECRET_KEY", "dev-only-insecure-key"
    
    )
    API_PREFIX = "/api/v2"

class DevelopmentConfig(Config):
    DEBUG = True
    DATABASE_URL = os.environ.get(
        "DATABASE_URL", "sqlite:///dev.db"
    )


class TestConfig(Config):
    TESTING = True
    DATABASE_URL = "sqlite:///:memory:"


class ProductionConfig(Config):
    DEBUG = False
    DATABASE_URL = get_required_env("DATABASE_URL")
