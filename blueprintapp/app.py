from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from blueprintapp.extensions import login_manager
from blueprintapp.extensions import bcrypt


db = SQLAlchemy()
migrate = Migrate()

from blueprintapp.core.user_model import User
from blueprintapp.extensions import login_manager

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

def create_app():
    app = Flask(__name__, template_folder='templates')
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///bd_equipo.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'mi_clave_secreta_2026'
    
    db.init_app(app)
    migrate.init_app(app,db)
    login_manager.init_app(app)
    bcrypt.init_app(app)
    
    
    #1. importacion del blueprint
    from blueprintapp.miembros.routes import bp_miembro
    from blueprintapp.core.routes import bp_core
    from blueprintapp.tareas.routes import bp_tarea
    from blueprintapp.auth import auth
    
    #2. registrar el blueprint(para cada modulo)
    app.register_blueprint(bp_miembro,url_prefix="/miembros")
    app.register_blueprint(bp_core,url_prefix="/")
    app.register_blueprint(bp_tarea,url_prefix="/tareas")
    app.register_blueprint(auth)
    
    
    return app