import pytest
from marshmallow import ValidationError

from app.schemas import TaskCreateSchema


@pytest.mark.parametrize(
        "title",
        [
            "Lire la documentation",
            "Préparer une démonstration pour les tests",
            "Insérer de fausses erreurs pour le testing"
        ]
)
def test_task_schema_accepts_valid_titles(title):
    data = TaskCreateSchema().load({"title": title})

    assert data["title"] == title


@pytest.mark.parametrize(
        "title",
        [
            "",
            "x"*201,
        ]
)
def test_task_schema_rejects_invalid_titles(title):
    with pytest.raises(ValidationError):
        TaskCreateSchema().load({"title": title})