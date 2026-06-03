from flask import Flask,render_template,request,redirect,url_for

app = Flask(__name__)

@app.route('/',methods=["get"])
def index():
    return render_template("forms.html")

@app.route('/login',methods=["get","post"])
def login():
    username = request.form.get('username')
    password = request.form.get('password')
    if username and password:
     return f"username = {username}<br>password = {password}<br>Success", 200
    else:
        return "Fails"


@app.route('/upload_excel_file',methods=["get"])
def upload_excel_file():
    return render_template("upload_excel_file.html")

import pandas as pd
@app.route('/output_excel_file',methods=["get","post"])
def output_excel():
    file = request.files['file']
    if file.content_type == 'text/plain':
        return file.read().decode()
    elif file.content_type == 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' or file.content_type == 'application/vnd.ms-excel':
        content = pd.read_excel(file)
        return content.to_html()
    
    
app.run(port=8000, debug=True)