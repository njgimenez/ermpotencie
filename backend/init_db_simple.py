from sqlalchemy.orm import sessionmaker
from models import Base, Categoria, Alimento, User, BlogPost, Tag, BlogCategory
from database import engine, SessionLocal
from auth import get_password_hash
from datetime import datetime, timedelta
from sqlalchemy.sql import text
from sqlalchemy import inspect

def init_db_simple():
    """Inicializar la base de datos con todos los datos necesarios"""
    try:
        print("🔍 Verificando conexión a la base de datos...")
        db = SessionLocal()
        db.execute(text("SELECT 1"))
        print("✅ Conexión a la base de datos establecida")
        
        # Crear las tablas si no existen
        print("🔧 Creando tablas si no existen...")
        Base.metadata.create_all(bind=engine)
        
        # Limpiar datos existentes
        print("🗑️  Limpiando datos existentes...")
        with engine.connect() as conn:
            conn.execute(text("SET session_replication_role = replica;"))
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
            conn.execute(text("SET session_replication_role = DEFAULT;"))
            conn.commit()
        
        # Datos de categorías
        categorias = [
            {"id": 1, "nombre": "Lácteos"},
            {"id": 2, "nombre": "Carnes"},
            {"id": 3, "nombre": "Frutas"},
            {"id": 4, "nombre": "Verduras"},
            {"id": 5, "nombre": "Cereales"},
            {"id": 6, "nombre": "Bebidas"}
        ]
        
        # Datos de alimentos
        alimentos = [
            {"id": 1, "nombre": "Leche Deslactosada", "marca": "Santa Clara", "porcion": "100 ml", "calorias": 50.0, "proteinas": 3.3, "carbohidratos": 4.8, "grasas": 1.5, "fibra": 0.0, "imagen": "/static/images/cropped_image_1.png", "categoria_id": None},
            {"id": 2, "nombre": "Leche Deslactosada Light", "marca": "Santa Clara", "porcion": "100 ml", "calorias": 36.0, "proteinas": 3.4, "carbohidratos": 4.9, "grasas": 0.1, "fibra": 0.0, "imagen": "/static/images/cropped_image_2.png", "categoria_id": None},
            {"id": 3, "nombre": "Leche con Proteína sabor Vainilla", "marca": "LALA", "porcion": "100 ml", "calorias": 71.0, "proteinas": 15.0, "carbohidratos": 5.0, "grasas": 1.0, "fibra": 0.0, "imagen": "/static/images/cropped_image_3.png", "categoria_id": None},
            {"id": 4, "nombre": "Leche Entera Orgánica", "marca": "LALA", "porcion": "100 ml", "calorias": 58.0, "proteinas": 3.2, "carbohidratos": 4.7, "grasas": 3.0, "fibra": 0.0, "imagen": "/static/images/cropped_image_4.png", "categoria_id": None},
            {"id": 5, "nombre": "Leche Semidescremada", "marca": "LALA", "porcion": "100 ml", "calorias": 46.0, "proteinas": 3.3, "carbohidratos": 4.8, "grasas": 1.5, "fibra": 0.0, "imagen": "/static/images/cropped_image_5.png", "categoria_id": None},
            {"id": 6, "nombre": "Leche Fresca Deslactosada", "marca": "LALA", "porcion": "100 ml", "calorias": 42.0, "proteinas": 3.2, "carbohidratos": 4.8, "grasas": 1.2, "fibra": 0.0, "imagen": "/static/images/cropped_image_6.png", "categoria_id": None},
            {"id": 7, "nombre": "Arroz Integral", "marca": "Costeño", "porcion": "750 g", "calorias": 1500.0, "proteinas": 0.0, "carbohidratos": 0.0, "grasas": 0.0, "fibra": 0.0, "imagen": "https://plazavea.vteximg.com.br/arquivos/ids/27595661-450-450/912752.jpg?v=638319169622030000", "categoria_id": 5}
        ]
        
        # Datos de usuarios
        users = [
            {"id": 1, "username": "admin", "password": "$2b$12$nlVIYHFtPmIN/Gx8lOa9DOpvQMrOGEIVIcSl6K9WSY57fdYPyof5y", "role": "ADMIN", "is_first_login": False, "created_at": datetime.fromisoformat("2025-06-15T19:11:03.242329-05:00"), "expires_at": datetime.fromisoformat("2026-06-15T19:11:03.242353-05:00"), "is_active": True},
            {"id": 2, "username": "ngimenez", "password": "$2b$12$h8MHlLEGS39/uRlD0fwU/u4ZC.UrYOW806U2oeDhlYyKV2FuwH8pm", "role": "PACIENTE", "is_first_login": False, "created_at": datetime.fromisoformat("2025-06-15T14:39:09.502640-05:00"), "expires_at": datetime.fromisoformat("2025-07-15T19:39:09.729436-05:00"), "is_active": True},
            {"id": 3, "username": "mmujica", "password": "$2b$12$E95dAOHt3Yj9mOC9URsSI.UExYH2sfYxsNofVINdr.j0V5L/G/Pum", "role": "PACIENTE", "is_first_login": False, "created_at": datetime.fromisoformat("2025-06-15T15:02:40.187235-05:00"), "expires_at": datetime.fromisoformat("2025-07-15T20:02:40.426672-05:00"), "is_active": True},
            {"id": 4, "username": "pperez", "password": "$2b$12$TZe3BU6xX1f5vzJrc.vsE.PlglZktdM7AFFcla2KB/rY7L4usnk62", "role": "PACIENTE", "is_first_login": False, "created_at": datetime.fromisoformat("2025-06-15T15:05:04.414916-05:00"), "expires_at": datetime.fromisoformat("2025-07-15T20:05:04.643309-05:00"), "is_active": True},
            {"id": 5, "username": "Gandres", "password": "$2b$12$c/QwMU8UMMrtVexIUJO/ueOW.a4QROojdGd6D88SAep/4LwptJVt.", "role": "PACIENTE", "is_first_login": False, "created_at": datetime.fromisoformat("2025-06-15T21:26:34.095436-05:00"), "expires_at": datetime.fromisoformat("2025-07-16T02:26:34.354436-05:00"), "is_active": True}
        ]
        
        # Datos de blog categories
        blog_categories = [
            {"id": 3, "nombre": "Nutrición"},
            {"id": 4, "nombre": "Salud"}
        ]
        
        # Datos de tags
        tags = [
            {"id": 1, "nombre": "nutrición", "descripcion": "Artículos sobre nutrición y alimentación saludable"},
            {"id": 2, "nombre": "salud", "descripcion": "Consejos y tips para mantener una buena salud"},
            {"id": 3, "nombre": "dieta", "descripcion": "Información sobre dietas y planes alimenticios"},
            {"id": 4, "nombre": "ejercicio", "descripcion": "Rutinas y consejos de ejercicio físico"},
            {"id": 5, "nombre": "bienestar", "descripcion": "Consejos para mejorar el bienestar general"},
            {"id": 6, "nombre": "hidratación", "descripcion": "Importancia de la hidratación y consejos"},
            {"id": 7, "nombre": "superalimentos", "descripcion": "Información sobre alimentos con propiedades especiales"},
            {"id": 8, "nombre": "carbohidratos", "descripcion": "Todo sobre carbohidratos y su importancia"},
            {"id": 9, "nombre": "proteínas", "descripcion": "Información sobre proteínas y su función"},
            {"id": 10, "nombre": "grasas", "descripcion": "Tipos de grasas y su impacto en la salud"},
            {"id": 11, "nombre": "vitaminas", "descripcion": "Vitaminas esenciales y sus beneficios"},
            {"id": 12, "nombre": "minerales", "descripcion": "Minerales importantes para la salud"},
            {"id": 13, "nombre": "fibra", "descripcion": "Importancia de la fibra en la alimentación"},
            {"id": 14, "nombre": "antioxidantes", "descripcion": "Antioxidantes y sus beneficios para la salud"},
            {"id": 15, "nombre": "omega-3", "descripcion": "Ácidos grasos omega-3 y sus beneficios"},
            {"id": 16, "nombre": "planificación", "descripcion": "Consejos para planificar comidas saludables"}
        ]
        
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
        for user_data in users:
            user = User(**user_data)
            db.add(user)
        db.commit()
        print(f"✅ {len(users)} usuarios insertados")
        
        print("📝 Insertando categorías del blog...")
        for cat_data in blog_categories:
            blog_cat = BlogCategory(**cat_data)
            db.add(blog_cat)
        db.commit()
        print(f"✅ {len(blog_categories)} categorías del blog insertadas")
        
        print("📝 Insertando tags...")
        for tag_data in tags:
            tag = Tag(**tag_data)
            db.add(tag)
        db.commit()
        print(f"✅ {len(tags)} tags insertados")
        
        print("📝 Insertando posts del blog...")
        blog_posts = [
            {
                "id": 5, "title": "Beneficios de una dieta equilibrada",
                "content": "<h2>¿Qué es una dieta equilibrada?</h2><p>Una dieta equilibrada es aquella que proporciona todos los nutrientes necesarios en las cantidades adecuadas para mantener una buena salud.</p>",
                "image_url": "https://images.unsplash.com/photo-1490645935967-10de6ba17061?w=800&h=400&fit=crop",
                "status": "PUBLISHED", "published_at": datetime.fromisoformat("2025-06-26T19:36:33.394278-05:00"),
                "last_updated_at": datetime.fromisoformat("2025-06-27T11:43:59.633260-05:00"), "author_id": 1,
                "excerpt": "Descubre cómo una alimentación balanceada puede transformar tu salud física y mental.",
                "category": "Nutrición", "author_name": "admin", "meta_description": "Descubre los beneficios de una dieta equilibrada.",
                "featured": True, "allow_comments": True, "pin_to_top": False, "blog_category_id": 3
            },
            {
                "id": 6, "title": "Mitos y realidades sobre los carbohidratos",
                "content": "<h2>Los carbohidratos no son el enemigo</h2><p>Durante años, los carbohidratos han sido demonizados en las dietas populares. Sin embargo, son una parte esencial de una alimentación saludable.</p>",
                "image_url": "https://images.unsplash.com/photo-1519996529931-28324d5a630e?w=800&h=400&fit=crop",
                "status": "PUBLISHED", "published_at": datetime.fromisoformat("2025-06-24T19:36:33.394570-05:00"),
                "last_updated_at": datetime.fromisoformat("2025-06-27T11:44:12.954235-05:00"), "author_id": 1,
                "excerpt": "Desmentimos las creencias populares sobre este macronutriente esencial.",
                "category": "Nutrición", "author_name": "admin", "meta_description": "Descubre la verdad sobre los carbohidratos.",
                "featured": False, "allow_comments": True, "pin_to_top": False, "blog_category_id": 3
            }
        ]
        
        for post_data in blog_posts:
            db_post = BlogPost(**post_data)
            db.add(db_post)
        db.commit()
        print(f"✅ {len(blog_posts)} posts del blog insertados")
        
        print("📝 Insertando versión de alembic...")
        with engine.connect() as conn:
            conn.execute(text("INSERT INTO alembic_version (version_num) VALUES ('2223790249f1')"))
            conn.commit()
        print("✅ Versión de alembic insertada")
        
        print("\n🎉 ¡Base de datos inicializada completamente!")
        print("📊 Resumen de datos insertados:")
        print(f"  - categorias: {len(categorias)}")
        print(f"  - alimentos: {len(alimentos)}")
        print(f"  - users: {len(users)}")
        print(f"  - blog_categories: {len(blog_categories)}")
        print(f"  - tags: {len(tags)}")
        print(f"  - blog_posts: {len(blog_posts)}")
        print("  - alembic_version: 1")
            
    except Exception as e:
        print(f"❌ Error al inicializar la base de datos: {e}")
        db.rollback()
        return False
    finally:
        db.close()
    
    return True

if __name__ == "__main__":
    init_db_simple() 