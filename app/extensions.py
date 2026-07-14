from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from flask_jwt_extended import JWTManager
db = SQLAlchemy()
cors = CORS()

# Ajoutés au fil des exercices :
jwt = JWTManager()               #(Exercice 2)
# limiter = Limiter(...)           (Exercice 4)
# talisman = Talisman()            (Exercice 5)
