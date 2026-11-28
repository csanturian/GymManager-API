from sqlalchemy import \
    Column, String, Integer, Numeric
from sqlalchemy.orm import relationship
from database import Base

class Plano(Base):
    __tablename__ = 'planos'
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    descricao = Column(String)
    valor = Column(Numeric(10, 2), nullable=False)
    duracao = Column(String, nullable=False)
    status = Column(String, nullable=False)
    mensalidades = relationship("Mensalidade", back_populates="plano")