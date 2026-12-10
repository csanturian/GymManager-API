from fastapi import APIRouter, Depends, HTTPException
from database import get_db
from sqlalchemy.orm import Session
from schemas.alunos import AlunoCreate, AlunoResponse, AlunoUpdate
from crud.alunos import criar_aluno, listar_alunos, buscar_aluno, atualizar_aluno, deletar_aluno

router = APIRouter(tags=["Alunos"])

@router.post('/alunos', response_model=AlunoResponse, status_code=201)
def criar_aluno_rota(aluno: AlunoCreate, db: Session = Depends(get_db)):
    try:
        return criar_aluno(db, aluno)
    except ValueError as erro:
        raise HTTPException(
            status_code=409,
            detail=str(erro)
        )

@router.get('/alunos', response_model=list[AlunoResponse])
def listar_alunos_rota(db: Session = Depends(get_db)):
    return listar_alunos(db)

@router.get('/alunos/{aluno_id}', response_model=AlunoResponse)
def buscar_aluno_rota(aluno_id: int, db: Session = Depends(get_db)):
    aluno = buscar_aluno(db, aluno_id)
    if aluno is None:
        raise HTTPException(
            status_code=404,
            detail='Aluno não encontrado!'
        )
    return aluno

@router.patch('/alunos/{aluno_id}', response_model=AlunoResponse)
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

@router.delete('/alunos/{aluno_id}', response_model=AlunoResponse)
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