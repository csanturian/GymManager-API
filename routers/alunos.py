from fastapi import APIRouter, Depends, HTTPException
from database import get_db
from sqlalchemy.orm import Session
from schemas.alunos import AlunoCreate, AlunoResponse, AlunoUpdate
from crud.alunos import criar_aluno, listar_alunos, buscar_aluno, atualizar_aluno, deletar_aluno

router = APIRouter(tags=["Alunos"])

@router.post('/alunos', response_model=AlunoResponse, status_code=201, summary="Cadastrar aluno", description="Cadastra um novo aluno na academia. Não permite cadastrar alunos com CPF ou e-mail já existentes.")
def criar_aluno_rota(aluno: AlunoCreate, db: Session = Depends(get_db)):
    try:
        return criar_aluno(db, aluno)
    except ValueError as erro:
        raise HTTPException(
            status_code=409,
            detail=str(erro)
        )

@router.get('/alunos', response_model=list[AlunoResponse], summary="Listar alunos", description="Retorna a lista de todos os alunos cadastrados na academia.")
def listar_alunos_rota(db: Session = Depends(get_db)):
    return listar_alunos(db)

@router.get('/alunos/{aluno_id}', response_model=AlunoResponse, summary="Buscar aluno por ID", description="Retorna os dados de um aluno específico com base no ID informado. Caso o aluno não exista, retorna erro 404.")
def buscar_aluno_rota(aluno_id: int, db: Session = Depends(get_db)):
    aluno = buscar_aluno(db, aluno_id)
    if aluno is None:
        raise HTTPException(
            status_code=404,
            detail='Aluno não encontrado!'
        )
    return aluno

@router.patch('/alunos/{aluno_id}', response_model=AlunoResponse, summary="Atualizar aluno", description="Atualiza os dados de um aluno existente. Permite alterar apenas os campos enviados. Retorna erro 404 se o aluno não existir ou 409 em caso de CPF ou e-mail duplicado.")
def atualizar_aluno_rota(aluno_id: int, aluno: AlunoUpdate, db: Session = Depends(get_db)):
    try:
        aluno_atualizado = atualizar_aluno(db, aluno_id, aluno)
        if aluno_atualizado is None:
            raise HTTPException(
                status_code=404,
                detail='Aluno não encontrado!'
            )
        return aluno_atualizado
    
    except ValueError as erro:
        raise HTTPException(
            status_code=409,
            detail=str(erro)
        )

@router.delete('/alunos/{aluno_id}', response_model=AlunoResponse, summary="Excluir aluno", description="Exclui um aluno pelo ID informado. Não permite excluir alunos que possuam mensalidades vinculadas. Retorna 404 se o aluno não existir ou 409 se houver mensalidades vinculadas.")
def deletar_aluno_rota(aluno_id: int, db: Session = Depends(get_db)):
    try:
        aluno = deletar_aluno(db, aluno_id)
    except ValueError as erro:
        raise HTTPException(
            status_code=409,
            detail=str(erro)
        )
    if aluno is None:
        raise HTTPException(
            status_code=404, 
            detail='Aluno não encontrado!'
        )
    return aluno