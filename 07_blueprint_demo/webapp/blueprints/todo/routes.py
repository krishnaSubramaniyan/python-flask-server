from flask import render_template, request, url_for, redirect, Blueprint

from webapp.app import db
from webapp.blueprints.todo.models import Todo

todos = Blueprint('todos', __name__, template_folder='templates')

@todos.route('/')
def index():
    todo = Todo.query.all()
    return render_template('todo/index.html', todos=todo)

@todos.route('/create', methods=['get', 'post'])
def create_todo():
    if request.method == 'GET':
        return render_template('todo/create_todo.html')
    elif request.method == 'POST':
        title = request.form.get('title')
        desc = request.form.get('description')
        done = True if request.form.keys() else None
        description = desc if desc != '' else None

        todo = Todo(title=title, description=description, done=done)
        db.session.add(todo)
        db.session.commit()

        return redirect(url_for('todos.index'))
