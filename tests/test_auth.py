def test_user_can_register(client):
    response = client.post(
        "/auth/register",
        json={"email": "alice@test.com", "password": "secret123"},
    )

    assert response.status_code == 201


def test_registered_user_can_login(client):
    credentials = {
        "email": "alice@test.com",
        "password": "secret123",
    }
    client.post("/auth/register", json=credentials)

    response = client.post("/auth/login", json=credentials)

    assert response.status_code == 200
    assert "access_token" in response.get_json()
    assert "refresh_token" in response.get_json()
