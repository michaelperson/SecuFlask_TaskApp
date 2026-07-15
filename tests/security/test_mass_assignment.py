def test_register_rejects_an_admin_role(client):
    response = client.post(
        "/auth/register",
        json={
            "email": "alice@test.com",
            "password": "secret123",
            "role": "admin",
        },
    )

    assert response.status_code == 400
    assert "role" in response.get_json()["errors"]
