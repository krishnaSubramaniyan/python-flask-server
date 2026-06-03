from flask import render_template, url_for, redirect, request

def routes(app,db):
    from models import Person
    @app.route('/')
    def home():
        return render_template('index.html')

    @app.route('/insert-person', methods=['get','post'])
    def insert_person():
        if request.method == 'GET':
            return render_template('insert_person.html')
        elif request.method == 'POST':
            name,age,job = request.form.get("username"),request.form.get("age"),request.form.get("job")
            person = Person(name=name,age=age,job=job)
            db.session.add(person)
            db.session.commit()
            return redirect(url_for("home"))

    @app.route('/view-person', methods=['get','delete'])
    def view_person():
        res = Person.query.all()
        return render_template("view_person.html",persons=res)

    @app.route('/delete-person/<pid>', methods=['delete'])
    def delete_person(pid):
        Person.query.filter(Person.pid == pid).delete()
        db.session.commit()
        return redirect(url_for("view_person"))

