#!/usr/bin/env python3
"""
Script para extraer datos actuales de la base local y generar código para init_db.py
"""

import os
import sys
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from datetime import datetime

# URL de la base de datos local
LOCAL_DB_URL = "postgresql://ngimenez78:StandfordA4@localhost:5433/nutrinfo"

def connect_to_local_db():
    """Conecta a la base de datos local"""
    engine = create_engine(LOCAL_DB_URL)
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    return SessionLocal()

def export_categorias(db):
    """Exporta categorías"""
    print("📋 Exportando categorías...")
    categorias = db.execute(text("SELECT * FROM categorias ORDER BY id")).fetchall()
    
    categorias_code = []
    for cat in categorias:
        categorias_code.append(f'    {{"nombre": "{cat.nombre}"}}')
    
    return categorias_code

def export_alimentos(db):
    """Exporta alimentos"""
    print("🍎 Exportando alimentos...")
    alimentos = db.execute(text("""
        SELECT a.*, c.nombre as categoria_nombre 
        FROM alimentos a 
        LEFT JOIN categorias c ON a.categoria_id = c.id 
        ORDER BY a.id
    """)).fetchall()
    
    alimentos_code = []
    for al in alimentos:
        alimento_dict = {
            "nombre": al.nombre,
            "marca": al.marca or None,
            "porcion": al.porcion,
            "calorias": float(al.calorias),
            "proteinas": float(al.proteinas),
            "carbohidratos": float(al.carbohidratos),
            "grasas": float(al.grasas),
            "fibra": float(al.fibra) if al.fibra else None,
            "imagen": al.imagen,
            "categoria_id": al.categoria_id
        }
        
        # Convertir a código Python
        alimento_code = "    {\n"
        for key, value in alimento_dict.items():
            if value is None:
                alimento_code += f'        "{key}": None,\n'
            elif isinstance(value, str):
                alimento_code += f'        "{key}": "{value}",\n'
            elif isinstance(value, float):
                alimento_code += f'        "{key}": {value},\n'
            else:
                alimento_code += f'        "{key}": {value},\n'
        alimento_code = alimento_code.rstrip(',\n') + "\n    }"
        alimentos_code.append(alimento_code)
    
    return alimentos_code

def export_users(db):
    """Exporta usuarios"""
    print("👤 Exportando usuarios...")
    users = db.execute(text("SELECT * FROM users ORDER BY id")).fetchall()
    
    users_code = []
    for user in users:
        user_dict = {
            "username": user.username,
            "password": user.password,  # Ya está hasheada
            "role": user.role,
            "is_first_login": user.is_first_login,
            "created_at": user.created_at.isoformat() if user.created_at else None,
            "expires_at": user.expires_at.isoformat() if user.expires_at else None,
            "is_active": user.is_active
        }
        
        user_code = "    {\n"
        for key, value in user_dict.items():
            if value is None:
                user_code += f'        "{key}": None,\n'
            elif isinstance(value, str):
                user_code += f'        "{key}": "{value}",\n'
            elif isinstance(value, bool):
                user_code += f'        "{key}": {str(value)},\n'
            else:
                user_code += f'        "{key}": {value},\n'
        user_code = user_code.rstrip(',\n') + "\n    }"
        users_code.append(user_code)
    
    return users_code

def export_blog_posts(db):
    """Exporta posts del blog"""
    print("📝 Exportando posts del blog...")
    posts = db.execute(text("""
        SELECT bp.*, u.username as author_username 
        FROM blog_posts bp 
        LEFT JOIN users u ON bp.author_id = u.id 
        ORDER BY bp.id
    """)).fetchall()
    
    posts_code = []
    for post in posts:
        post_dict = {
            "title": post.title,
            "content": post.content,
            "image_url": post.image_url,
            "status": post.status,
            "published_at": post.published_at.isoformat() if post.published_at else None,
            "last_updated_at": post.last_updated_at.isoformat() if post.last_updated_at else None,
            "author_id": post.author_id
        }
        
        post_code = "    {\n"
        for key, value in post_dict.items():
            if value is None:
                post_code += f'        "{key}": None,\n'
            elif isinstance(value, str):
                # Escapar comillas en el contenido
                if key == "content":
                    value = value.replace('"', '\\"').replace('\n', '\\n')
                post_code += f'        "{key}": "{value}",\n'
            else:
                post_code += f'        "{key}": {value},\n'
        post_code = post_code.rstrip(',\n') + "\n    }"
        posts_code.append(post_code)
    
    return posts_code

