from app import create_app, db
from app.models.professor import Professor
from app.models.turma import Turma
from app.models.aluno import Aluno
from datetime import date

app = create_app()

with app.app_context():
    db.drop_all()    # Apaga todas as tabelas
    db.create_all()  # Cria as tabelas novamente com os modelos atualizados

    # Professores
    p1 = Professor(nome='Carlos Silva', idade=45, materia='Matemática', observacoes='Especialista em álgebra')
    p2 = Professor(nome='Ana Souza', idade=38, materia='História', observacoes='Foca em história do Brasil')

    db.session.add_all([p1, p2])
    db.session.commit()

    # Turmas (use 'descricao' e associe professor_id)
    t1 = Turma(descricao='Turma A', professor_id=p1.id)
    t2 = Turma(descricao='Turma B', professor_id=p2.id)

    db.session.add_all([t1, t2])
    db.session.commit()

    # Alunos
    # a1 = Aluno(nome='João', idade=16, turma_id=t1.id, data_nascimento=date(2007, 5, 20))
    # a2 = Aluno(nome='Maria', idade=17, turma_id=t2.id, data_nascimento=date(2006, 8, 15))

    a1 = Aluno(nome='João', idade=16, turma_id=t1.id, data_nascimento=date(2007, 5, 20), nota=8.5)
    a2 = Aluno(nome='Maria', idade=17, turma_id=t2.id, data_nascimento=date(2006, 8, 15), nota=9.0)

    db.session.add_all([a1, a2])
    db.session.commit()

    print("Banco populado com sucesso!")
