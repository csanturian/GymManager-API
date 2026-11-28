from sqlalchemy import \
    Column, String, Integer, DATE
from sqlalchemy.orm import relationship
from database import Base

class Aluno(Base):
    __tablename__ = 'alunos'
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    cpf = Column(String, unique=True, nullable=False)
    telefone = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    data_nascimento = Column(DATE, nullable=False)
    data_matricula = Column(DATE, nullable=False)
    status = Column(String, nullable=False)
    mensalidades = relationship("Mensalidade", back_populates="aluno")