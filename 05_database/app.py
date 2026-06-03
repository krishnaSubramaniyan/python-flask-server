from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from route import routes

db = SQLAlchemy()

def init_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///./person.db'
    db.init_app(app)
    routes(app,db)
    migrate = Migrate(app, db)

    return app

