import pytest
from werkzeug.security import check_password_hash

from app.models import User


@pytest.mark.parametrize(
    "password",
    [
        "secret123",
        "un-autre-mot-de-passe",
        "mot de passe avec espaces",
    ],
)
def test_set_password_hashes_the_password(password):
    user = User(email="alice@example.com")

    user.set_password(password)

    assert user.password_hash != password
    assert check_password_hash(user.password_hash, password)
