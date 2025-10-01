# Controladores (controllers/*.py)
# app/controllers/turma_controller.py

from app.models.turma import Turma
from app.db import db
from flask import request, jsonify

def get_turmas():
    turmas = Turma.query.all()
    return jsonify([{
        "id": t.id,
        "descricao": t.descricao,
        "professor_id": t.professor_id,
        "ativo": t.ativo
    } for t in turmas])

def get_turma(turma_id):
    turma = Turma.query.get_or_404(turma_id)
    return jsonify({
        "id": turma.id,
        "descricao": turma.descricao,
        "professor_id": turma.professor_id,
        "ativo": turma.ativo
    })

def create_turma():
    data = request.get_json()
    novo = Turma(
        descricao=data['descricao'],
        professor_id=data['professor_id'],
        ativo=data.get('ativo', True)
    )
    db.session.add(novo)
    db.session.commit()
    return jsonify({"id": novo.id}), 201

def update_turma(turma_id):
    turma = Turma.query.get_or_404(turma_id)
    data = request.get_json()
    turma.descricao = data.get('descricao', turma.descricao)
    turma.professor_id = data.get('professor_id', turma.professor_id)
    turma.ativo = data.get('ativo', turma.ativo)
    db.session.commit()
    return jsonify({"message": "Atualizado com sucesso!"})

def delete_turma(turma_id):
    turma = Turma.query.get_or_404(turma_id)
    db.session.delete(turma)
    db.session.commit()
    return jsonify({"message": "Deletado com sucesso!"})


