def test_api_documentation_is_available(client):
    specification = client.get("/openapi.json")
    documentation = client.get("/docs")

    assert specification.status_code == 200
    assert documentation.status_code == 200
    assert b"api-reference" in documentation.data
