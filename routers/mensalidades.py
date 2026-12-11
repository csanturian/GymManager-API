from fastapi import APIRouter, Depends, HTTPException
from database import get_db
from sqlalchemy.orm import Session
from schemas.mensalidades import MensalidadeCreate, MensalidadeResponse, MensalidadeUpdate
from crud.mensalidades import criar_mensalidade, listar_mensalidades, buscar_mensalidade, atualizar_mensalidade, deletar_mensalidade

router = APIRouter(tags=["Mensalidades"])

@router.post('/mensalidades', response_model=MensalidadeResponse, status_code=201, summary="Cadastrar mensalidade", description="Cadastra uma nova mensalidade para um aluno e plano existentes. Não permite valores iguais ou inferiores a zero e exige que a data de vencimento seja posterior à data de início. Retorna erro 404 se o aluno ou plano não existir, ou 409 se algum dado for inválido.")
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

@router.get('/mensalidades', response_model=list[MensalidadeResponse], summary="Listar mensalidades", description="Retorna a lista de todas as mensalidades cadastradas, incluindo os dados dos alunos, planos, valores, datas e status.")
def listar_mensalidades_rota(db: Session = Depends(get_db)):
    return listar_mensalidades(db)

@router.get('/mensalidades/{mensalidade_id}', response_model=MensalidadeResponse, summary="Buscar mensalidade por ID", description="Retorna os dados de uma mensalidade específica com base no ID informado. Caso a mensalidade não exista, retorna erro 404.")
def buscar_mensalidade_rota(mensalidade_id: int, db: Session = Depends(get_db)):
    mensalidade = buscar_mensalidade(db, mensalidade_id)
    if mensalidade is None:
        raise HTTPException(
            status_code=404,
            detail='Mensalidade não encontrada!'
        )
    return mensalidade

@router.patch('/mensalidades/{mensalidade_id}', response_model=MensalidadeResponse, summary="Atualizar mensalidade", description="Atualiza os dados de uma mensalidade existente, permitindo alterar apenas os campos enviados. Não permite valores iguais ou inferiores a zero, datas de vencimento anteriores ou iguais às datas de início, nem valores inferiores ao total já pago. Retorna erro 404 se a mensalidade não existir ou 409 se algum dado for inválido.")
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

@router.delete('/mensalidades/{mensalidade_id}', response_model=MensalidadeResponse, summary="Excluir mensalidade", description="Exclui uma mensalidade pelo ID informado. Não permite excluir mensalidades que possuam pagamentos vinculados. Retorna erro 404 se a mensalidade não existir ou 409 se houver pagamentos vinculados.")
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