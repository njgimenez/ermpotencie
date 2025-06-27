#!/usr/bin/env python3
"""
Script de migración para actualizar la tabla blog_posts con nuevos campos
"""

import os
import sys
from sqlalchemy import create_engine, text, MetaData, Table, Column, String, Text, Boolean, DateTime, Enum, ARRAY
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import enum

# Agregar el directorio actual al path para importar los módulos
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database import DATABASE_URL
from models import PostStatus

def migrate_blog_table():
    """Migrar la tabla blog_posts para agregar los nuevos campos"""
    
    engine = create_engine(DATABASE_URL)
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    db = SessionLocal()
    
    try:
        print("🔄 Iniciando migración de la tabla blog_posts...")
        
        # Verificar si la tabla existe
        inspector = db.get_bind().dialect.inspector(db.get_bind())
        existing_tables = inspector.get_table_names()
        
        if 'blog_posts' not in existing_tables:
            print("❌ La tabla blog_posts no existe. Creando tabla completa...")
            create_complete_table(db)
        else:
            print("✅ La tabla blog_posts existe. Verificando campos...")
            existing_columns = [col['name'] for col in inspector.get_columns('blog_posts')]
            add_missing_columns(db, existing_columns)
        
        print("✅ Migración completada exitosamente!")
        
    except Exception as e:
        print(f"❌ Error durante la migración: {e}")
        db.rollback()
        raise
    finally:
        db.close()

def create_complete_table(db):
    """Crear la tabla blog_posts, tags, blog_categories y la tabla de asociación"""
    create_table_sql = """
    CREATE TABLE IF NOT EXISTS blog_categories (
        id SERIAL PRIMARY KEY,
        nombre VARCHAR UNIQUE NOT NULL
    );
    CREATE TABLE IF NOT EXISTS tags (
        id SERIAL PRIMARY KEY,
        nombre VARCHAR UNIQUE NOT NULL
    );
    CREATE TABLE IF NOT EXISTS blogpost_tag (
        blog_post_id INTEGER REFERENCES blog_posts(id) ON DELETE CASCADE,
        tag_id INTEGER REFERENCES tags(id) ON DELETE CASCADE,
        PRIMARY KEY (blog_post_id, tag_id)
    );
    """
    db.execute(text(create_table_sql))
    db.commit()
    print("✅ Tablas blog_posts, tags, blog_categories y blogpost_tag creadas")

def add_missing_columns(db, existing_columns):
    """Agregar columnas faltantes a la tabla existente"""
    
    columns_to_add = {
        'excerpt': 'ALTER TABLE blog_posts ADD COLUMN excerpt TEXT;',
        'image_url': 'ALTER TABLE blog_posts ADD COLUMN image_url VARCHAR;',
        'status': 'ALTER TABLE blog_posts ADD COLUMN status VARCHAR NOT NULL DEFAULT \'draft\';',
        'publish_date': 'ALTER TABLE blog_posts ADD COLUMN publish_date TIMESTAMP WITH TIME ZONE;',
        'published_at': 'ALTER TABLE blog_posts ADD COLUMN published_at TIMESTAMP WITH TIME ZONE;',
        'last_updated_at': 'ALTER TABLE blog_posts ADD COLUMN last_updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP;',
        'category': 'ALTER TABLE blog_posts ADD COLUMN category VARCHAR;',
        'tags': 'ALTER TABLE blog_posts ADD COLUMN tags VARCHAR[] DEFAULT \'{}\';',
        'author_name': 'ALTER TABLE blog_posts ADD COLUMN author_name VARCHAR;',
        'meta_description': 'ALTER TABLE blog_posts ADD COLUMN meta_description TEXT;',
        'featured': 'ALTER TABLE blog_posts ADD COLUMN featured BOOLEAN DEFAULT FALSE;',
        'allow_comments': 'ALTER TABLE blog_posts ADD COLUMN allow_comments BOOLEAN DEFAULT TRUE;',
        'pin_to_top': 'ALTER TABLE blog_posts ADD COLUMN pin_to_top BOOLEAN DEFAULT FALSE;'
    }
    
    added_columns = []
    
    for column_name, sql in columns_to_add.items():
        if column_name not in existing_columns:
            try:
                db.execute(text(sql))
                added_columns.append(column_name)
                print(f"✅ Agregada columna: {column_name}")
            except Exception as e:
                print(f"⚠️  Error agregando columna {column_name}: {e}")
    
    if added_columns:
        db.commit()
        print(f"✅ Se agregaron {len(added_columns)} columnas: {', '.join(added_columns)}")
    else:
        print("✅ Todas las columnas ya existen")

