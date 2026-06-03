from flask import render_template, url_for, redirect, request
from flask_login import login_user, logout_user, current_user, login_required


def register_routes(app, db, bcrypt):
    from models import Users

    @app.template_filter()
    def get_user_firstname(name):
        return name.split('@')[0]

    @app.route('/', methods=['get'])
    def home():
            return render_template("index.html")


    @app.route('/signup',methods=["get","post"])
    def signup():
        if request.method == 'POST':
            username,password = request.form.get("username"),request.form.get("password")
            password_hash = bcrypt.generate_password_hash(password)
            user = Users(username=username, password=password_hash)
            db.session.add(user)
            db.session.commit()
            login_user(Users.query.filter(Users.username == username).first())
            return redirect(url_for("home"))
        else:
            return render_template("signup.html")


    @app.route('/login/', methods=["get", "post"])
    def login():
        if request.method == 'POST':
            username = request.form.get("username")
            password = request.form.get("password")
            user = Users.query.filter( Users.username == username).first()
            if bcrypt.check_password_hash(user.password,password):
                login_user(user)
                return redirect(url_for("home"))
            else:
                return render_template("login.html")
        else:
            return render_template('login.html')


    @app.route('/logout')
    def logout():
        logout_user()
        return redirect(url_for("home"))


    @app.route('/admin')
    @login_required
    def secret():
        if current_user.username == 'admin@flask.org':
            return "admin access datas"
        else:
            return redirect(url_for("home"))