def generate_init_db_code(categorias_code, alimentos_code, users_code, posts_code):
    """Genera el código completo para init_db.py"""
    
    template = f'''from sqlalchemy.orm import sessionmaker
from models import Base, Categoria, Alimento, User, BlogPost
from database import engine, SessionLocal
from auth import get_password_hash
from datetime import datetime, timedelta

# Eliminar tablas existentes (¡solo para desarrollo!)
Base.metadata.drop_all(bind=engine)

# Crear la base de datos y las tablas
Base.metadata.create_all(bind=engine)

# Crear una sesión
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
db = SessionLocal()

# Datos de ejemplo para categorías
categorias = [
{chr(10).join(categorias_code)}
]

# Datos de ejemplo para alimentos con imágenes y marcas
alimentos = [
{chr(10).join(alimentos_code)}
]

# Datos de usuarios
users_data = [
{chr(10).join(users_code)}
]

# Datos de posts del blog
blog_posts_data = [
{chr(10).join(posts_code)}
]

def init_db():
    try:
        # Insertar categorías
        for categoria_data in categorias:
            categoria = Categoria(**categoria_data)
            db.add(categoria)
        db.commit()
        print("✅ Categorías insertadas exitosamente")

        # Insertar alimentos
        for alimento_data in alimentos:
            alimento = Alimento(**alimento_data)
            db.add(alimento)
        db.commit()
        print("✅ Alimentos insertados exitosamente")

        # Insertar usuarios
        for user_data in users_data:
            # Convertir fechas de string a datetime
            if user_data.get("created_at"):
                user_data["created_at"] = datetime.fromisoformat(user_data["created_at"])
            if user_data.get("expires_at"):
                user_data["expires_at"] = datetime.fromisoformat(user_data["expires_at"])
            
            user = User(**user_data)
            db.add(user)
        db.commit()
        print("✅ Usuarios insertados exitosamente")

        # Insertar Blog Posts
        for post_data in blog_posts_data:
            # Convertir fechas de string a datetime
            if post_data.get("published_at"):
                post_data["published_at"] = datetime.fromisoformat(post_data["published_at"])
            if post_data.get("last_updated_at"):
                post_data["last_updated_at"] = datetime.fromisoformat(post_data["last_updated_at"])
            
            db_post = BlogPost(**post_data)
            db.add(db_post)
        db.commit()
        print("✅ Posts del blog insertados exitosamente")
            
    except Exception as e:
        print(f"❌ Error al inicializar la base de datos: {{e}}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    init_db()
'''
    
    return template

def main():
    """Función principal"""
    print("🚀 Iniciando exportación de datos de la base local...")
    
    try:
        # Conectar a la base local
        db = connect_to_local_db()
        
        # Exportar datos
        categorias_code = export_categorias(db)
        alimentos_code = export_alimentos(db)
        users_code = export_users(db)
        posts_code = export_blog_posts(db)
        
        # Generar código
        init_db_code = generate_init_db_code(categorias_code, alimentos_code, users_code, posts_code)
        
        # Guardar en archivo
        with open('init_db_updated.py', 'w', encoding='utf-8') as f:
            f.write(init_db_code)
        
        print(f"✅ Datos exportados exitosamente:")
        print(f"   - {len(categorias_code)} categorías")
        print(f"   - {len(alimentos_code)} alimentos")
        print(f"   - {len(users_code)} usuarios")
        print(f"   - {len(posts_code)} posts del blog")
        print(f"📁 Archivo generado: init_db_updated.py")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False
    finally:
        if 'db' in locals():
            db.close()
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 