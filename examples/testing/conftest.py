import pytest

from app import create_app
from app.extensions import db as _db

def pytest_addoption(parser):
    parser.addoption(
        "--demo-base-url",
        action="store",
        default=None,
        help="URL du serveur utilisé par la démonstration E2E"
    )


@pytest.fixture(scope="session")
def base_url(request):
    url = request.config.getoption("--demo-base-url")

    if not url:
        pytest.skip("Ajoutez --demo-base-url pour lancer cette démo ! ")

    return url.rstrip("/")


@pytest.fixture()
def app():
    application = create_app("testing")

    with application.app_context():
        _db.create_all()
        yield application
        _db.session.remove()
        _db.drop_all()


@pytest.fixture()
def client(app):
    return app.test_client()