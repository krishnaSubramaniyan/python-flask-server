from flask import Blueprint, url_for, redirect, render_template, request
from flask_login import login_user, logout_user, current_user
from webapp.app import db, bcrypt
from webapp.blueprints.auth.models import Users


auth = Blueprint('auth', __name__, template_folder='templates')

@auth.route('/')
def index():
    return redirect(url_for('core.index'))

@auth.route('/login', methods=['get','post'])
def login():
    if request.method == 'GET':
        return render_template('auth/login.html')

    elif request.method == 'POST':
        username,password = request.form.get('username'), request.form.get('password')
        store_login =  True if request.form.get('keep_login') else False
        user = Users.query.filter( Users.username == username).first()
        if bcrypt.check_password_hash(user.password, password):
            print("login :",login_user(user,remember=store_login))
            return redirect(url_for('core.index'))
        else:
            return render_template("auth/login.html")


@auth.route('/signup', methods=['get', 'post'])
def signup():
    if request.method == 'GET':
        return render_template('auth/signup.html')
    elif request.method == 'POST':
        username,password = request.form.get("username"), request.form.get("password")
        store_login = True if request.form.get("keep_login") else False

        user = Users(username=username, password=bcrypt.generate_password_hash(password))
        db.session.add(user)
        db.session.commit()
        user = user.query.filter(Users.username == username).first()
        login_user(user,remember=store_login)
        return redirect(url_for('core.index'))


@auth.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('core.index'))

