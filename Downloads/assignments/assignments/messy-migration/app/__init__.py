from flask import Flask
from app.routes.users import users_bp

def create_app():
    app = Flask(__name__)
    app.register_blueprint(users_bp)
    
    @app.route('/')
    def home():
        return "User Management System (Refactored)"
    
    return app
