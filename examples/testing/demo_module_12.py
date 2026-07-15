import requests

def test_doc_is_served_by_the_real_server(base_url):
    specification = requests.get(f"{base_url}/openapi.json", timeout=5)
    documentation = requests.get(f"{base_url}/docs", timeout=5)

    assert specification.status_code == 200
    assert specification.json()["info"]["title"] == "TaskFlow API"

    assert documentation.status_code == 200
    assert "api-reference" in documentation.text


def test_real_server_rejects_task_creation_without_token(base_url):
    response = requests.post(
        f"{base_url}/tasks",
        json={"title": "Tentative sans token"},
        timeout=5,
    )

    assert response.status_code == 401