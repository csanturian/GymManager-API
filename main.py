from database import Base, engine

from models.alunos import Aluno
from models.planos import Plano
from models.mensalidades import Mensalidade
from models.pagamentos import Pagamento

Base.metadata.create_all(bind=engine)