def add_sample_data():
    """Agregar datos de ejemplo para probar las nuevas funcionalidades"""
    
    engine = create_engine(DATABASE_URL)
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    db = SessionLocal()
    
    try:
        print("🔄 Agregando datos de ejemplo...")
        
        # Verificar si ya hay posts
        existing_posts = db.execute(text("SELECT COUNT(*) FROM blog_posts")).scalar()
        
        if existing_posts == 0:
            # Insertar posts de ejemplo
            sample_posts = [
                {
                    'title': 'Beneficios de una dieta equilibrada',
                    'excerpt': 'Descubre cómo una alimentación balanceada puede transformar tu salud física y mental.',
                    'content': '<h2>Introducción</h2><p>Una dieta equilibrada es fundamental para mantener una buena salud...</p>',
                    'image_url': 'https://via.placeholder.com/400x250/FFDDC1/808080?text=Dieta+Equilibrada',
                    'status': 'published',
                    'published_at': datetime.now(),
                    'category': 'nutricion',
                    'tags': ['dieta', 'salud', 'nutricion'],
                    'author_id': 1,  # Asumiendo que el admin tiene ID 1
                    'author_name': 'Admin',
                    'meta_description': 'Descubre los beneficios de una dieta equilibrada para tu salud física y mental.',
                    'featured': True,
                    'allow_comments': True,
                    'pin_to_top': False
                },
                {
                    'title': 'Mitos y realidades sobre los carbohidratos',
                    'excerpt': 'Desmentimos las creencias populares y te contamos la verdad sobre este macronutriente esencial.',
                    'content': '<h2>Los carbohidratos no son el enemigo</h2><p>Muchas personas creen que los carbohidratos son malos...</p>',
                    'image_url': 'https://via.placeholder.com/400x250/FFECB3/808080?text=Carbohidratos',
                    'status': 'published',
                    'published_at': datetime.now(),
                    'category': 'nutricion',
                    'tags': ['carbohidratos', 'mitos', 'nutricion'],
                    'author_id': 1,
                    'author_name': 'Admin',
                    'meta_description': 'Descubre la verdad sobre los carbohidratos y por qué son importantes para tu dieta.',
                    'featured': False,
                    'allow_comments': True,
                    'pin_to_top': False
                },
                {
                    'title': 'La importancia de la hidratación',
                    'excerpt': 'No solo es beber agua, sino entender por qué es vital para cada función de tu cuerpo.',
                    'content': '<h2>¿Por qué es importante la hidratación?</h2><p>El agua es esencial para todas las funciones corporales...</p>',
                    'image_url': 'https://via.placeholder.com/400x250/B2EBF2/808080?text=Hidratacion',
                    'status': 'published',
                    'published_at': datetime.now(),
                    'category': 'salud',
                    'tags': ['hidratacion', 'agua', 'salud'],
                    'author_id': 1,
                    'author_name': 'Admin',
                    'meta_description': 'Aprende por qué la hidratación es fundamental para tu salud y bienestar.',
                    'featured': False,
                    'allow_comments': True,
                    'pin_to_top': False
                }
            ]
            
            for post in sample_posts:
                db.execute(text("""
                    INSERT INTO blog_posts (
                        title, excerpt, content, image_url, status, published_at, 
                        category, tags, author_id, author_name, meta_description, 
                        featured, allow_comments, pin_to_top
                    ) VALUES (
                        :title, :excerpt, :content, :image_url, :status, :published_at,
                        :category, :tags, :author_id, :author_name, :meta_description,
                        :featured, :allow_comments, :pin_to_top
                    )
                """), post)
            
            db.commit()
            print(f"✅ Se agregaron {len(sample_posts)} posts de ejemplo")
        else:
            print("✅ Ya existen posts en la base de datos")
            
    except Exception as e:
        print(f"❌ Error agregando datos de ejemplo: {e}")
        db.rollback()
        raise
    finally:
        db.close()

if __name__ == "__main__":
    print("🚀 Iniciando migración del blog...")
    migrate_blog_table()
    add_sample_data()
    print("🎉 Migración completada!") 