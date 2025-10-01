# Controladores (controllers/*.py)
# app/controllers/aluno_controller.py

from flask import request, jsonify
from app.models.aluno import Aluno
from app.db import db

def get_alunos():
    alunos = Aluno.query.all()
    return jsonify([{
        "id": a.id,
        "nome": a.nome,
        "idade": a.idade,
        "turma_id": a.turma_id,
        "data_nascimento": a.data_nascimento.isoformat(),
        "nota_primeiro_semestre": a.nota_primeiro_semestre,
        "nota_segundo_semestre": a.nota_segundo_semestre,
        "media_final": a.media_final
    } for a in alunos])

def get_aluno(aluno_id):
    aluno = Aluno.query.get_or_404(aluno_id)
    return jsonify({
        "id": aluno.id,
        "nome": aluno.nome,
        "idade": aluno.idade,
        "turma_id": aluno.turma_id,
        "data_nascimento": aluno.data_nascimento.isoformat(),
        "nota_primeiro_semestre": aluno.nota_primeiro_semestre,
        "nota_segundo_semestre": aluno.nota_segundo_semestre,
        "media_final": aluno.media_final
    }) 

def create_aluno():
    data = request.get_json()
    novo = Aluno(
        nome = data['nome'],
        idade = data['idade'],
        turma_id = data['turma_id'],
        data_nascimento = data['data_nascimento'],
        nota_primeiro_semestre = data.get('nota_primeiro_semestre'),
        nota_segundo_semestre = data.get('nota_segundo_semestre'),
        media_final = data.get('media_final')
    )
    db.session.add(novo)
    db.session.commit()
    return jsonify({"id": novo.id}), 201

def update_aluno(aluno_id):
    aluno = Aluno.query.get_or_404(aluno_id)
    data = request.get_json()
    aluno.nome = data.get('nome', aluno.nome)
    aluno.idade = data.get('idade', aluno.idade)
    aluno.turma_id = data.get('turma_id', aluno.turma_id)
    aluno.data_nascimento = data.get('data_nascimento', aluno.data_nascimento)
    aluno.nota_primeiro_semestre = data.get('nota_primeiro_semestre', aluno.nota_primeiro_semestre)
    aluno.nota_segundo_semestre = data.get('nota_segundo_semestre', aluno.nota_segundo_semestre)
    aluno.media_final = data.get('media_final', aluno.media_final)
    db.session.commit()
    return jsonify({"message": "Atualizado com sucesso!"})

def delete_aluno(aluno_id):
    aluno = Aluno.query.get_or_404(aluno_id)
    db.session.delete(aluno)
    db.session.commit()
    return jsonify({"message": "Deletado com sucesso!"})