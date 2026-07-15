import uuid

import requests


def test_complete_task_lifecycle(base_url):
    credentials = {
        "email": f"e2e-{uuid.uuid4().hex[:8]}@test.com",
        "password": "secret123",
    }

    register_response = requests.post(
        f"{base_url}/auth/register",
        json=credentials,
        timeout=5,
    )
    assert register_response.status_code == 201

    login_response = requests.post(
        f"{base_url}/auth/login",
        json=credentials,
        timeout=5,
    )
    assert login_response.status_code == 200

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    create_response = requests.post(
        f"{base_url}/tasks",
        json={"title": "Tâche E2E"},
        headers=headers,
        timeout=5,
    )
    assert create_response.status_code == 201
    task_id = create_response.json()["id"]

    update_response = requests.put(
        f"{base_url}/tasks/{task_id}",
        json={"status": "done"},
        headers=headers,
        timeout=5,
    )
    assert update_response.status_code == 200
    assert update_response.json()["status"] == "done"

    delete_response = requests.delete(
        f"{base_url}/tasks/{task_id}",
        headers=headers,
        timeout=5,
    )
    assert delete_response.status_code == 204

    read_response = requests.get(
        f"{base_url}/tasks/{task_id}",
        headers=headers,
        timeout=5,
    )
    assert read_response.status_code == 404
