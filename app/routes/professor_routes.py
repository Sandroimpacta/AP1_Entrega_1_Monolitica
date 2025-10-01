# app/routes/professor_routes.py

from flask import Blueprint
from app.controllers import professor_controller

professor_bp = Blueprint('professores', __name__)

professor_bp.route('/', methods=['GET'])(professor_controller.get_professores)
professor_bp.route('/<int:professor_id>', methods=['GET'])(professor_controller.get_professor)
professor_bp.route('/', methods=['POST'])(professor_controller.create_professor)
professor_bp.route('/<int:professor_id>', methods=['PUT'])(professor_controller.update_professor)
professor_bp.route('/<int:professor_id>', methods=['DELETE'])(professor_controller.delete_professor)
