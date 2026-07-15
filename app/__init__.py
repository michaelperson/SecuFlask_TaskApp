import click
from flask import Flask
from .config import get_config
from .extensions import db, cors, jwt, limiter
from datetime import datetime

def create_app(env="development"):
    app = Flask(__name__)
    app.config.from_object(get_config(env))



    #JWT
    jwt.init_app(app)
    limiter.init_app(app)

    db.init_app(app)
    cors.init_app(app, resources={r"/*": {"origins": app.config["ALLOWED_ORIGINS"]}})

    from .blueprints.auth import auth_bp
    from .blueprints.users import users_bp
    from .blueprints.tasks import tasks_bp
    from .blueprints.admin import admin_bp
    from .blueprints.docs import docs_bp

    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(users_bp, url_prefix="/users")
    app.register_blueprint(tasks_bp, url_prefix="/tasks")
    app.register_blueprint(admin_bp, url_prefix="/admin")
    app.register_blueprint(docs_bp)  # /docs (Scalar UI) + /openapi.json

    @app.cli.command("db-init")
    def db_init():
        """Crée les tables et insère des données de démonstration."""
        from .models import User

        with app.app_context():
            db.create_all()
            if not User.query.filter_by(email="admin@example.com").first():
                alice = User(email="alice@example.com", role="user")
                alice.set_password("password123")
                bob = User(email="bob@example.com", role="user")
                bob.set_password("password123")
                admin = User(email="admin@example.com", role="admin")
                admin.set_password("password123")
                db.session.add_all([alice, bob, admin])
                db.session.commit()
                click.echo("Base initialisée avec 3 comptes de démonstration.")
            else:
                click.echo("Base déjà initialisée.")

    return app
