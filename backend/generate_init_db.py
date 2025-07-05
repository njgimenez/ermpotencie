#!/usr/bin/env python3
"""
Script para generar un nuevo archivo init_db.py basado en los datos actuales
del archivo all_data.json
"""

import json
import os

def load_current_data():
    """Cargar los datos actuales del archivo all_data.json"""
    try:
        with open('all_data.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"❌ Error cargando all_data.json: {e}")
        return None

def generate_init_db_content(all_data):
    """Generar el contenido del nuevo archivo init_db.py"""
    
    content = '''from sqlalchemy.orm import sessionmaker
from models import Base, Categoria, Alimento, User, BlogPost, Tag, BlogCategory
from database import engine, SessionLocal
from auth import get_password_hash
from datetime import datetime, timedelta
from sqlalchemy.sql import text
from sqlalchemy import inspect
import os

def fix_database_schema():
    """Arreglar el esquema de la base de datos agregando columnas faltantes"""
    print("🔧 Verificando y arreglando esquema de la base de datos...")
    
    try:
        # Obtener columnas existentes
        inspector = inspect(engine)
        columns = inspector.get_columns('blog_posts')
        existing_columns = [col['name'] for col in columns]
        
        print(f"📋 Columnas existentes en blog_posts: {', '.join(existing_columns)}")
        
        # Definir las columnas que deberían existir
        required_columns = {
            'excerpt': 'ALTER TABLE blog_posts ADD COLUMN excerpt TEXT;',
            'image_url': 'ALTER TABLE blog_posts ADD COLUMN image_url VARCHAR;',
            'status': 'ALTER TABLE blog_posts ADD COLUMN status VARCHAR NOT NULL DEFAULT \\'draft\\';',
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
            
    except Exception as e:
        print(f"⚠️  Error verificando esquema: {e}")

def init_db():
    """Inicializar la base de datos con todos los datos necesarios"""
    try:
        print("🔍 Verificando conexión a la base de datos...")
        db = SessionLocal()
        db.execute(text("SELECT 1"))
        print("✅ Conexión a la base de datos establecida")
        
        # Arreglar esquema antes de continuar
        fix_database_schema()
        
        # Crear las tablas si no existen
        print("🔧 Creando tablas si no existen...")
        Base.metadata.create_all(bind=engine)
        
        # Verificar si ya hay datos
        user_count = db.query(User).count()
        if user_count > 0:
            print(f"⚠️  Ya existen {user_count} usuarios en la base de datos. Saltando inicialización.")
            return True
        
        # Datos extraídos de la base de datos actual
'''
    
    # Agregar datos de categorías
    if 'categorias' in all_data and all_data['categorias']:
        content += f'''
        # Datos de categorías
        categorias = {json.dumps(all_data['categorias'], indent=8, ensure_ascii=False)}
'''
    
    # Agregar datos de alimentos
    if 'alimentos' in all_data and all_data['alimentos']:
        content += f'''
        # Datos de alimentos
        alimentos = {json.dumps(all_data['alimentos'], indent=8, ensure_ascii=False)}
'''
    
    # Agregar datos de usuarios
    if 'users' in all_data and all_data['users']:
        content += f'''
        # Datos de usuarios
        users_data = {json.dumps(all_data['users'], indent=8, ensure_ascii=False)}
'''
    
    # Agregar datos de blog_categories
    if 'blog_categories' in all_data and all_data['blog_categories']:
        content += f'''
        # Datos de categorías del blog
        blog_categories_data = {json.dumps(all_data['blog_categories'], indent=8, ensure_ascii=False)}
'''
    
    # Agregar datos de tags
    if 'tags' in all_data and all_data['tags']:
        content += f'''
        # Datos de tags
        tags_data = {json.dumps(all_data['tags'], indent=8, ensure_ascii=False)}
'''
    
    # Agregar datos de blog_posts
    if 'blog_posts' in all_data and all_data['blog_posts']:
        content += f'''
        # Datos de posts del blog
        blog_posts_data = {json.dumps(all_data['blog_posts'], indent=8, ensure_ascii=False)}
'''
    
    # Agregar datos de blogpost_tag
    if 'blogpost_tag' in all_data and all_data['blogpost_tag']:
        content += f'''
        # Datos de relación blogpost_tag
        blogpost_tag_data = {json.dumps(all_data['blogpost_tag'], indent=8, ensure_ascii=False)}
'''
    
    # Agregar datos de alembic_version
    if 'alembic_version' in all_data and all_data['alembic_version']:
        content += f'''
        # Datos de versión de alembic
        alembic_version_data = {json.dumps(all_data['alembic_version'], indent=8, ensure_ascii=False)}
'''
    
    # Continuar con la lógica de inserción
    content += '''
        
        # Insertar datos en orden
        print("📝 Insertando categorías...")
        for cat_data in categorias:
            categoria = Categoria(**cat_data)
            db.add(categoria)
        db.commit()
        print(f"✅ {len(categorias)} categorías insertadas")
        
        print("📝 Insertando alimentos...")
        for alimento_data in alimentos:
            alimento = Alimento(**alimento_data)
            db.add(alimento)
        db.commit()
        print(f"✅ {len(alimentos)} alimentos insertados")
        
        print("📝 Insertando usuarios...")
        for user_data in users_data:
            user = User(**user_data)
            db.add(user)
        db.commit()
        print(f"✅ {len(users_data)} usuarios insertados")
        
        print("📝 Insertando categorías del blog...")
        for cat_data in blog_categories_data:
            blog_cat = BlogCategory(**cat_data)
            db.add(blog_cat)
        db.commit()
        print(f"✅ {len(blog_categories_data)} categorías del blog insertadas")
        
        print("📝 Insertando tags...")
        for tag_data in tags_data:
            tag = Tag(**tag_data)
            db.add(tag)
        db.commit()
        print(f"✅ {len(tags_data)} tags insertados")
        
        print("📝 Insertando posts del blog...")
        for post_data in blog_posts_data:
            db_post = BlogPost(**post_data)
            db.add(db_post)
        db.commit()
        print(f"✅ {len(blog_posts_data)} posts del blog insertados")
        
        # Insertar relaciones blogpost_tag
        if blogpost_tag_data:
            print("📝 Insertando relaciones blogpost_tag...")
            with engine.connect() as conn:
                for relation_data in blogpost_tag_data:
                    conn.execute(text(
                        "INSERT INTO blogpost_tag (blog_post_id, tag_id) VALUES (:blog_post_id, :tag_id)"
                    ), relation_data)
                conn.commit()
            print(f"✅ {len(blogpost_tag_data)} relaciones blogpost_tag insertadas")
        
        # Insertar versión de alembic
        if alembic_version_data:
            print("📝 Insertando versión de alembic...")
            with engine.connect() as conn:
                for version_data in alembic_version_data:
                    conn.execute(text(
                        "INSERT INTO alembic_version (version_num) VALUES (:version_num)"
                    ), version_data)
                conn.commit()
            print("✅ Versión de alembic insertada")
        
        print("\\n🎉 ¡Base de datos inicializada completamente!")
        print("📊 Resumen de datos insertados:")
        print(f"  - categorias: {len(categorias)}")
        print(f"  - alimentos: {len(alimentos)}")
        print(f"  - users: {len(users_data)}")
        print(f"  - blog_categories: {len(blog_categories_data)}")
        print(f"  - tags: {len(tags_data)}")
        print(f"  - blog_posts: {len(blog_posts_data)}")
        if blogpost_tag_data:
            print(f"  - blogpost_tag: {len(blogpost_tag_data)}")
        if alembic_version_data:
            print(f"  - alembic_version: {len(alembic_version_data)}")
            
    except Exception as e:
        print(f"❌ Error al inicializar la base de datos: {e}")
        db.rollback()
        return False
    finally:
        db.close()
    
    return True

if __name__ == "__main__":
    init_db()
'''
    
    return content

def main():
    """Función principal"""
    print("📊 Cargando datos actuales de all_data.json...")
    all_data = load_current_data()
    
    if not all_data:
        print("❌ No se pudieron cargar los datos")
        return
    
    print("📋 Tablas encontradas en los datos:")
    for table, data in all_data.items():
        print(f"  - {table}: {len(data)} registros")
    
    print("\\n📝 Generando nuevo archivo init_db.py...")
    new_content = generate_init_db_content(all_data)
    
    # Guardar el archivo
    with open('init_db_new.py', 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print("✅ Archivo init_db_new.py generado exitosamente")
    print("\\n🔍 Revisa el archivo init_db_new.py antes de reemplazar el original")
    print("📝 Para aplicar los cambios:")
    print("   1. Revisa el contenido de init_db_new.py")
    print("   2. Si todo está correcto, ejecuta: mv init_db_new.py init_db.py")
    print("   3. Haz el deploy al servidor")

if __name__ == "__main__":
    main() 