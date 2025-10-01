from app import create_app, db
from app.models.professor import Professor
from app.models.turma import Turma
from app.models.aluno import Aluno
from datetime import date

app = create_app()

with app.app_context():
    # Apaga e recria as tabelas para atualizar o modelo
    db.drop_all()
    db.create_all()

    # Professores
    p1 = Professor(nome='Carlos Silva', idade=45, materia='Matemática', observacoes='Especialista em álgebra')
    p2 = Professor(nome='Ana Souza', idade=38, materia='História', observacoes='Foca em história do Brasil')

    db.session.add_all([p1, p2])
    db.session.commit()

    # Turmas (associando com professores)
    t1 = Turma(descricao='Turma A', professor_id=p1.id)
    t2 = Turma(descricao='Turma B', professor_id=p2.id)

    db.session.add_all([t1, t2])
    db.session.commit()

    # Alunos com notas
    a1 = Aluno(
        nome='João',
        idade=16,
        turma_id=t1.id,
        data_nascimento=date(2007, 5, 20),
        nota_primeiro_semestre=8.5,
        nota_segundo_semestre=7.0,
        media_final=7.75
    )

    a2 = Aluno(
        nome='Maria',
        idade=17,
        turma_id=t2.id,
        data_nascimento=date(2006, 8, 15),
        nota_primeiro_semestre=9.0,
        nota_segundo_semestre=8.5,
        media_final=8.75
    )

    db.session.add_all([a1, a2])
    db.session.commit()

    print("Banco populado com sucesso!")
