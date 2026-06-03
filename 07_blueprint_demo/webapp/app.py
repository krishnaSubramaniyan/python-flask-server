from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()


def init_app():
    app = Flask(__name__, template_folder="templates")
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///./blueprints.db'

    db.init_app(app)
    migrate = Migrate(app,db)

    from webapp.blueprints.core.routes import core
    from webapp.blueprints.todo.routes import todos
    from webapp.blueprints.people.routes import people
    app.register_blueprint(core, url_prefix='/')
    app.register_blueprint(todos, url_prefix='/todo')
    app.register_blueprint(people, url_prefix='/people')

    return app