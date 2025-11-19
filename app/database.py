from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# URL de conexão com o banco de dados.
# Lembra do docker-compose? user: admin, password: admin, db: fastapi_db
# O host é 'localhost' porque estamos rodando o script fora do Docker (na sua máquina),
# acessando o banco que está no Docker via porta 5432.
SQLALCHEMY_DATABASE_URL = "postgresql://admin:admin@localhost/fastapi_db"

# Cria a "engine" (o motor) de conexão.
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# Cria uma fábrica de sessões. Cada requisição vai usar uma sessão dessas.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Classe base para nossos modelos (tabelas).
Base = declarative_base()

# Função utilitária para pegar uma sessão do banco.
# Vamos usar isso em todas as rotas que precisam do banco.
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()