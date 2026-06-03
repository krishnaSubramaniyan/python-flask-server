from flask import Flask,render_template
app = Flask(__name__)

@app.route('/')
def index():
    return render_template("index.html")

@app.template_filter('repater')
def repater(string:str, n:int):
    return string*n

app.run(port=8000, debug=True)