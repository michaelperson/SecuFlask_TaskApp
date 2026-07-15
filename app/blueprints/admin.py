from flask import Blueprint, jsonify
from ..models import User
from ..security import roles_required
admin_bp = Blueprint("admin", __name__)


@admin_bp.get("/users")
@roles_required("admin")
def list_users():
    # roles_required bloque les utilisateurs qui ne sont pas administrateurs.
    return jsonify([u.to_dict() for u in User.query.all()]), 200
