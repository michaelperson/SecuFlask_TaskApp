from flask import Blueprint, request, jsonify
from werkzeug.security import check_password_hash
from ..extensions import db
from ..models import User
from flask_jwt_extended import (
    create_access_token,
    create_refresh_token, 
    jwt_required,
    get_jwt_identity)


auth_bp = Blueprint("auth", __name__)

# ⚠ Version de départ : pas de token, pas de limite de tentatives.
# À remplacer par du JWT à l'Exercice 2, avec rate limiting à l'Exercice 4.


@auth_bp.post("/register")
def register():
    data = request.get_json(silent=True) or {}
    if User.query.filter_by(email=data.get("email")).first():
        return jsonify(error="Email déjà utilisé"), 400
    user = User(email=data.get("email"), role=data.get("role", "user"))
    user.set_password(data.get("password", ""))
    db.session.add(user)
    db.session.commit()
    return jsonify(user.to_dict()), 201


@auth_bp.post("/login")
def login():
    data = request.get_json(silent=True) or {}
    user = User.query.filter_by(email=data.get("email")).first()
    if not user or not check_password_hash(user.password_hash, data.get("password", "")):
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

    return jsonify(message="Connecté", user=user.to_dict(), **token), 200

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