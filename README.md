# FastAPI do Zero 🚀

Este projeto é uma aplicação web completa construída do zero, demonstrando a integração entre **FastAPI**, **PostgreSQL** (via Docker) e um Frontend simples.

O objetivo foi criar uma base sólida para aplicações modernas, cobrindo desde a configuração do ambiente até a persistência de dados.

## 🛠️ Tecnologias Utilizadas

- **Python 3.10+**
- **FastAPI**: Framework moderno e de alta performance para construção de APIs.
- **PostgreSQL**: Banco de dados relacional robusto.
- **Docker & Docker Compose**: Para containerização do banco de dados.
- **SQLAlchemy**: ORM para interação com o banco de dados.
- **Pydantic**: Para validação de dados.
- **Jinja2**: Para renderização de templates HTML.
- **HTML5 & CSS3**: Frontend simples e responsivo.

## ⚙️ Pré-requisitos

- Python instalado
- Docker e Docker Compose instalados

## 🚀 Como Rodar o Projeto

### 1. Clone o repositório
```bash
git clone https://github.com/lucasam87/fastapi-do-zero.git
cd fastapi-do-zero
```

### 2. Configure o Ambiente Virtual
```bash
# Criar o ambiente virtual
python -m venv .venv

# Ativar o ambiente (Windows)
.\.venv\Scripts\activate

# Ativar o ambiente (Linux/Mac)
source .venv/bin/activate
```

### 3. Instale as Dependências
```bash
pip install -r requirements.txt
```

### 4. Suba o Banco de Dados
Certifique-se que o Docker está rodando e execute:
```bash
docker-compose up -d
```

### 5. Rode a Aplicação
```bash
uvicorn app.main:app --reload
```

Acesse no navegador:
- **Frontend**: http://localhost:8000/
- **Documentação da API (Swagger)**: http://localhost:8000/docs

## 📂 Estrutura do Projeto

```
FAST-API-DO-ZERO/
├── app/
│   ├── main.py          # Arquivo principal da aplicação
│   ├── models.py        # Modelos do Banco de Dados (SQLAlchemy)
│   ├── schemas.py       # Schemas de Validação (Pydantic)
│   ├── database.py      # Configuração da conexão com o Banco
│   ├── templates/       # Arquivos HTML
│   └── static/          # Arquivos CSS/Imagens
├── docker-compose.yml   # Configuração do Docker (Postgres)
├── requirements.txt     # Dependências do projeto
└── README.md            # Documentação
```

## ✨ Funcionalidades

- [x] API RESTful com FastAPI
- [x] Persistência de dados no PostgreSQL
- [x] Interface Web para envio de mensagens
- [x] Documentação automática (Swagger UI)
