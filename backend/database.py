from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

import models # Importar models directamente

SQLALCHEMY_DATABASE_URL = "postgresql://ngimenez78:StandfordA4@localhost:5433/nutrinfo"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close() 