from flask import Flask
from app.config import Config
from app.extensions import db, migrate, login_manager

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    # Register blueprints
    from app.routes.main import main_bp
    from app.routes.child import child_bp
    from app.routes.parent import parent_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(child_bp, url_prefix='/child')
    app.register_blueprint(parent_bp, url_prefix='/parent')

    # Create database tables
    with app.app_context():
        from app.models.models import User, Session, Activity   # Direct import
        db.create_all()

    return app

@login_manager.user_loader
def load_user(user_id):
    from app.models.models import User
    return db.session.get(User, int(user_id))