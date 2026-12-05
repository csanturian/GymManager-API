from sqlalchemy.orm import Session
from models.mensalidades import Mensalidade
from models.pagamentos import Pagamento
from schemas.mensalidades import MensalidadeCreate, MensalidadeUpdate

def criar_mensalidade(db: Session, mensalidade: MensalidadeCreate):
    db_mensalidade = Mensalidade(**mensalidade.model_dump())
    db.add(db_mensalidade)
    db.commit()
    db.refresh(db_mensalidade)
    return db_mensalidade

def listar_mensalidades(db: Session):
    mensalidades = db.query(Mensalidade).all()
    return mensalidades

def buscar_mensalidade(db: Session, mensalidade_id: int):
    mensalidade = db.query(Mensalidade).filter(Mensalidade.id == mensalidade_id).first()
    return mensalidade

def atualizar_mensalidade(db: Session, mensalidade_id: int, mensalidade: MensalidadeUpdate):
    db_mensalidade = buscar_mensalidade(db, mensalidade_id)
    if db_mensalidade is None:
        return None
    dados = mensalidade.model_dump(exclude_unset=True)
    for campo, valor in dados.items():
        setattr(db_mensalidade, campo, valor)
    db.commit()
    db.refresh(db_mensalidade)
    return db_mensalidade

def deletar_mensalidade(db: Session, mensalidade_id: int):
    db_mensalidade = buscar_mensalidade(db, mensalidade_id)
    if db_mensalidade is None:
        return None
    pagamento = db.query(Pagamento).filter(Pagamento.mensalidade_id == mensalidade_id).first()
    if pagamento is not None:
        raise ValueError("Não é possível excluir uma mensalidade com pagamentos vinculados.")
    db.delete(db_mensalidade)
    db.commit()
    return db_mensalidade