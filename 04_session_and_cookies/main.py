from flask import Flask, render_template, url_for, redirect, session, request, make_response

app = Flask('__name__')
app.secret_key = "lkajlnvqu49058fjskjdhfqnewiu4"

@app.route('/')
def home():
    return render_template("message.html", message="")

# SESSION
@app.route('/set-session')
def set_session():
    session['username'] = 'guest 1'
    session['password'] = 'password123'
    print(session, type(session))  
    return render_template('message.html', message="session data set")

@app.route('/get-session')
def get_session():
    if 'username' in session.keys() and 'password' in session.keys():    
        username,password = session['username'],session['password']
        return render_template('message.html',message=f"username: {username} password: {password}")
    else:
        return render_template("message.html", message="no found session")

@app.route('/clear-session')
def clear_session():
    session.clear()
    #session.pop('password')
    return render_template('message.html', message="session cleared")

# COOKIES
@app.route('/set-cookie')
def set_cookie():
    response = make_response(render_template("message.html", message="cookie set"))
    response.set_cookie("cookie_name","cookie_value")
    return response

@app.route('/get-cookie')
def get_cookie():
    cookie_value = request.cookies['cookie_name']
    if not cookie_value:
        return render_template("message.html", message="cookie not found")
    else:
        return render_template("message.html", message=f"cookie value: {cookie_value}")

@app.route('/clear-cookie')
def clear_cookie():
    response = make_response(render_template("message.html", message="cookie cleared"))
    response.delete_cookie("cookie_name")
    return response

@app.route('/expire-cookie')
def expire_cookie():
    response = make_response(render_template("message.html", message="expire cookie set"))
    response.set_cookie("login_cookie","cookie value", max_age=10)
    return response

app.run(port=8080, debug=True)