# FastAPI Backend Project

Backend API desenvolvido com FastAPI para gerenciamento de ativos financeiros e cotações.

## Estrutura do Projeto

```
back/
venv/
  app/
    core/          # Configurações e segurança
    models/        # Models do banco de dados
    routers/       # Endpoints da API
    schemas/       # Schemas Pydantic
    services/      # Lógica de negócio
  main.py          # Aplicação principal
.env               # Variáveis de ambiente
requirements.txt    # Dependências Python
dockerfile         # Configuração Docker
```

## Pré-requisitos

- Python 3.14+
- pip (gerenciador de pacotes Python)

## Instalação

### 1. Clonar o repositório

```bash
git clone https://github.com/BrunoRobMaia/FastApi.git
cd back
```

### 2. Criar ambiente virtual

```bash
python -m venv venv
```

### 3. Ativar ambiente virtual

**Windows:**

```bash
venv\Scripts\activate
```

**Linux/Mac:**

```bash
source venv/bin/activate
```

### 4. Instalar dependências

```bash
pip install -r requirements.txt
```

### 5. Configurar variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto com suas configurações:

```env
# Exemplo de configuração - ajuste conforme necessário
DATABASE_URL=postgresql://username:password@localhost:5432/database_name
SECRET_KEY=sua_chave_secreta_aqui
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
BRAPI_API_KEY=sua_chave_api_aqui
```

## Como Executar

### Modo Desenvolvimento

```bash
# Após ativar o ambiente virtual
uvicorn venv.app.main:app --reload --host 0.0.0.0 --port 8000
```

### Com Docker

```bash
docker build -t fastapi-backend .
docker run -p 8000:8000 fastapi-backend
```

## Acesso à API

- **API Documentation**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI Schema**: http://localhost:8000/openapi.json

## Endpoints Principais

- **Autenticação**: `/auth/`
- **Ativos**: `/assets/`
- **Cotações**: `/quotes/`

## Tecnologias Utilizadas

- **FastAPI** - Framework web moderno e rápido
- **SQLAlchemy** - ORM para banco de dados
- **Pydantic** - Validação de dados
- **JWT** - Autenticação via tokens
- **Alembic** - Migrações de banco de dados

## Licença

Este projeto está sob licença MIT.
