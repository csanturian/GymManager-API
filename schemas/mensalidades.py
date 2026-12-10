from pydantic import BaseModel
from decimal import Decimal
from datetime import date

class MensalidadeCreate(BaseModel):
    aluno_id: int
    plano_id: int
    data_inicio: date
    data_vencimento: date
    valor: Decimal
    status: str = "Pendente"

class MensalidadeResponse(BaseModel):
    id: int
    aluno_id: int
    plano_id: int
    data_inicio: date
    data_vencimento: date
    valor: Decimal
    status: str

    class Config:
        from_attributes = True

class MensalidadeUpdate(BaseModel):
    data_inicio: date | None = None
    data_vencimento: date | None = None
    valor: Decimal | None = None
    status: str | None = None