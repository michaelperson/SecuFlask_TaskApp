from flask import Blueprint, request, jsonify
from marshmallow import ValidationError
from ..extensions import db
from ..models import User
from ..schemas import UserOutSchema, UserUpdateSchema

users_bp = Blueprint("users", __name__)
user_update_schema = UserUpdateSchema()
user_out_schema = UserOutSchema()


@users_bp.get("/<int:user_id>")
def get_user(user_id):
    user = User.query.get_or_404(user_id)
    return jsonify(user_out_schema.dump(user)), 200


@users_bp.put("/<int:user_id>")
def update_user(user_id):
    user = User.query.get_or_404(user_id)
    try:
        data = user_update_schema.load(
            request.get_json(silent=True) or {},
            partial=True,
        )
    except ValidationError as error:
        return jsonify(errors=error.messages), 400

    # Seuls les champs déclarés dans UserUpdateSchema arrivent ici.
    for key, value in data.items():
        setattr(user, key, value)
    db.session.commit()
    return jsonify(user_out_schema.dump(user)), 200
