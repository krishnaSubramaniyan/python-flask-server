from flask import Blueprint, url_for, redirect, request, render_template, abort
from flask_login import current_user
from webapp.app import db
from webapp.blueprints.todo.models import Todo


todo = Blueprint('todo', __name__, template_folder="templates")

@todo.route('todo-list', methods=["get", "post","patch","delete"])
def todo_list():
    if request.method == 'GET':
        todos = Todo.query.filter(Todo.uid == current_user.uid).all()
        print("todos: ",todos)
        return render_template("todo/todos.html", todos=todos)
    elif request.method == 'POST':
        title = request.form.get("title")
        user_todo = Todo(uid=current_user.uid, taskname=title)
        db.session.add(user_todo)
        db.session.commit()
        return redirect(url_for('todo.todo_list'))



@todo.route('/update-status/<taskid>', methods=["get","patch"])
def update_task_status(taskid):
    task = Todo.query.filter(Todo.tid == taskid).first()
    if task.uid == current_user.uid:
        task.taskstatus = "Done" if task.taskstatus == "Pending" else "Pending"
        db.session.commit()
        return redirect(url_for("todo.todo_list"),200)
    else:
        abort(403)


@todo.route('/delete-task/<taskid>', methods=["delete"])
def delete_task(taskid):
    task = Todo.query.get_or_404(taskid)
    if task.uid == current_user.uid:
        db.session.delete(task)
        db.session.commit()
        return redirect(url_for("todo.todo_list"),200)
    else:
        abort(403)

