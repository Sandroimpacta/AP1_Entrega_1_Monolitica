# app/routes/aluno_routes.py

from flask import Blueprint
from app.controllers import aluno_controller

aluno_bp = Blueprint('alunos', __name__)

aluno_bp.route('/', methods=['GET'])(aluno_controller.get_alunos)
aluno_bp.route('/<int:aluno_id>', methods=['GET'])(aluno_controller.get_aluno)
aluno_bp.route('/', methods=['POST'])(aluno_controller.create_aluno)
aluno_bp.route('/<int:aluno_id>', methods=['PUT'])(aluno_controller.update_aluno)
aluno_bp.route('/<int:aluno_id>', methods=['DELETE'])(aluno_controller.delete_aluno)
