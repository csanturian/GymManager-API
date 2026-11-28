from sqlalchemy import \
    Column, String, Integer, DATE, ForeignKey, Numeric
from sqlalchemy.orm import relationship
from database import Base

class Pagamento(Base):
    __tablename__ = 'pagamentos'
    id = Column(Integer, primary_key=True, index=True)
    mensalidade_id = Column(Integer, ForeignKey("mensalidades.id"), nullable=False)
    valor_pago = Column(Numeric(10, 2), nullable=False)
    data_pagamento = Column(DATE, nullable=False)
    forma_pagamento = Column(String, nullable=False)
    mensalidade = relationship("Mensalidade", back_populates="pagamentos")