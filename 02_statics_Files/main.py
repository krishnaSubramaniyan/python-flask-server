from flask import Flask, render_template
app = Flask(__name__, static_folder='static', static_url_path='/')


@app.route('/')
def home():
    return "<img src='/assets/duck.jpg'>"

@app.route('/duck')
def duckImage():
    return render_template("home.html")


app.run( port=8080, debug=True)