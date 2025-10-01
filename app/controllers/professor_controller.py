# Controladores (controllers/*.py)
# app/controllers/professor_controller.py

from app.models.professor import Professor
from app.db import db
from flask import request, jsonify

def get_professores():
    professores = Professor.query.all()
    return jsonify([{
        "id": p.id,
        "nome": p.nome,
        "idade": p.idade,
        "materia": p.materia,
        "observacoes": p.observacoes
        } for p in professores])


def get_professor(professor_id):
    professor = Professor.query.get_or_404(professor_id)
    return jsonify({
        "id": professor.id,
        "nome": professor.nome,
        "idade": professor.idade,
        "materia": professor.materia,
        "observacoes": professor.observacoes
        })

def create_professor():
    data = request.get_json()
    novo = Professor(
        nome=data['nome'],
        idade=data['idade'],
        materia=data['materia'],
        observacoes=data.get('observacoes')
    )
    db.session.add(novo)
    db.session.commit()
    return jsonify({"id": novo.id}), 201

def update_professor(professor_id):
    professor = Professor.query.get_or_404(professor_id)
    data = request.get_json()
    professor.nome = data.get('nome', professor.nome)
    professor.idade = data.get('idade', professor.idade)
    professor.materia = data.get('materia', professor.materia)
    professor.observacoes = data.get('observacoes', professor.observacoes)
    db.session.commit()
    return jsonify({"message": "Atualizado com sucesso"})

def delete_professor(professor_id):
    professor = Professor.query.get_or_404(professor_id)
    db.session.delete(professor)
    db.session.commit()
    return jsonify({"message": "Deletado com sucesso!"})