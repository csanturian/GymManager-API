# Gym Manager API

API REST desenvolvida com **Python, FastAPI e PostgreSQL** para gerenciamento de uma academia, permitindo controlar alunos, planos, mensalidades e pagamentos.

O projeto foi desenvolvido com foco na prática de desenvolvimento backend, integração com banco de dados PostgreSQL, operações CRUD e implementação de regras de negócio.

## Funcionalidades

- **Alunos:** cadastro, consulta, atualização e exclusão de alunos.
- **Planos:** gerenciamento de planos da academia.
- **Mensalidades:** criação, consulta, atualização e exclusão de mensalidades.
- **Pagamentos:** registro e consulta de pagamentos.
- **Controle financeiro:** atualização automática do status das mensalidades conforme os pagamentos realizados.
- **Validações:** prevenção de cadastros duplicados, valores inválidos, pagamentos acima do saldo restante e exclusões que comprometam registros vinculados.

## Tecnologias utilizadas

- **Python:** linguagem de programação.
- **FastAPI:** desenvolvimento da API REST.
- **PostgreSQL:** banco de dados relacional.
- **SQLAlchemy:** mapeamento objeto-relacional (ORM) e interação com o banco de dados.
- **Pydantic:** validação e estruturação dos dados.
- **python-dotenv:** gerenciamento de variáveis de ambiente.

## Estrutura do projeto

```text
GymManager/
│
├── crud/             # Operações de banco de dados e regras de negócio
├── models/           # Modelos e tabelas do banco de dados
├── routers/          # Endpoints da API
├── schemas/          # Validação e estruturação dos dados
│
├── .env.example      # Exemplo de configuração das variáveis de ambiente
├── .gitignore        # Arquivos ignorados pelo Git
├── database.py       # Configuração e conexão com o PostgreSQL
├── main.py           # Inicialização da aplicação FastAPI
├── requirements.txt  # Dependências do projeto
└── README.md         # Documentação do projeto
```

## Configuração e instalação

### 1. Clonar o repositório

```bash
git clone https://github.com/csanturian/GymManager-API
cd GymManager-API
```

### 2. Criar e ativar o ambiente virtual

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar as variáveis de ambiente

Crie um banco de dados PostgreSQL chamado `gym_manager`.

Em seguida, copie o arquivo `.env.example`, crie um novo arquivo chamado `.env` na raiz do projeto e configure a variável `DATABASE_URL` com os dados da sua conexão:

```env
DATABASE_URL=postgresql://USUARIO:SENHA@localhost:5432/gym_manager
```

Substitua `USUARIO` e `SENHA` pelas credenciais do seu PostgreSQL.

## Executando a aplicação

Após concluir as configurações e instalar as dependências, execute o seguinte comando para iniciar a API:

```bash
uvicorn main:app --reload
```

A aplicação estará disponível em:

`http://127.0.0.1:8000`

### Documentação da API

A documentação interativa foi desenvolvida com Swagger UI e pode ser acessada pelo endereço:

`http://127.0.0.1:8000/docs`

Por meio dela, é possível visualizar os endpoints, consultar os parâmetros e testar as operações disponíveis na API.