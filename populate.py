from app import create_app, db
from app.models.professor import Professor
from app.models.turma import Turma
from app.models.aluno import Aluno

app = create_app()

with app.app_context():
    # Criar tabelas
    db.create_all()

    # Apagar dados antigos (opcional)
    Professor.query.delete()
    Turma.query.delete()
    Aluno.query.delete()
    db.session.commit()

    # Criar Professores
    p1 = Professor(nome='Carlos Silva', idade=40, materia='Matemática', observacoes='Professor experiente')
    p2 = Professor(nome='Ana Pereira', idade=35, materia='História', observacoes='Especialista em História Antiga')

    # Criar Turmas
    t1 = Turma(nome='Turma A', professor=p1)
    t2 = Turma(nome='Turma B', professor=p2)

    # Criar Alunos
    a1 = Aluno(nome='João', idade=15, turma=t1)
    a2 = Aluno(nome='Maria', idade=14, turma=t1)
    a3 = Aluno(nome='Pedro', idade=16, turma=t2)

    # Adicionar no banco
    db.session.add_all([p1, p2, t1, t2, a1, a2, a3])
    db.session.commit()

    print("Banco populado com dados iniciais!")
