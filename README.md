# TaskFlow API — dépôt de démarrage

API de gestion de tâches utilisée comme **projet fil rouge** de la formation
« Sécuriser et déployer une API Flask ». Cette version de départ est
**volontairement vulnérable** : c'est la matière de l'Exercice 1 (audit) et
des exercices suivants du Jour 1, qui la durcissent progressivement.

## Installation

```bash
python3 -m venv venv
source venv/bin/activate          # venv\Scripts\activate sur Windows
pip install -r requirements.txt -r requirements-dev.txt
cp .env.example .env              # puis complétez les valeurs
flask --app run db-init           # crée la base SQLite locale + données de démo
flask --app run run --debug
```

L'API écoute par défaut sur `http://127.0.0.1:5000`.

Comptes de démo créés par `db-init` :

| Email | Mot de passe | Rôle |
|---|---|---|
| alice@example.com | password123 | user |
| bob@example.com | password123 | user |
| admin@example.com | password123 | admin |

## Structure

```
app/
  __init__.py        # application factory (create_app)
  config.py          # configuration — à durcir (Exercice 6)
  extensions.py      # instances des extensions Flask
  models.py           # modèles SQLAlchemy (User, Project, Task)
  blueprints/
    auth.py           # /auth/register, /auth/login — à sécuriser (Exercice 2)
    users.py           # /users/<id> — mass assignment à corriger (Exercice 4)
    tasks.py            # /tasks, /tasks/<id> — BOLA à corriger (Exercice 3)
    admin.py             # /admin/users — BFLA à corriger (Exercice 3)
tests/
  conftest.py           # fixtures pytest de base
```

## Où en est ce dépôt (avant les exercices)

- ❌ Authentification par email/mot de passe envoyés à chaque requête, aucun token.
- ❌ Aucune vérification de propriétaire sur `/tasks/<id>`.
- ❌ `/admin/users` accessible à n'importe quel utilisateur authentifié.
- ❌ `PUT /users/<id>` accepte n'importe quel champ, y compris `role`.
- ❌ `debug=True`, CORS ouvert à `*`, aucun rate limiting.
- ❌ Secrets en dur dans `config.py`.

Chaque point sera corrigé dans l'exercice correspondant — voir le cahier
d'exercices. Le dossier `bonus-docker/` contient un `Dockerfile` et un
`docker-compose.yml` **à compléter** à l'Exercice 9.
