from app.extensions import db
from app.models import Task, User


def create_user(email):
    user = User(email=email, role="user")
    user.set_password("secret123")
    db.session.add(user)
    db.session.commit()
    return user


def test_user_cannot_read_another_users_task(client, app, auth_headers_for):
    with app.app_context():
        owner = create_user("owner@test.com")
        intruder = create_user("intruder@test.com")
        task = Task(title="Tâche privée", owner_id=owner.id)
        db.session.add(task)
        db.session.commit()

        task_id = task.id
        headers = auth_headers_for(intruder)

    response = client.get(f"/tasks/{task_id}", headers=headers)

    assert response.status_code == 403


def test_non_admin_cannot_list_users(client, app, auth_headers_for):
    with app.app_context():
        user = create_user("user@test.com")
        headers = auth_headers_for(user)

    response = client.get("/admin/users", headers=headers)

    assert response.status_code == 403
