def test_openapi_spec_is_available(client):
    response = client.get("/openapi.json")

    assert response.status_code == 200
    assert response.get_json()["info"]["title"] == "TaskFlow API"

def test_unknown_route_returns_a_json_error(client):
    response = client.get("/route-inexistante")

    assert response.status_code == 404
    assert "error" in response.get_json()

