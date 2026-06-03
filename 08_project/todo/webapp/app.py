from flask import Flask
from flask_login import LoginManager
from flask_bcrypt import Bcrypt
from datetime import timedelta
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()
bcrypt = Bcrypt()

def init_app():
    app = Flask(__name__, template_folder='templates', static_folder="static", static_url_path='/')
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///./todo_app.db'
    db.init_app(app)
    app.secret_key = "kajsiewrupoqiw37948712ijnsdmfjaomsvsdkureoKJOAhKJIIOlkjslda"

    app.permanent_session_lifetime = timedelta(days=90)
    login_manager = LoginManager()
    login_manager.init_app(app)

    from webapp.blueprints.auth.models import Users
    @login_manager.user_loader
    def load_user(uid):
        return Users.query.get(uid)

    from webapp.blueprints.core.routes import core
    from webapp.blueprints.auth.routes import auth
    from webapp.blueprints.todo.routes import todo
    app.register_blueprint(core, url_prefix='/')
    app.register_blueprint(auth, url_prefix='/auth')
    app.register_blueprint(todo, url_prefix='/todo')



    migrate = Migrate()
    migrate.init_app(app, db)

    return app