from pydantic import BaseModel
from decimal import Decimal
from datetime import date

class PagamentoCreate(BaseModel):
    mensalidade_id: int
    valor_pago: Decimal
    data_pagamento: date
    forma_pagamento: str

class PagamentoResponse(BaseModel):
    id: int
    mensalidade_id: int
    valor_pago: Decimal
    data_pagamento: date
    forma_pagamento: str

    class Config:
        from_attributes = True

class PagamentoUpdate(BaseModel):
    valor_pago: Decimal | None = None
    data_pagamento: date | None = None
    forma_pagamento: str | None = None