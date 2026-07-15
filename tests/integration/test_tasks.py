from app.extensions import db
from app.models import User


def test_owner_can_create_update_and_delete_a_task(
    client,
    app,
    auth_headers_for,
):
    with app.app_context():
        owner = User(email="owner@test.com", role="user")
        owner.set_password("secret123")
        db.session.add(owner)
        db.session.commit()
        headers = auth_headers_for(owner)

    create_response = client.post(
        "/tasks",
        json={"title": "Préparer la démo"},
        headers=headers,
    )
    assert create_response.status_code == 201
    task_id = create_response.get_json()["id"]

    update_response = client.put(
        f"/tasks/{task_id}",
        json={"status": "done"},
        headers=headers,
    )
    assert update_response.status_code == 200
    assert update_response.get_json()["status"] == "done"

    delete_response = client.delete(
        f"/tasks/{task_id}",
        headers=headers,
    )
    assert delete_response.status_code == 204
