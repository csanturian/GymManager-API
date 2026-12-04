from fastapi import APIRouter, Depends, HTTPException
from database import get_db
from sqlalchemy.orm import Session
from schemas.mensalidades import MensalidadeCreate, MensalidadeResponse
from crud.mensalidades import criar_mensalidade 

router = APIRouter(tags=["Mensalidades"])

@router.post('/mensalidades', response_model=MensalidadeResponse, status_code=201)
def criar_mensalidade_rota(mensalidade: MensalidadeCreate, db: Session = Depends(get_db)):
    return criar_mensalidade(db, mensalidade)