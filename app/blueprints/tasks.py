from flask import Blueprint, request, jsonify
from marshmallow import ValidationError
from ..extensions import db
from ..models import Task
from flask_jwt_extended import (
    verify_jwt_in_request, 
    get_jwt,
    get_jwt_identity, jwt_required )
tasks_bp = Blueprint("tasks", __name__)
from ..schemas import TaskCreateSchema, TaskOutSchema, TaskUpdateSchema
from ..security import owner_required,timeControl_deco

task_create_schema = TaskCreateSchema()
task_update_schema = TaskUpdateSchema()
task_out_schema = TaskOutSchema()


@tasks_bp.get("")
@timeControl_deco()
def list_tasks():
    return jsonify(task_out_schema.dump(Task.query.all(), many=True)), 200


@tasks_bp.post("")
@jwt_required()
def create_task():
    try:
        data = task_create_schema.load(request.get_json(silent=True) or {})
    except ValidationError as error:
        return jsonify(errors=error.messages), 400

    # Le propriétaire est lu dans le JWT, jamais dans le JSON.
    task = Task(
        title=data["title"],
        description=data.get("description"),
        owner_id=int(get_jwt_identity()),
    )
    db.session.add(task)
    db.session.commit()
    return jsonify(task_out_schema.dump(task)), 201

def _load_task(task_id):
    return Task.query.get_or_404(task_id)

@tasks_bp.get("/<int:task_id>")
@jwt_required() 
@owner_required(_load_task)
def get_task(task, task_id): 
    return jsonify(task_out_schema.dump(task)), 200


@tasks_bp.put("/<int:task_id>")
@jwt_required() 
@owner_required(_load_task)
def update_task(task, task_id):
    # owner_required injecte ici la tâche déjà chargée et vérifiée.
    try:
        data = task_update_schema.load(
            request.get_json(silent=True) or {},
            partial=True,
        )
    except ValidationError as error:
        return jsonify(errors=error.messages), 400

    for key, value in data.items():
        setattr(task, key, value)
    db.session.commit()
    return jsonify(task_out_schema.dump(task)), 200


@tasks_bp.delete("/<int:task_id>")
@jwt_required() 
@owner_required(_load_task)
def delete_task(task, task_id):
    # La tâche ne doit pas être recherchée une deuxième fois.
    db.session.delete(task)
    db.session.commit()
    return "", 204
