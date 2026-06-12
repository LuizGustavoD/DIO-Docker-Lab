from flask import Flask
from config.config import App_Config
from routes.main_route import main_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(App_Config())
    app.register_blueprint(main_bp, url_prefix='/alunos')

    return app



