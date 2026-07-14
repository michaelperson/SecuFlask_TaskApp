import json

from flask import Blueprint, jsonify, Response
from ..openapi_spec import OPENAPI_SPEC

docs_bp = Blueprint("docs", __name__)

# Config Scalar : sélectionne le schéma bearerAuth par défaut et garde le
# token saisi en mémoire (localStorage) entre deux rechargements de page,
# pratique en salle de formation.
_SCALAR_CONFIG = {
    "theme": "purple",
    "persistAuth": True,
    "authentication": {"preferredSecurityScheme": "bearerAuth"},
}


@docs_bp.get("/openapi.json")
def openapi_json():
    return jsonify(OPENAPI_SPEC)


@docs_bp.get("/docs")
def scalar_ui():
    config_json = json.dumps(_SCALAR_CONFIG)
    html = f"""<!doctype html>
<html lang="fr">
  <head>
    <title>TaskFlow API — Documentation interactive</title>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
  </head>
  <body>
    <script
      id="api-reference"
      data-url="/openapi.json"
      data-configuration='{config_json}'
    ></script>
    <script src="https://cdn.jsdelivr.net/npm/@scalar/api-reference"></script>
  </body>
</html>"""
    return Response(html, mimetype="text/html")
