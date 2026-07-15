# Exercice 9.1 - Inscription valide :

Envoyer un post sur /auth/register avec un email et mdp valides.

Vérifiez uniquement :
- statut code == 201
- email reçu == email envoyé.

---

# Exercice 9.2 - MDP invalidae

Créez un utilisateur, puis tentez de vous connecter avec un mauvais mdp.

Vérifier le statut qui doit être 401;

---

# Exercice 10.1 - Mauvais rôle

Mockez dans "app.security" :

- "verify_jwt_in_request"
- "get_jwt" avec "{"role": "user"}"

Portégez une petite fonction avec votre "@roles_required("admin")" et vérifiez qu'elle lève bien une erreur 403.

---

# Exercice 11.1 - BOLA

Préparez :

- Un propriétaire
- Un autre utilisateur
- Une tâche appartant au propriétaire
- le token de l'autre utilisateur?

Appelez GET /TASK/ID avec ce token et vérifiez uniquement que le statut est 403

---

# Exercice 12.1 - Connexion E2E


Avec requests et une API réellement démarrée :

1. Inscrivez un utilisateur avec une adresse unique
2. Connectez cet utilisateur
3. Vérifiez le statut 200 et la présence du access_token

Le test s'arrête après la connexion. Il ne crée aucune tâche !