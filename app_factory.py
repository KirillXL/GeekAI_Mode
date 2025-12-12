# app_factory.py
from flask import Flask
from config import Config
from app import register_routes

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # регистрируем маршруты вынесенные в app.py
    register_routes(app)

    return app
