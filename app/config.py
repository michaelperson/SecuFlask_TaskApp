import os

# --- Version de départ (volontairement fragile) --------------------------
# À corriger à l'Exercice 6 : ces valeurs par défaut ne doivent jamais
# survivre en production (secret prévisible, debug actif par défaut).


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-not-safe")
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL", "sqlite:///taskflow.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    DEBUG = True
    # Une liste explicite remplace le joker "*".
    ALLOWED_ORIGINS = os.environ.get(
        "ALLOWED_ORIGINS",
        "http://localhost:3000",
    ).split(",")
    JWT_SECRET_KEY= os.environ.get("JWT_SECRET_KEY")

def get_config(env: str = "development"):
    return Config
