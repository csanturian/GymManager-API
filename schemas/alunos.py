from pydantic import BaseModel
from datetime import date

class AlunoCreate(BaseModel):
    nome: str
    cpf: str
    telefone: str
    email: str
    data_nascimento: date
    data_matricula: date
    status: str

class AlunoResponse(BaseModel):
    id: int
    nome: str
    cpf: str
    telefone: str
    email: str
    data_nascimento: date
    data_matricula: date
    status: str

    class Config:
        from_attributes = True

class AlunoUpdate(BaseModel):
    nome: str | None = None
    cpf: str | None = None
    telefone: str | None = None
    email: str | None = None
    data_nascimento: date | None = None
    data_matricula: date | None = None
    status: str | None = None