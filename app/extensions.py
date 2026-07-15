from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from flask_talisman import Talisman
db = SQLAlchemy()
cors = CORS()

# Ajoutés au fil des exercices :
jwt = JWTManager()               #(Exercice 2)

# Les requêtes sont comptées par adresse IP.
limiter = Limiter(
    key_func=get_remote_address,
    default_limits=["200 per hour"],
)

talisman = Talisman()
