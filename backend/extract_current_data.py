#!/usr/bin/env python3
"""
Script para extraer todos los datos actuales de la base de datos local
y generar un nuevo archivo init_db.py con los datos actualizados
"""

import os
import sys
from sqlalchemy import create_engine, inspect, text
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import json

# Configuración de la base de datos local
SQLALCHEMY_DATABASE_URL = "postgresql://postgres:hXf9eUcE0EQT9eK8@db.twrrzdqctkxiwbwrlque.supabase.co:5432/postgres"

def get_database_connection():
    """Crear conexión a la base de datos"""
    try:
        engine = create_engine(SQLALCHEMY_DATABASE_URL)
        SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
        return engine, SessionLocal()
    except Exception as e:
        print(f"❌ Error conectando a la base de datos: {e}")
        return None, None

def get_all_tables(engine):
    """Obtener todas las tablas de la base de datos"""
    inspector = inspect(engine)
    tables = inspector.get_table_names()
    return tables

def extract_table_data(engine, table_name):
    """Extraer todos los datos de una tabla específica"""
    try:
        with engine.connect() as conn:
            # Obtener estructura de la tabla
            inspector = inspect(engine)
            columns = inspector.get_columns(table_name)
            column_names = [col['name'] for col in columns]
            
            # Obtener todos los datos
            result = conn.execute(text(f"SELECT * FROM {table_name}"))
            rows = result.fetchall()
            
            # Convertir a lista de diccionarios
            data = []
            for row in rows:
                row_dict = {}
                for i, value in enumerate(row):
                    if isinstance(value, datetime):
                        row_dict[column_names[i]] = value.isoformat()
                    else:
                        row_dict[column_names[i]] = value
                data.append(row_dict)
            
            return data, column_names
    except Exception as e:
        print(f"⚠️  Error extrayendo datos de {table_name}: {e}")
        return [], []

def main():
    """Función principal"""
    print("🔍 Conectando a la base de datos local...")
    engine, db = get_database_connection()
    
    if not engine or not db:
        print("❌ No se pudo conectar a la base de datos")
        return
    
    try:
        # Obtener todas las tablas
        tables = get_all_tables(engine)
        print(f"📋 Tablas encontradas: {', '.join(tables)}")
        
        # Extraer datos de cada tabla
        all_data = {}
        for table in tables:
            print(f"📊 Extrayendo datos de {table}...")
            data, columns = extract_table_data(engine, table)
            all_data[table] = data
            print(f"✅ {len(data)} registros extraídos de {table}")
        
        # Guardar los datos en un archivo JSON para revisión
        with open('extracted_data.json', 'w', encoding='utf-8') as f:
            json.dump(all_data, f, indent=2, ensure_ascii=False, default=str)
        
        print("✅ Archivo extracted_data.json generado para revisión")
        print("📊 Resumen de datos extraídos:")
        for table, data in all_data.items():
            print(f"  - {table}: {len(data)} registros")
        
        print("\n🔍 Revisa el archivo extracted_data.json para verificar los datos")
        print("📝 Una vez que verifiques los datos, ejecuta el script para generar init_db.py")
        
    except Exception as e:
        print(f"❌ Error durante la extracción: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    main() 