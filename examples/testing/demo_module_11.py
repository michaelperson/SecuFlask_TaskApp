from app.extensions import db
from app.models import User

def test_user_route_reads_the_test_database(client, app):
    with app.app_context():
        user = User(email="demo-integration@test.com", role="user")
        user.set_password("super-1234==")
        db.session.add(user)
        db.session.commit()
        user_id = user.id

    response = client.get(f"/users/{user_id}")

    assert response.status_code == 200

    assert response.get_json() == {
        "id": user_id,
        "email": "demo-integration@test.com",
        "role": "user"
    }

def test_unknown_user_returns_404(client):
    response = client.get(f"/users/9999")

    assert response.status_code == 404

    assert "error" in response.get_json()