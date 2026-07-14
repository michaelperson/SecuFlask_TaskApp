def test_register_and_login(client):
    resp = client.post("/auth/register", json={
        "email": "test@example.com", "password": "secret123",
    })
    assert resp.status_code == 201

    resp = client.post("/auth/login", json={
        "email": "test@example.com", "password": "secret123",
    })
    assert resp.status_code == 200


# À compléter au fil des exercices :
# - test_cannot_read_other_users_task (Exercice 3)
# - test_non_admin_cannot_list_users (Exercice 3)
# - test_mass_assignment_is_blocked (Exercice 4)
