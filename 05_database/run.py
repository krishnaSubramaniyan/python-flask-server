from app import init_app

flask_app = init_app()

flask_app.run(port=8080,debug=True);