#!/usr/bin/env python3
"""
Script para migrar datos de la base local a la base de producción (Supabase)
"""

import os
import sys
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
import subprocess
import tempfile

# URLs de las bases de datos
LOCAL_DB_URL = "postgresql://ngimenez78:StandfordA4@localhost:5433/nutrinfo"
# Usar el connection pooler de Supabase
PRODUCTION_DB_URL = "postgresql://postgres.hXf9eUcE0EQT9eK8@aws-0-us-east-1.pooler.supabase.com:6543/postgres?sslmode=require"

def export_local_db():
    """Exporta la base de datos local a un archivo SQL"""
    print("🔄 Exportando base de datos local...")
    
    # Crear archivo temporal
    with tempfile.NamedTemporaryFile(mode='w', suffix='.sql', delete=False) as f:
        temp_file = f.name
    
    try:
        # Exportar usando pg_dump
        cmd = [
            'pg_dump',
            '-h', 'localhost',
            '-p', '5433',
            '-U', 'ngimenez78',
            '-d', 'nutrinfo',
            '-f', temp_file
        ]
        
        env = os.environ.copy()
        env['PGPASSWORD'] = 'StandfordA4'
        
        result = subprocess.run(cmd, env=env, capture_output=True, text=True)
        
        if result.returncode != 0:
            print(f"❌ Error exportando base local: {result.stderr}")
            return None
        
        print(f"✅ Base local exportada a: {temp_file}")
        return temp_file
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return None

def import_to_production(sql_file):
    """Importa el archivo SQL a la base de producción"""
    print("🔄 Importando a base de producción...")
    
    try:
        # Leer el archivo SQL
        with open(sql_file, 'r') as f:
            sql_content = f.read()
        
        # Conectar a la base de producción
        engine = create_engine(PRODUCTION_DB_URL)
        
        with engine.connect() as conn:
            # Ejecutar el SQL
            conn.execute(text(sql_content))
            conn.commit()
        
        print("✅ Datos importados exitosamente a producción")
        return True
        
    except Exception as e:
        print(f"❌ Error importando a producción: {e}")
        return False

def main():
    """Función principal"""
    print("🚀 Iniciando migración completa a producción...")
    
    # Exportar base local
    sql_file = export_local_db()
    if not sql_file:
        print("❌ No se pudo exportar la base local")
        return False
    
    try:
        # Importar a producción
        success = import_to_production(sql_file)
        return success
        
    finally:
        # Limpiar archivo temporal
        if sql_file and os.path.exists(sql_file):
            os.unlink(sql_file)
            print(f"🧹 Archivo temporal eliminado: {sql_file}")

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 