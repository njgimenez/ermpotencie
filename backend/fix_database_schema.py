#!/usr/bin/env python3
"""
Script para arreglar el esquema de la base de datos de producción
Agrega las columnas faltantes en la tabla blog_posts
"""

import os
import sys
from sqlalchemy import create_engine, text, inspect
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

def get_database_url():
    """Obtener la URL de la base de datos desde variables de entorno"""
    database_url = os.getenv('DATABASE_URL')
    if not database_url:
        print("❌ Error: DATABASE_URL no está configurada")
        sys.exit(1)
    return database_url

def get_existing_columns(engine):
    """Obtener las columnas existentes en la tabla blog_posts"""
    inspector = inspect(engine)
    columns = inspector.get_columns('blog_posts')
    return [col['name'] for col in columns]

def add_missing_columns(engine, existing_columns):
    """Agregar columnas faltantes a la tabla blog_posts"""
    
    # Definir las columnas que deberían existir
    required_columns = {
        'excerpt': 'ALTER TABLE blog_posts ADD COLUMN excerpt TEXT;',
        'image_url': 'ALTER TABLE blog_posts ADD COLUMN image_url VARCHAR;',
        'status': 'ALTER TABLE blog_posts ADD COLUMN status VARCHAR NOT NULL DEFAULT \'draft\';',
        'publish_date': 'ALTER TABLE blog_posts ADD COLUMN publish_date TIMESTAMP WITH TIME ZONE;',
        'published_at': 'ALTER TABLE blog_posts ADD COLUMN published_at TIMESTAMP WITH TIME ZONE;',
        'last_updated_at': 'ALTER TABLE blog_posts ADD COLUMN last_updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP;',
        'category': 'ALTER TABLE blog_posts ADD COLUMN category VARCHAR;',
        'author_name': 'ALTER TABLE blog_posts ADD COLUMN author_name VARCHAR;',
        'meta_description': 'ALTER TABLE blog_posts ADD COLUMN meta_description TEXT;',
        'featured': 'ALTER TABLE blog_posts ADD COLUMN featured BOOLEAN DEFAULT FALSE;',
        'allow_comments': 'ALTER TABLE blog_posts ADD COLUMN allow_comments BOOLEAN DEFAULT TRUE;',
        'pin_to_top': 'ALTER TABLE blog_posts ADD COLUMN pin_to_top BOOLEAN DEFAULT FALSE;',
        'blog_category_id': 'ALTER TABLE blog_posts ADD COLUMN blog_category_id INTEGER REFERENCES blog_categories(id);'
    }
    
    added_columns = []
    
    with engine.connect() as conn:
        for column_name, sql in required_columns.items():
            if column_name not in existing_columns:
                try:
                    conn.execute(text(sql))
                    added_columns.append(column_name)
                    print(f"✅ Agregada columna: {column_name}")
                except Exception as e:
                    print(f"⚠️  Error agregando columna {column_name}: {e}")
        
        conn.commit()
    
    if added_columns:
        print(f"✅ Se agregaron {len(added_columns)} columnas: {', '.join(added_columns)}")
    else:
        print("✅ Todas las columnas ya existen")

def main():
    """Función principal"""
    print("🔧 Arreglando esquema de la base de datos...")
    
    try:
        # Conectar a la base de datos
        database_url = get_database_url()
        engine = create_engine(database_url)
        
        # Verificar conexión
        with engine.connect() as conn:
            result = conn.execute(text("SELECT 1"))
            print("✅ Conexión a la base de datos establecida")
        
        # Obtener columnas existentes
        existing_columns = get_existing_columns(engine)
        print(f"📋 Columnas existentes en blog_posts: {', '.join(existing_columns)}")
        
        # Agregar columnas faltantes
        add_missing_columns(engine, existing_columns)
        
        print("✅ Esquema de la base de datos actualizado correctamente")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main() 