from sqlalchemy.orm import Session
from models.planos import Plano
from models.mensalidades import Mensalidade
from schemas.planos import PlanoCreate, PlanoUpdate

def criar_plano(db: Session, plano: PlanoCreate):
    if plano.valor <= 0:
        raise ValueError("Não é possível criar um plano com valor zero ou negativo!")
    db_plano = Plano(**plano.model_dump())
    db_plano.status = "Ativo"
    db.add(db_plano)
    db.commit()
    db.refresh(db_plano)
    return db_plano

def listar_planos(db: Session):
    planos = db.query(Plano).all()
    return planos

def buscar_plano(db: Session, plano_id: int):
    plano = db.query(Plano).filter(Plano.id == plano_id).first()
    return plano

def atualizar_plano(db: Session, plano_id: int, plano: PlanoUpdate):
    db_plano = buscar_plano(db, plano_id)
    if db_plano is None:
        return None
    dados = plano.model_dump(exclude_unset=True)
    if "valor" in dados:
        if dados["valor"] <= 0:
            raise ValueError("Não é possível atualizar um plano com valor zero ou negativo!")
    for campo, valor in dados.items():
        setattr(db_plano, campo, valor)
    db.commit()
    db.refresh(db_plano)
    return db_plano

def deletar_plano(db: Session, plano_id: int):
    db_plano = buscar_plano(db, plano_id)
    if db_plano is None:
        return None
    mensalidade = db.query(Mensalidade).filter(Mensalidade.plano_id == plano_id).first()
    if mensalidade is not None:
        raise ValueError("Não é possível excluir um plano com mensalidades vinculadas.")
    db.delete(db_plano)
    db.commit()
    return db_plano