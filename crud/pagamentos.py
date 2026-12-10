from sqlalchemy.orm import Session
from models.pagamentos import Pagamento
from models.mensalidades import Mensalidade
from schemas.pagamentos import PagamentoCreate, PagamentoUpdate

def criar_pagamento(db: Session, pagamento: PagamentoCreate):
    if pagamento.valor_pago <= 0:
        raise ValueError("Não é possível realizar um pagamento com valor zero ou negativo!")
    db_pagamento = Pagamento(**pagamento.model_dump())
    db_mensalidade = db.query(Mensalidade).filter(Mensalidade.id == pagamento.mensalidade_id).first()
    if db_mensalidade is None:
        raise LookupError("Mensalidade não encontrada!")
    if db_mensalidade.status == "Pago":
        raise ValueError("Não é possível realizar pagamentos em mensalidades que estejam com status Pago!")
    pagamentos_existentes = db.query(Pagamento).filter(Pagamento.mensalidade_id == pagamento.
    mensalidade_id).all()
    total_pago = sum(p.valor_pago for p in pagamentos_existentes)
    saldo_restante = db_mensalidade.valor - total_pago
    if pagamento.valor_pago > saldo_restante:
        raise ValueError("O pagamento excede o saldo restante da mensalidade!")
    db.add(db_pagamento)
    if total_pago + pagamento.valor_pago == db_mensalidade.valor:
        db_mensalidade.status = "Pago"
    else:
        db_mensalidade.status = "Parcial"
    db.commit()
    db.refresh(db_pagamento)
    return db_pagamento

def listar_pagamentos(db: Session):
    pagamentos = db.query(Pagamento).all()
    return pagamentos

def buscar_pagamento(db: Session, pagamento_id: int):
    pagamento = db.query(Pagamento).filter(Pagamento.id == pagamento_id).first()
    return pagamento