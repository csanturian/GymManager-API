from fastapi import FastAPI

from database import Base, engine

from models.alunos import Aluno
from models.planos import Plano
from models.mensalidades import Mensalidade
from models.pagamentos import Pagamento

from routers.alunos import router
from routers.planos import router as plano_router
from routers.mensalidades import router as mensalidade_router
from routers.pagamentos import router as pagamentos_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Gym Manager API",
    description="API para gerenciamento de alunos, planos, mensalidades e pagamentos de uma academia."
)

app.include_router(router)
app.include_router(plano_router)
app.include_router(mensalidade_router)
app.include_router(pagamentos_router)
