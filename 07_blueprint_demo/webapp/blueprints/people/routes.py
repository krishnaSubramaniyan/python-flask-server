from flask import Blueprint, url_for, redirect, request, render_template

from webapp.app import db
from webapp.blueprints.people.models import Person

people = Blueprint('people', __name__, template_folder="templates")

@people.route('/')
def index():
    people_list = Person.query.all()
    return render_template('people/people.html', people_list=people_list)

@people.route('/create', methods=['get', 'post'])
def create_person():
    if request.method == 'GET':
        return render_template('people/create_people.html')
    elif request.method == 'POST':
        name = request.form.get('name')
        age = request.form.get('age')
        job = request.form.get('job')

        person = Person(name=name, age=age, job=job)
        db.session.add(person)
        db.session.commit()
        return redirect(url_for('people.index'))
