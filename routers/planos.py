from fastapi import APIRouter, Depends, HTTPException
from database import get_db
from sqlalchemy.orm import Session
from schemas.planos import PlanoCreate, PlanoResponse, PlanoUpdate
from crud.planos import criar_plano, listar_planos, buscar_plano, atualizar_plano, deletar_plano

router = APIRouter(tags=["Planos"])

@router.post('/planos', response_model=PlanoResponse, status_code=201, summary="Cadastrar plano", description="Cadastra um novo plano na academia. O plano é criado automaticamente com status Ativo e não permite valores iguais ou inferiores a zero.")
def criar_plano_rota(plano: PlanoCreate, db: Session = Depends(get_db)):
    try:
        return criar_plano(db, plano)
    except ValueError as erro:
        raise HTTPException(
            status_code=409,
            detail=str(erro)
        )

@router.get('/planos', response_model=list[PlanoResponse], summary="Listar planos", description="Retorna a lista de todos os planos cadastrados na academia, incluindo seus valores, durações e status.")
def listar_planos_rota(db: Session = Depends(get_db)):
    return listar_planos(db)

@router.get('/planos/{plano_id}', response_model=PlanoResponse, summary="Buscar plano por ID", description="Retorna os dados de um plano específico com base no ID informado. Caso o plano não exista, retorna erro 404.")
def buscar_plano_rota(plano_id: int, db: Session = Depends(get_db)):
    plano = buscar_plano(db, plano_id)
    if plano is None:
        raise HTTPException(
            status_code=404,
            detail='Plano não encontrado!'
        )
    return plano

@router.patch('/planos/{plano_id}', response_model=PlanoResponse, summary="Atualizar plano", description="Atualiza os dados de um plano existente, permitindo alterar apenas os campos enviados. Não permite definir um valor igual ou inferior a zero. Retorna erro 404 se o plano não existir ou 409 se o valor for inválido.")
def atualizar_plano_rota(plano_id: int, plano: PlanoUpdate, db: Session = Depends(get_db)):
    try:
        plano_atualizado = atualizar_plano(db, plano_id, plano)
        if plano_atualizado is None:
            raise HTTPException(
                status_code=404,
                detail='Plano não encontrado!'
            )
        return plano_atualizado

    except ValueError as erro:
        raise HTTPException(
            status_code=409,
            detail=str(erro)
        )

@router.delete('/planos/{plano_id}', response_model=PlanoResponse, summary="Excluir plano", description="Exclui um plano pelo ID informado. Não permite excluir planos que possuam mensalidades vinculadas. Retorna erro 404 se o plano não existir ou 409 se houver mensalidades vinculadas.")
def deletar_plano_rota(plano_id: int, db: Session = Depends(get_db)):
    try:
        plano = deletar_plano(db, plano_id)
    except ValueError as erro:
        raise HTTPException(
            status_code=409,
            detail=str(erro)
        )
    if plano is None:
        raise HTTPException(
            status_code=404, 
            detail='Plano não encontrado!'
        )
    return plano