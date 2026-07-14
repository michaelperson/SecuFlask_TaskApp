from functools import wraps
from flask import abort
from flask_jwt_extended import (
    verify_jwt_in_request, 
    get_jwt,
    get_jwt_identity )

def owner_required (localRessource): #dans mon cas, la ressource = task

    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            #Est-ce que j'ai un jwt sinon tu dégage!
            verify_jwt_in_request()
            #exécuter la fonction de récup de la ressource 
            ressource= localRessource(**kwargs)
            identity = get_jwt_identity()  
            claims = get_jwt()
            print(ressource.owner_id)
            print(str(identity))
            is_owner = str(ressource.owner_id)== str(identity)
            is_admin = claims.get("role")== "admin"
            if not (is_owner or is_admin):
                abort(403, description="Vous ne pouvez pas effectuer l'action")
            return fn(ressource,*args, **kwargs)
        return wrapper
    return decorator


def roles_required (*roles):
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            verify_jwt_in_request()
            #récupérer les claims (jetons)
            claims = get_jwt()
            print(claims)
            if claims.get("role") not in roles:
                abort(403,description="Tu as pas le rôle adéquat!")
            return fn(*args, **kwargs)  
        return wrapper
    return decorator  
            
    