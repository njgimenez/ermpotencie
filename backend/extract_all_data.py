import os
from sqlalchemy import inspect, text
from database import engine
import json
from datetime import datetime

def extract_all_data():
    """Extraer todos los datos de la base de datos local"""
    print("🔍 Extrayendo todos los datos de la base de datos local...")
    
    # Cargar variables de entorno
    os.environ.update(dict(line.strip().split('=', 1) for line in open('.env.development') if '=' in line))
    
    try:
        inspector = inspect(engine)
        tables = inspector.get_table_names()
        
        all_data = {}
        
        with engine.connect() as conn:
            for table in sorted(tables):
                print(f"📋 Extrayendo datos de {table}...")
                try:
                    # Obtener datos
                    result = conn.execute(text(f"SELECT * FROM {table}"))
                    rows = result.fetchall()
                    
                    # Convertir a diccionarios
                    columns = result.keys()
                    table_data = []
                    
                    for row in rows:
                        row_dict = {}
                        for i, column in enumerate(columns):
                            value = row[i]
                            # Convertir datetime a string para JSON
                            if isinstance(value, datetime):
                                value = value.isoformat()
                            row_dict[column] = value
                        table_data.append(row_dict)
                    
                    all_data[table] = table_data
                    print(f"  ✅ {table}: {len(table_data)} registros")
                    
                except Exception as e:
                    print(f"  ❌ Error extrayendo {table}: {e}")
        
        # Guardar en archivo JSON
        with open('all_data.json', 'w', encoding='utf-8') as f:
            json.dump(all_data, f, indent=2, ensure_ascii=False, default=str)
        
        print(f"✅ Datos extraídos y guardados en all_data.json")
        
        # Mostrar resumen
        print("\n📊 Resumen de datos extraídos:")
        for table, data in all_data.items():
            print(f"  - {table}: {len(data)} registros")
            
    except Exception as e:
        print(f"❌ Error extrayendo datos: {e}")

if __name__ == "__main__":
    extract_all_data() 