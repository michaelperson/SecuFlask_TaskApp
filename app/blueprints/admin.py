from flask import Blueprint, jsonify
from ..models import User
from ..security import roles_required
admin_bp = Blueprint("admin", __name__)


@admin_bp.get("/users")
@roles_required("admin")
def list_users():
    # ⚠ BFLA : aucune vérification de rôle. N'importe qui (même sans être
    # authentifié, dans cette version de départ) peut lister tous les
    # comptes. À corriger à l'Exercice 3 avec `roles_required("admin")`.
    return jsonify([u.to_dict() for u in User.query.all()]), 200
