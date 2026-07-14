from flask import Blueprint, request, jsonify
from ..extensions import db
from ..models import User

users_bp = Blueprint("users", __name__)


@users_bp.get("/<int:user_id>")
def get_user(user_id):
    user = User.query.get_or_404(user_id)
    return jsonify(user.to_dict()), 200


@users_bp.put("/<int:user_id>")
def update_user(user_id):
    user = User.query.get_or_404(user_id)
    data = request.get_json(silent=True) or {}
    # ⚠ MASS ASSIGNMENT : n'importe quel champ envoyé par le client est
    # appliqué tel quel, y compris `role`. Un utilisateur standard peut
    # ainsi s'auto-promouvoir admin. À corriger à l'Exercice 4.
    for key, value in data.items():
        if hasattr(user, key):
            setattr(user, key, value)
    db.session.commit()
    return jsonify(user.to_dict()), 200
