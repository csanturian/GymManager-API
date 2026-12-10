from sqlalchemy.orm import Session
from models.mensalidades import Mensalidade
from models.pagamentos import Pagamento
from models.alunos import Aluno
from models.planos import Plano
from schemas.mensalidades import MensalidadeCreate, MensalidadeUpdate

def criar_mensalidade(db: Session, mensalidade: MensalidadeCreate):
    db_aluno = db.query(Aluno).filter(Aluno.id == mensalidade.aluno_id).first()
    db_plano = db.query(Plano).filter(Plano.id == mensalidade.plano_id).first()
    if db_aluno is None:
        raise LookupError("Aluno não encontrado!")
    if db_plano is None:
        raise LookupError("Plano não encontrado!")
    if mensalidade.valor <= 0:
        raise ValueError("Não é possivel criar uma mensalidade com valor zero ou negativo!")
    if mensalidade.data_vencimento <= mensalidade.data_inicio:
        raise ValueError("A data de vencimento deve ser posterior à data de início da mensalidade!")
    db_mensalidade = Mensalidade(**mensalidade.model_dump())
    db_mensalidade.status = "Pendente"
    db.add(db_mensalidade)
    db.commit()
    db.refresh(db_mensalidade)
    return db_mensalidade

def listar_mensalidades(db: Session):
    mensalidades = db.query(Mensalidade).all()
    return mensalidades

def buscar_mensalidade(db: Session, mensalidade_id: int):
    mensalidade = db.query(Mensalidade).filter(Mensalidade.id == mensalidade_id).first()
    return mensalidade

def atualizar_mensalidade(db: Session, mensalidade_id: int, mensalidade: MensalidadeUpdate):
    db_mensalidade = buscar_mensalidade(db, mensalidade_id)
    if db_mensalidade is None:
        return None
    dados = mensalidade.model_dump(exclude_unset=True)
    if "valor" in dados:
        if dados["valor"] <= 0:
            raise ValueError("Não é possível atualizar uma mensalidade com valor zero ou negativo!")
        pagamentos_existentes = db.query(Pagamento).filter(Pagamento.mensalidade_id == mensalidade_id).all()
        total_pago = sum(p.valor_pago for p in pagamentos_existentes)
        if dados["valor"] < total_pago:
            raise ValueError("O novo valor da mensalidade não pode ser inferior ao total já pago!")
    data_inicio = dados.get("data_inicio", db_mensalidade.data_inicio)
    data_vencimento = dados.get("data_vencimento", db_mensalidade.data_vencimento)
    if data_vencimento <= data_inicio:
        raise ValueError("A data de vencimento deve ser posterior à data de início!")
    for campo, valor in dados.items():
        setattr(db_mensalidade, campo, valor)
    db.commit()
    db.refresh(db_mensalidade)
    return db_mensalidade

def deletar_mensalidade(db: Session, mensalidade_id: int):
    db_mensalidade = buscar_mensalidade(db, mensalidade_id)
    if db_mensalidade is None:
        return None
    pagamento = db.query(Pagamento).filter(Pagamento.mensalidade_id == mensalidade_id).first()
    if pagamento is not None:
        raise ValueError("Não é possível excluir uma mensalidade com pagamentos vinculados.")
    db.delete(db_mensalidade)
    db.commit()
    return db_mensalidade