from pydantic import BaseModel
from decimal import Decimal

class PlanoCreate(BaseModel):
    nome: str
    descricao: str | None = None
    valor: Decimal
    duracao: str 
    status: str = "Ativo"

class PlanoResponse(BaseModel):
    id: int
    nome: str
    descricao: str | None
    valor: Decimal
    duracao: str
    status: str

    class Config:
        from_attributes = True

class PlanoUpdate(BaseModel):
    nome: str | None = None
    descricao: str | None = None
    valor: Decimal | None = None
    duracao: str | None = None
    status: str | None = None