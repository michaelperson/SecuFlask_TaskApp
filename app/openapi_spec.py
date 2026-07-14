"""Spécification OpenAPI 3.0 de TaskFlow API.

Sert de source pour l'UI Scalar (voir blueprints/docs.py). Décrit le
comportement RÉEL du code à l'instant T (y compris les endpoints non
protégés) afin que les étudiants voient exactement ce qu'ils testent —
les ⚠️ signalent les points travaillés dans les exercices suivants.
"""

OPENAPI_SPEC = {
    "openapi": "3.0.3",
    "info": {
        "title": "TaskFlow API",
        "version": "0.1.0",
        "description": (
            "API de gestion de tâches — projet fil rouge de la formation "
            "« Sécuriser et déployer une API Flask ».\n\n"
            "Cliquez sur le cadenas 🔒 d'un endpoint protégé, collez un "
            "`access_token` obtenu via `POST /auth/login`, et testez "
            "directement depuis cette page (sans Postman)."
        ),
    },
    "servers": [{"url": "/", "description": "Serveur courant"}],
    "tags": [
        {"name": "Auth", "description": "Inscription, connexion, refresh du token JWT"},
        {"name": "Users", "description": "⚠️ Non protégé pour le moment (Exercice 4)"},
        {"name": "Tasks", "description": "Gestion des tâches"},
        {"name": "Admin", "description": "Réservé au rôle admin"},
    ],
    "components": {
        "securitySchemes": {
            "bearerAuth": {
                "type": "http",
                "scheme": "bearer",
                "bearerFormat": "JWT",
                "description": "Collez ici l'`access_token` (ou `refresh_token` pour /auth/refresh) renvoyé par /auth/login.",
            }
        },
        "schemas": {
            "User": {
                "type": "object",
                "properties": {
                    "id": {"type": "integer", "example": 1},
                    "email": {"type": "string", "format": "email", "example": "alice@example.com"},
                    "role": {"type": "string", "enum": ["user", "admin"], "example": "user"},
                    "password_hash": {
                        "type": "string",
                        "description": "⚠️ Ne devrait pas être exposé par l'API (Exercice 4).",
                    },
                },
            },
            "Task": {
                "type": "object",
                "properties": {
                    "id": {"type": "integer", "example": 1},
                    "title": {"type": "string", "example": "Préparer le support de formation"},
                    "description": {"type": "string", "nullable": True},
                    "status": {"type": "string", "example": "todo"},
                    "owner_id": {"type": "integer", "example": 1},
                    "project_id": {"type": "integer", "nullable": True},
                },
            },
            "RegisterRequest": {
                "type": "object",
                "required": ["email", "password"],
                "properties": {
                    "email": {"type": "string", "format": "email"},
                    "password": {"type": "string", "format": "password"},
                    "role": {
                        "type": "string",
                        "enum": ["user", "admin"],
                        "description": "⚠️ Accepté tel quel depuis le client (pas de contrôle serveur).",
                    },
                },
            },
            "LoginRequest": {
                "type": "object",
                "required": ["email", "password"],
                "properties": {
                    "email": {"type": "string", "format": "email", "example": "alice@example.com"},
                    "password": {"type": "string", "format": "password", "example": "password123"},
                },
            },
            "LoginResponse": {
                "type": "object",
                "properties": {
                    "message": {"type": "string", "example": "Connecté"},
                    "user": {"$ref": "#/components/schemas/User"},
                    "access_token": {"type": "string"},
                    "refresh_token": {"type": "string"},
                },
            },
            "RefreshResponse": {
                "type": "object",
                "properties": {"access_token": {"type": "string"}},
            },
            "TaskCreateRequest": {
                "type": "object",
                "properties": {
                    "title": {"type": "string"},
                    "description": {"type": "string", "nullable": True},
                    "owner_id": {
                        "type": "integer",
                        "description": "⚠️ Fourni par le client, aucune vérification (Exercice 4).",
                    },
                    "project_id": {"type": "integer", "nullable": True},
                },
            },
            "TaskUpdateRequest": {
                "type": "object",
                "properties": {
                    "title": {"type": "string"},
                    "description": {"type": "string", "nullable": True},
                    "status": {"type": "string"},
                },
            },
            "UserUpdateRequest": {
                "type": "object",
                "description": "⚠️ Mass assignment : tout champ correspondant à un attribut du modèle est appliqué tel quel, y compris `role` (Exercice 4).",
                "additionalProperties": True,
                "example": {"email": "alice2@example.com"},
            },
            "Error": {
                "type": "object",
                "properties": {"error": {"type": "string"}},
            },
        },
    },
    "paths": {
        "/auth/register": {
            "post": {
                "tags": ["Auth"],
                "summary": "Créer un compte",
                "requestBody": {
                    "required": True,
                    "content": {"application/json": {"schema": {"$ref": "#/components/schemas/RegisterRequest"}}},
                },
                "responses": {
                    "201": {
                        "description": "Compte créé",
                        "content": {"application/json": {"schema": {"$ref": "#/components/schemas/User"}}},
                    },
                    "400": {
                        "description": "Email déjà utilisé",
                        "content": {"application/json": {"schema": {"$ref": "#/components/schemas/Error"}}},
                    },
                },
            }
        },
        "/auth/login": {
            "post": {
                "tags": ["Auth"],
                "summary": "Se connecter — obtenir un access_token / refresh_token",
                "requestBody": {
                    "required": True,
                    "content": {"application/json": {"schema": {"$ref": "#/components/schemas/LoginRequest"}}},
                },
                "responses": {
                    "200": {
                        "description": "Connecté",
                        "content": {"application/json": {"schema": {"$ref": "#/components/schemas/LoginResponse"}}},
                    },
                    "401": {
                        "description": "Identifiants invalides",
                        "content": {"application/json": {"schema": {"$ref": "#/components/schemas/Error"}}},
                    },
                },
            }
        },
        "/auth/refresh": {
            "post": {
                "tags": ["Auth"],
                "summary": "Rafraîchir l'access_token",
                "description": "Nécessite un **refresh_token** (pas un access_token) dans le cadenas 🔒.",
                "security": [{"bearerAuth": []}],
                "responses": {
                    "200": {
                        "description": "Nouveau token",
                        "content": {"application/json": {"schema": {"$ref": "#/components/schemas/RefreshResponse"}}},
                    },
                    "401": {"description": "Token invalide, expiré, ou de type access au lieu de refresh"},
                },
            }
        },
        "/users/{user_id}": {
            "get": {
                "tags": ["Users"],
                "summary": "Consulter un utilisateur",
                "description": "⚠️ Non protégé actuellement : accessible sans token (Exercice 4).",
                "parameters": [{"name": "user_id", "in": "path", "required": True, "schema": {"type": "integer"}}],
                "responses": {
                    "200": {
                        "description": "Utilisateur trouvé",
                        "content": {"application/json": {"schema": {"$ref": "#/components/schemas/User"}}},
                    },
                    "404": {"description": "Introuvable"},
                },
            },
            "put": {
                "tags": ["Users"],
                "summary": "Mettre à jour un utilisateur",
                "description": "⚠️ Non protégé + mass assignment : n'importe quel champ (y compris `role`) est appliqué tel quel (Exercice 4).",
                "parameters": [{"name": "user_id", "in": "path", "required": True, "schema": {"type": "integer"}}],
                "requestBody": {
                    "required": True,
                    "content": {"application/json": {"schema": {"$ref": "#/components/schemas/UserUpdateRequest"}}},
                },
                "responses": {
                    "200": {
                        "description": "Utilisateur mis à jour",
                        "content": {"application/json": {"schema": {"$ref": "#/components/schemas/User"}}},
                    },
                    "404": {"description": "Introuvable"},
                },
            },
        },
        "/tasks": {
            "get": {
                "tags": ["Tasks"],
                "summary": "Lister toutes les tâches",
                "description": "⚠️ Non protégé actuellement : renvoie les tâches de tous les utilisateurs, sans authentification.",
                "responses": {
                    "200": {
                        "description": "Liste des tâches",
                        "content": {"application/json": {"schema": {"type": "array", "items": {"$ref": "#/components/schemas/Task"}}}},
                    }
                },
            },
            "post": {
                "tags": ["Tasks"],
                "summary": "Créer une tâche",
                "description": "⚠️ Non protégé, `owner_id` fourni par le client (Exercice 4).",
                "requestBody": {
                    "required": True,
                    "content": {"application/json": {"schema": {"$ref": "#/components/schemas/TaskCreateRequest"}}},
                },
                "responses": {
                    "201": {
                        "description": "Tâche créée",
                        "content": {"application/json": {"schema": {"$ref": "#/components/schemas/Task"}}},
                    }
                },
            },
        },
        "/tasks/{task_id}": {
            "get": {
                "tags": ["Tasks"],
                "summary": "Consulter une tâche (owner ou admin)",
                "security": [{"bearerAuth": []}],
                "parameters": [{"name": "task_id", "in": "path", "required": True, "schema": {"type": "integer"}}],
                "responses": {
                    "200": {
                        "description": "Tâche trouvée",
                        "content": {"application/json": {"schema": {"$ref": "#/components/schemas/Task"}}},
                    },
                    "401": {"description": "Token manquant ou invalide"},
                    "403": {"description": "Ni propriétaire, ni admin"},
                    "404": {"description": "Introuvable"},
                },
            },
            "put": {
                "tags": ["Tasks"],
                "summary": "Mettre à jour une tâche (owner ou admin)",
                "security": [{"bearerAuth": []}],
                "parameters": [{"name": "task_id", "in": "path", "required": True, "schema": {"type": "integer"}}],
                "requestBody": {
                    "required": True,
                    "content": {"application/json": {"schema": {"$ref": "#/components/schemas/TaskUpdateRequest"}}},
                },
                "responses": {
                    "200": {
                        "description": "Tâche mise à jour",
                        "content": {"application/json": {"schema": {"$ref": "#/components/schemas/Task"}}},
                    },
                    "401": {"description": "Token manquant ou invalide"},
                    "403": {"description": "Ni propriétaire, ni admin"},
                    "404": {"description": "Introuvable"},
                },
            },
            "delete": {
                "tags": ["Tasks"],
                "summary": "Supprimer une tâche (owner ou admin)",
                "security": [{"bearerAuth": []}],
                "parameters": [{"name": "task_id", "in": "path", "required": True, "schema": {"type": "integer"}}],
                "responses": {
                    "204": {"description": "Supprimée"},
                    "401": {"description": "Token manquant ou invalide"},
                    "403": {"description": "Ni propriétaire, ni admin"},
                    "404": {"description": "Introuvable"},
                },
            },
        },
        "/admin/users": {
            "get": {
                "tags": ["Admin"],
                "summary": "Lister tous les utilisateurs (admin uniquement)",
                "security": [{"bearerAuth": []}],
                "responses": {
                    "200": {
                        "description": "Liste des utilisateurs",
                        "content": {"application/json": {"schema": {"type": "array", "items": {"$ref": "#/components/schemas/User"}}}},
                    },
                    "401": {"description": "Token manquant ou invalide"},
                    "403": {"description": "Rôle insuffisant"},
                },
            }
        },
    },
}
