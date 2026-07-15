import pytest
from flask_jwt_extended import create_access_token
from app import create_app
from app.extensions import db as _db


def pytest_addoption(parser):
    parser.addoption(
        "--base-url",
        action="store",
        default=None,
        help="URL de l'API démarrée pour le test E2E.",
    )


@pytest.fixture(scope="session")
def base_url(request):
    url = request.config.getoption("--base-url")
    if not url:
        pytest.skip(
            "Démarrez l'API et ajoutez "
            "--base-url=http://127.0.0.1:5000 pour lancer l'E2E."
        )
    return url.rstrip("/")


@pytest.fixture()
def app():
    application = create_app("testing")
    application.config.update(
        SQLALCHEMY_DATABASE_URI="sqlite:///:memory:",
        TESTING=True,
    )
    with application.app_context():
        _db.create_all()
        yield application
        _db.drop_all()


@pytest.fixture()
def client(app):
    return app.test_client()


@pytest.fixture()
def auth_headers_for(app):
    def make_headers(user):
        with app.app_context():
            token = create_access_token(
                identity=str(user.id),
                additional_claims={"role": user.role},
            )
        return {"Authorization": f"Bearer {token}"}

    return make_headers
