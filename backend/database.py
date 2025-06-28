import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
# from . import models # Esta línea se elimina para romper la dependencia circular

# Usar la variable de entorno DATABASE_URL si existe, o la URL de Supabase como fallback para producción
# Usar el connection pooler de Supabase para mejor conectividad
SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:hXf9eUcE0EQT9eK8@db.twrrzdqctkxiwbwrlque.supabase.co:5432/postgres")

# Imprimir la URL que se está usando (solo para debug)
print(f"🔍 URL de la base de datos: {SQLALCHEMY_DATABASE_URL}")

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()