from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask import Flask, url_for, redirect
from flask_login import LoginManager
from flask_bcrypt import Bcrypt
from routes import register_routes

db = SQLAlchemy()

def init_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = 'sqlite:///./users.db'
    db.init_app(app)

    app.secret_key = "APP SECRET KEY"

    login_manager = LoginManager()
    login_manager.init_app(app)

    from models import Users

    @login_manager.user_loader
    def load_user(uid):
        return Users.query.get(uid)

    @login_manager.unauthorized_handler
    def unauthorized_calls():
        return "custom behavier";

    bcrypt = Bcrypt()

    #ROUTES
    register_routes(app, db, bcrypt)


    migrate = Migrate()
    migrate.init_app(app, db)

    return app
