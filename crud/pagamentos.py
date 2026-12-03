from sqlalchemy.orm import Session
from models.pagamentos import Pagamento
from schemas.pagamentos import PagamentoCreate, PagamentoUpdate

def criar_pagamento(db: Session, pagamento: PagamentoCreate):
    db_pagamento = Pagamento(**pagamento.model_dump())
    db.add(db_pagamento)
    db.commit()
    db.refresh(db_pagamento)
    return db_pagamento

def listar_pagamentos(db: Session):
    pagamentos = db.query(Pagamento).all()
    return pagamentos

def buscar_pagamento(db: Session, pagamento_id: int):
    pagamento = db.query(Pagamento).filter(Pagamento.id == pagamento_id).first()
    return pagamento