from webapp.app import init_app

flask_app = init_app()

if __name__ == "__main__":
    flask_app.run(port="8080",debug=True)
