# app/routes/turma_routes.py

from flask import Blueprint
from app.controllers import turma_controller

turma_bp = Blueprint('turmas', __name__)

turma_bp.route('/', methods=['GET'])(turma_controller.get_turmas)
turma_bp.route('/<int:turma_id>', methods=['GET'])(turma_controller.get_turma)
turma_bp.route('/', methods=['POST'])(turma_controller.create_turma)
turma_bp.route('/<int:turma_id>', methods=['PUT'])(turma_controller.update_turma)
turma_bp.route('/<int:turma_id>', methods=['DELETE'])(turma_controller.delete_turma)
