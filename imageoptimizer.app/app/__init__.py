from flask import Flask


def create_app():
    app = Flask(__name__)
    
    # Cargar configuración desde instance/config.py
    app.config.from_pyfile('../instance/config.py', silent=True)
    
    # Registrar rutas
    from app import routes
    app.register_blueprint(routes.bp)
    
    return app
