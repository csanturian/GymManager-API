from sqlalchemy.orm import Session
from models.alunos import Aluno
from models.mensalidades import Mensalidade
from schemas.alunos import AlunoCreate, AlunoUpdate

def criar_aluno(db: Session, aluno: AlunoCreate):
    cpf_existente = db.query(Aluno).filter(Aluno.cpf == aluno.cpf).first()
    if cpf_existente is not None:
        raise ValueError("Já existe um aluno cadastrado com esse CPF!")
    email_existente = db.query(Aluno).filter(Aluno.email == aluno.email).first()
    if email_existente is not None:
        raise ValueError("Já existe um aluno cadastrado com esse email!")
    db_aluno = Aluno(**aluno.model_dump())
    db.add(db_aluno)
    db.commit()
    db.refresh(db_aluno)
    return db_aluno

def listar_alunos(db: Session):
    alunos = db.query(Aluno).all()
    return alunos

def buscar_aluno(db: Session, aluno_id: int):
    aluno = db.query(Aluno).filter(Aluno.id == aluno_id).first()
    return aluno

def atualizar_aluno(db: Session, aluno_id: int, aluno: AlunoUpdate):
    db_aluno = buscar_aluno(db, aluno_id)
    if db_aluno is None:
        return None
    dados = aluno.model_dump(exclude_unset=True)
    if "cpf" in dados:
        cpf_existente = db.query(Aluno).filter(
            Aluno.cpf == dados["cpf"],
            Aluno.id != aluno_id
        ).first()
        if cpf_existente is not None:
            raise ValueError("Já existe um aluno cadastrado com esse CPF!")
    if "email" in dados:
        email_existente = db.query(Aluno).filter(Aluno.email == dados["email"], Aluno.id != aluno_id).first()
        if email_existente is not None:
            raise ValueError("Já existe um aluno cadastrado com esse email!")
    for campo, valor in dados.items():
        setattr(db_aluno, campo, valor)
    db.commit()
    db.refresh(db_aluno)
    return db_aluno

def deletar_aluno(db: Session, aluno_id: int):
    db_aluno = buscar_aluno(db, aluno_id)
    if db_aluno is None:
        return None
    mensalidade = db.query(Mensalidade).filter(Mensalidade.aluno_id == aluno_id).first()
    if mensalidade is not None:
        raise ValueError("Não é possível excluir um aluno com mensalidades vinculadas.")
    db.delete(db_aluno)
    db.commit()
    return db_aluno