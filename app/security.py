from functools import wraps
from flask import abort
from datetime import datetime
from flask_jwt_extended import (
    verify_jwt_in_request, 
    get_jwt,
    get_jwt_identity )
from .models import User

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
            
    
#UN décorateur autorisant l'accès entre 14 et 18h
# + un petit truc fun
def timeControl_deco():
    def decorator(fn):
        wraps(fn)
        def wrapper(*args,**kwargs):
            #est-ce que je suis connecté ?
            verify_jwt_in_request()
            #est qu'on est bien entre 14 et 18h
            #1 - avoir l'h ?
            heure = datetime.now().hour 

            if heure <14 or heure>18:
                abort(418,"Repasse entre 14 et 18h!")
            #est-ce que tu possède un mail avec minimum 1 e
            # et minimum 5 lettres avant le @ ?
            #récupération du mail
            mail = User.query.get_or_404(get_jwt_identity()).email
            
            tableau = mail.split("@")
            avantarobase = tableau[0]
            if(not "e" in avantarobase):
                abort(418, "T'as pas de e dans ton mail!!!")
            if(len(avantarobase)<5):
                abort(418, "La taille compte - 5 caractères")

            return fn(*args, **kwargs)
        return wrapper
    return decorator