import os


class BaseConfig:
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    DEBUG = False

    def __init__(self, env="development"):
        # Les trois valeurs obligatoires provoquent une erreur claire si elles manquent.
        self.SECRET_KEY = os.environ["SECRET_KEY"]
        self.JWT_SECRET_KEY = os.environ["JWT_SECRET_KEY"]
        self.SQLALCHEMY_DATABASE_URI = os.environ["DATABASE_URL"]

        origins = os.environ.get("ALLOWED_ORIGINS", "")
        self.ALLOWED_ORIGINS = [
            origin.strip()
            for origin in origins.split(",")
            if origin.strip()
        ]
        self.LOG_LEVEL = os.environ.get("LOG_LEVEL", "INFO")
        self.DEBUG = env == "development"


class TestingConfig:
    """Valeurs locales réservées aux tests automatisés."""

    TESTING = True
    DEBUG = False
    SECRET_KEY = "test-secret-key-with-32-characters"
    JWT_SECRET_KEY = "test-jwt-secret-with-32-characters"
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    ALLOWED_ORIGINS = ["http://localhost:3000"]
    LOG_LEVEL = "WARNING"


def get_config(env="development"):
    if env == "testing":
        return TestingConfig()
    return BaseConfig(env)
