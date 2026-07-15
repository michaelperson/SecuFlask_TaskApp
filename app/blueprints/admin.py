from flask import Blueprint, jsonify
from ..models import User
from ..schemas import UserOutSchema
from ..security import roles_required
admin_bp = Blueprint("admin", __name__)
user_out_schema = UserOutSchema()


@admin_bp.get("/users")
@roles_required("admin")
def list_users():
    # roles_required bloque les utilisateurs qui ne sont pas administrateurs.
    return jsonify(user_out_schema.dump(User.query.all(), many=True)), 200
