from fastapi import APIRouter, Depends, HTTPException
from database import get_db
from sqlalchemy.orm import Session
from schemas.pagamentos import PagamentoCreate, PagamentoResponse
from crud.pagamentos import criar_pagamento, listar_pagamentos, buscar_pagamento 

router = APIRouter(tags=["Pagamentos"])

@router.post('/pagamentos', response_model=PagamentoResponse, status_code=201)
def criar_pagamento_rota(pagamento: PagamentoCreate, db: Session = Depends(get_db)):
    try:
        return criar_pagamento(db, pagamento)
    except LookupError as erro:
        raise HTTPException(
            status_code=404,
            detail=str(erro)
        )
    except ValueError as erro:
        raise HTTPException(
            status_code=409,
            detail=str(erro)
        )

@router.get('/pagamentos', response_model=list[PagamentoResponse])
def listar_pagamentos_rota(db: Session = Depends(get_db)):
    return listar_pagamentos(db)

@router.get('/pagamentos/{pagamento_id}', response_model=PagamentoResponse)
def buscar_pagamento_rota(pagamento_id: int, db: Session = Depends(get_db)):
    pagamento = buscar_pagamento(db, pagamento_id)
    if pagamento is None:
        raise HTTPException(
            status_code=404,
            detail='Pagamento não encontrado!'
        )
    return pagamento