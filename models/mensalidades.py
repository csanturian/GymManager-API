from sqlalchemy import \
    Column, String, Integer, DATE, ForeignKey, Numeric
from sqlalchemy.orm import relationship
from database import Base

class Mensalidade(Base):
    __tablename__ = 'mensalidades'
    id = Column(Integer, primary_key=True, index=True)
    aluno_id = Column(Integer, ForeignKey("alunos.id"), nullable=False)
    plano_id = Column(Integer, ForeignKey("planos.id"), nullable=False)
    data_inicio = Column(DATE, nullable=False)
    data_vencimento = Column(DATE, nullable=False)
    valor = Column(Numeric(10, 2), nullable=False)
    status = Column(String, nullable=False)
    aluno = relationship("Aluno",
    back_populates= "mensalidades")
    plano = relationship("Plano", back_populates="mensalidades") 
    pagamentos = relationship("Pagamento", back_populates="mensalidade")