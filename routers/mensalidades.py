from fastapi import APIRouter, Depends, HTTPException
from database import get_db
from sqlalchemy.orm import Session
from schemas.mensalidades import MensalidadeCreate, MensalidadeResponse, MensalidadeUpdate
from crud.mensalidades import criar_mensalidade, listar_mensalidades, buscar_mensalidade, atualizar_mensalidade, deletar_mensalidade

router = APIRouter(tags=["Mensalidades"])

@router.post('/mensalidades', response_model=MensalidadeResponse, status_code=201)
def criar_mensalidade_rota(mensalidade: MensalidadeCreate, db: Session = Depends(get_db)):
    try:
        return criar_mensalidade(db, mensalidade)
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

@router.get('/mensalidades', response_model=list[MensalidadeResponse])
def listar_mensalidades_rota(db: Session = Depends(get_db)):
    return listar_mensalidades(db)

@router.get('/mensalidades/{mensalidade_id}', response_model=MensalidadeResponse)
def buscar_mensalidade_rota(mensalidade_id: int, db: Session = Depends(get_db)):
    mensalidade = buscar_mensalidade(db, mensalidade_id)
    if mensalidade is None:
        raise HTTPException(
            status_code=404,
            detail='Mensalidade não encontrada!'
        )
    return mensalidade

@router.patch('/mensalidades/{mensalidade_id}', response_model=MensalidadeResponse)
def atualizar_mensalidade_rota(mensalidade_id: int, mensalidade: MensalidadeUpdate, db: Session = Depends(get_db)):
    try:
        mensalidade_atualizada = atualizar_mensalidade(db, mensalidade_id, mensalidade)
        if mensalidade_atualizada is None:
            raise HTTPException(
                status_code=404,
                detail='Mensalidade não encontrada!'
            )
        return mensalidade_atualizada

    except ValueError as erro:
        raise HTTPException(
            status_code=409,
            detail=str(erro)
        )

@router.delete('/mensalidades/{mensalidade_id}', response_model=MensalidadeResponse)
def deletar_mensalidade_rota(mensalidade_id: int, db: Session = Depends(get_db)):
    try:
        mensalidade = deletar_mensalidade(db, mensalidade_id)
    except ValueError as erro:
        raise HTTPException(
            status_code=409,
            detail=str(erro)
        )
    if mensalidade is None:
        raise HTTPException(
            status_code=404, 
            detail='Mensalidade não encontrada!'
        )
    return mensalidade