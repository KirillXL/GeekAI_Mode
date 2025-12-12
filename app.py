# app.py
from flask import render_template

def register_routes(app):

    @app.route('/')
    def auth():
        return render_template('auth.html')

    @app.route('/chat')
    def chat():
        return render_template('chat.html')

    @app.route('/admin')
    def admin():
        return render_template('admin.html')
