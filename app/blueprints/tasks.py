from flask import Blueprint, request, jsonify
from ..extensions import db
from ..models import Task
from flask_jwt_extended import (
    verify_jwt_in_request, 
    get_jwt,
    get_jwt_identity, jwt_required )
tasks_bp = Blueprint("tasks", __name__)
from ..security import owner_required,timeControl_deco


@tasks_bp.get("")
@timeControl_deco()
def list_tasks():
    return jsonify([t.to_dict() for t in Task.query.all()]), 200


@tasks_bp.post("")
def create_task():
    data = request.get_json(silent=True) or {}
    # ⚠ construction directe depuis le JSON client, aucune validation,
    # `owner_id` fourni par le client lui-même. À corriger à l'Exercice 4.
    task = Task(title=data.get("title"), description=data.get("description"),
                owner_id=data.get("owner_id"), project_id=data.get("project_id"))
    db.session.add(task)
    db.session.commit()
    return jsonify(task.to_dict()), 201

def _load_task(task_id):
    print ("Je suis passé par ici grâce au décorateur")
    return Task.query.get_or_404(task_id)

@tasks_bp.get("/<int:task_id>")
@jwt_required() 
@owner_required(_load_task)
def get_task(task, task_id): 
    return jsonify(task.to_dict()), 200


@tasks_bp.put("/<int:task_id>")
@jwt_required() 
@owner_required(_load_task)
def update_task(task_id):
    task = Task.query.get_or_404(task_id)  # ⚠ même problème que ci-dessus
 
    data = request.get_json(silent=True) or {}
    for key in ("title", "description", "status"):
        if key in data:
            setattr(task, key, data[key])
    db.session.commit()
    return jsonify(task.to_dict()), 200


@tasks_bp.delete("/<int:task_id>")
@jwt_required() 
@owner_required(_load_task)
def delete_task(task_id):
    task = Task.query.get_or_404(task_id)  # ⚠ idem
    db.session.delete(task)
    db.session.commit()
    return "", 204
