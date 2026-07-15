from flask import Blueprint, request, jsonify
from marshmallow import ValidationError
from werkzeug.security import check_password_hash
from ..extensions import db, limiter
from ..models import User
from ..schemas import LoginSchema, RegisterSchema, UserOutSchema
from flask_jwt_extended import (
    create_access_token,
    create_refresh_token, 
    jwt_required,
    get_jwt_identity)


auth_bp = Blueprint("auth", __name__)
register_schema = RegisterSchema()
login_schema = LoginSchema()
user_out_schema = UserOutSchema()

# ⚠ Version de départ : pas de token, pas de limite de tentatives.
# À remplacer par du JWT à l'Exercice 2, avec rate limiting à l'Exercice 4.


@auth_bp.post("/register")
def register():
    try:
        data = register_schema.load(request.get_json(silent=True) or {})
    except ValidationError as error:
        return jsonify(errors=error.messages), 400

    if User.query.filter_by(email=data["email"]).first():
        return jsonify(error="Email déjà utilisé"), 400

    # Le serveur impose le rôle user à chaque nouvelle inscription.
    user = User(email=data["email"], role="user")
    user.set_password(data["password"])
    db.session.add(user)
    db.session.commit()
    return jsonify(user_out_schema.dump(user)), 201


@auth_bp.post("/login")
@limiter.limit("5 per minute")
def login():
    try:
        data = login_schema.load(request.get_json(silent=True) or {})
    except ValidationError as error:
        return jsonify(errors=error.messages), 400

    user = User.query.filter_by(email=data["email"]).first()
    if not user or not check_password_hash(user.password_hash, data["password"]):
        return jsonify(error="Identifiants invalides"), 401
    
    #create_token ==> id (user.id, claims supp (roles, nom, email,...))
    #1- créer le keyvaluepair pour les claims
    claims = {
        "email":user.email,
        "role":user.role,
        "MyCustomInfo":"J'ai faim"
    }
    #créer le token
    token = {
        "access_token": create_access_token(identity=str(user.id), additional_claims=claims),
        "refresh_token": create_refresh_token(identity=str(user.id))
    }

    return jsonify(message="Connecté", user=user_out_schema.dump(user), **token), 200

@auth_bp.post("/refresh")
@jwt_required(refresh=True)
def refresh():
    user= User.query.get_or_404(int(get_jwt_identity()))
    claims = {
        "email":user.email,
        "role":user.role,
        "MyCustomInfo":"J'ai faim"
    }
    token = {
        "access_token": create_access_token(identity=str(user.id), additional_claims=claims)
    }                             
    return jsonify(token), 200
