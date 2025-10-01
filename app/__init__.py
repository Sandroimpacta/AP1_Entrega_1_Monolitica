# app/__init__.py

from flask import Flask
from app.db import db
from app.config import Config
from app.routes.professor_routes import professor_bp
from app.routes.turma_routes import turma_bp
from app.routes.aluno_routes import aluno_bp
from flasgger import Swagger  # 👈 Adiciona isso
from flasgger.utils import swag_from

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)

    with app.app_context():
        db.create_all()

    # Register Blueprints
    app.register_blueprint(professor_bp, url_prefix='/api/professores')
    app.register_blueprint(turma_bp, url_prefix='/api/turmas')
    app.register_blueprint(aluno_bp, url_prefix='/api/alunos')

    # Swagger docs
    # Swagger(app)  # 👈 Inicializa o Swagger
    Swagger(app, template_file='swagger.yaml')

    @app.route("/")
    def index():
        return {"message": "API Escola Flask rodando. Use /api/professores, /api/turmas ou /api/alunos"}, 200

    return app


