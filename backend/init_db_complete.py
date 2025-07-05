import os
import json
from sqlalchemy.orm import sessionmaker
from models import Base, Categoria, Alimento, User, BlogPost, Tag, BlogCategory, BlogPostTag
from database import engine, SessionLocal
from auth import get_password_hash
from datetime import datetime, timedelta
from sqlalchemy.sql import text
from sqlalchemy import inspect

def load_local_data():
    """Cargar datos del archivo JSON extraído de la base local"""
    try:
        with open('all_data.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print("❌ Archivo all_data.json no encontrado. Ejecuta primero extract_all_data.py")
        return None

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
            
    except Exception as e:
        print(f"⚠️  Error verificando esquema: {e}")

def init_db_complete():
    """Inicializar la base de datos con todos los datos de la base local"""
    try:
        # Cargar datos locales
        local_data = load_local_data()
        if not local_data:
            return False
        
        # Verificar conexión a la base de datos
        print("🔍 Verificando conexión a la base de datos...")
        db = SessionLocal()
        db.execute(text("SELECT 1"))
        print("✅ Conexión a la base de datos establecida")
        
        # Arreglar esquema
        fix_database_schema()
        
        # Crear las tablas si no existen
        print("🔧 Creando tablas si no existen...")
        Base.metadata.create_all(bind=engine)
        
        # Limpiar datos existentes (DROP ALL)
        print("🗑️  Limpiando datos existentes...")
        with engine.connect() as conn:
            # Deshabilitar foreign key checks temporalmente
            conn.execute(text("SET session_replication_role = replica;"))
            
            # Eliminar datos de todas las tablas
            tables_to_clear = [
                'blogpost_tag', 'blog_posts', 'blog_categories', 'tags',
                'alimentos', 'categorias', 'users', 'alembic_version'
            ]
            
            for table in tables_to_clear:
                try:
                    conn.execute(text(f"DELETE FROM {table}"))
                    print(f"  ✅ Limpiada tabla: {table}")
                except Exception as e:
                    print(f"  ⚠️  Error limpiando {table}: {e}")
            
            # Rehabilitar foreign key checks
            conn.execute(text("SET session_replication_role = DEFAULT;"))
            conn.commit()
        
        print("✅ Datos existentes eliminados")
        
        # Insertar datos en el orden correcto (respetando foreign keys)
        
        # 1. Insertar categorías
        print("📝 Insertando categorías...")
        for categoria_data in local_data.get('categorias', []):
            categoria = Categoria(**categoria_data)
            db.add(categoria)
        db.commit()
        print(f"✅ {len(local_data.get('categorias', []))} categorías insertadas")
        
        # 2. Insertar alimentos
        print("📝 Insertando alimentos...")
        for alimento_data in local_data.get('alimentos', []):
            alimento = Alimento(**alimento_data)
            db.add(alimento)
        db.commit()
        print(f"✅ {len(local_data.get('alimentos', []))} alimentos insertados")
        
        # 3. Insertar usuarios
        print("📝 Insertando usuarios...")
        for user_data in local_data.get('users', []):
            # Convertir fechas de string a datetime
            if user_data.get("created_at"):
                user_data["created_at"] = datetime.fromisoformat(user_data["created_at"])
            if user_data.get("expires_at"):
                user_data["expires_at"] = datetime.fromisoformat(user_data["expires_at"])
            
            user = User(**user_data)
            db.add(user)
        db.commit()
        print(f"✅ {len(local_data.get('users', []))} usuarios insertados")
        
        # 4. Insertar blog categories
        print("📝 Insertando categorías del blog...")
        for cat_data in local_data.get('blog_categories', []):
            blog_cat = BlogCategory(**cat_data)
            db.add(blog_cat)
        db.commit()
        print(f"✅ {len(local_data.get('blog_categories', []))} categorías del blog insertadas")
        
        # 5. Insertar tags
        print("📝 Insertando tags...")
        for tag_data in local_data.get('tags', []):
            tag = Tag(**tag_data)
            db.add(tag)
        db.commit()
        print(f"✅ {len(local_data.get('tags', []))} tags insertados")
        
        # 6. Insertar Blog Posts
        print("📝 Insertando posts del blog...")
        for post_data in local_data.get('blog_posts', []):
            # Convertir fechas de string a datetime
            if post_data.get("published_at"):
                post_data["published_at"] = datetime.fromisoformat(post_data["published_at"])
            if post_data.get("last_updated_at"):
                post_data["last_updated_at"] = datetime.fromisoformat(post_data["last_updated_at"])
            
            # Actualizar URLs de imágenes para producción
            if post_data.get("image_url") and post_data["image_url"].startswith("http://localhost:8001"):
                post_data["image_url"] = post_data["image_url"].replace(
                    "http://localhost:8001", 
                    "https://nutri-backend.fly.dev"
                )
            
            db_post = BlogPost(**post_data)
            db.add(db_post)
        db.commit()
        print(f"✅ {len(local_data.get('blog_posts', []))} posts del blog insertados")
        
        # 7. Insertar blogpost_tag (relaciones)
        print("📝 Insertando relaciones blogpost_tag...")
        for relation_data in local_data.get('blogpost_tag', []):
            relation = BlogPostTag(**relation_data)
            db.add(relation)
        db.commit()
        print(f"✅ {len(local_data.get('blogpost_tag', []))} relaciones blogpost_tag insertadas")
        
        # 8. Insertar alembic_version
        print("📝 Insertando versión de alembic...")
        for version_data in local_data.get('alembic_version', []):
            with engine.connect() as conn:
                conn.execute(text(f"INSERT INTO alembic_version (version_num) VALUES ('{version_data['version_num']}')"))
                conn.commit()
        print(f"✅ {len(local_data.get('alembic_version', []))} versiones de alembic insertadas")
        
        print("\n🎉 ¡Base de datos inicializada completamente!")
        print("📊 Resumen de datos insertados:")
        for table, data in local_data.items():
            print(f"  - {table}: {len(data)} registros")
            
    except Exception as e:
        print(f"❌ Error al inicializar la base de datos: {e}")
        print("🔄 Continuando sin inicializar datos...")
        db.rollback()
        return False
    finally:
        db.close()
    
    return True

if __name__ == "__main__":
    init_db_complete() 