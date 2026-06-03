app.py    -> entire app
run.py    -> just run codes
models.py -> database class file
routes    -> all routes have app and db object

database commands
(before set this variable)
export FLASK_APP=run.py
(app initialization commands)
flask db init
(this command required for all database creation and modification)
flask db migrate
flask db upgrade
