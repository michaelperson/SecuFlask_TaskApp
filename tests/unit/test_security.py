import pytest
from werkzeug.exceptions import Forbidden

from app.security import roles_required


def test_roles_required_blocks_a_standard_user(mocker):
    # Ces deux fonctions sont remplacées pour tester uniquement le décorateur.
    mocker.patch("app.security.verify_jwt_in_request")
    mocker.patch(
        "app.security.get_jwt",
        return_value={"role": "user"},
    )

    @roles_required("admin")
    def protected_view():
        return "secret"

    with pytest.raises(Forbidden):
        protected_view()
