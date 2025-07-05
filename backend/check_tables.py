from sqlalchemy import inspect, text
from database import engine
import os

def check_database_tables():
    """Verificar todas las tablas existentes en la base de datos"""
    print("🔍 Verificando tablas en la base de datos local...")
    
    try:
        inspector = inspect(engine)
        tables = inspector.get_table_names()
        
        print(f"📋 Tablas encontradas ({len(tables)}):")
        for table in sorted(tables):
            print(f"  - {table}")
            
        # Verificar datos en cada tabla
        with engine.connect() as conn:
            for table in sorted(tables):
                try:
                    result = conn.execute(text(f"SELECT COUNT(*) FROM {table}"))
                    count = result.scalar()
                    print(f"  📊 {table}: {count} registros")
                except Exception as e:
                    print(f"  ❌ Error contando {table}: {e}")
                    
    except Exception as e:
        print(f"❌ Error verificando tablas: {e}")

if __name__ == "__main__":
    check_database_tables() 