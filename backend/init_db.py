from sqlalchemy.orm import sessionmaker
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
    {"nombre": "Lácteos"},
    {"nombre": "Carnes"},
    {"nombre": "Frutas"},
    {"nombre": "Verduras"},
    {"nombre": "Cereales"},
    {"nombre": "Bebidas"}
]

# Datos de ejemplo para alimentos con imágenes y marcas
alimentos = [
    {
        "nombre": "Leche Deslactosada",
        "marca": "Santa Clara",
        "porcion": "100 ml",
        "calorias": 50,
        "proteinas": 3.3,
        "carbohidratos": 4.8,
        "grasas": 1.5,
        "fibra": 0.0,
        "imagen": "/static/images/cropped_image_1.png",
        "categoria_id": 1
    },
    {
        "nombre": "Leche Deslactosada Light",
        "marca": "Santa Clara",
        "porcion": "100 ml",
        "calorias": 36,
        "proteinas": 3.4,
        "carbohidratos": 4.9,
        "grasas": 0.1,
        "fibra": 0.0,
        "imagen": "/static/images/cropped_image_2.png",
        "categoria_id": 1
    },
    {
        "nombre": "Leche con Proteína sabor Vainilla",
        "marca": "LALA",
        "porcion": "100 ml",
        "calorias": 71,
        "proteinas": 15.0,
        "carbohidratos": 5.0,
        "grasas": 1.0,
        "fibra": 0.0,
        "imagen": "/static/images/cropped_image_3.png",
        "categoria_id": 1
    },
    {
        "nombre": "Leche Entera Orgánica",
        "marca": "LALA",
        "porcion": "100 ml",
        "calorias": 58,
        "proteinas": 3.2,
        "carbohidratos": 4.7,
        "grasas": 3.0,
        "fibra": 0.0,
        "imagen": "/static/images/cropped_image_4.png",
        "categoria_id": 1
    },
    {
        "nombre": "Leche Semidescremada",
        "marca": "LALA",
        "porcion": "100 ml",
        "calorias": 46,
        "proteinas": 3.3,
        "carbohidratos": 4.8,
        "grasas": 1.5,
        "fibra": 0.0,
        "imagen": "/static/images/cropped_image_5.png",
        "categoria_id": 1
    },
    {
        "nombre": "Leche Fresca Deslactosada",
        "marca": "LALA",
        "porcion": "100 ml",
        "calorias": 42,
        "proteinas": 3.2,
        "carbohidratos": 4.8,
        "grasas": 1.2,
        "fibra": 0.0,
        "imagen": "/static/images/cropped_image_6.png",
        "categoria_id": 1
    }
]

def init_db():
    try:
        # Insertar categorías
        for categoria_data in categorias:
            categoria = Categoria(**categoria_data)
            db.add(categoria)
        db.commit()

        # Insertar alimentos
        for alimento_data in alimentos:
            alimento = Alimento(**alimento_data)
            db.add(alimento)
        db.commit()

        # Verificar si ya existe un usuario administrador
        admin = db.query(User).filter(User.username == "admin").first()
        if not admin:
            # Crear usuario administrador
            admin = User(
                username="admin",
                password=get_password_hash("admin123"),  # Contraseña inicial
                role="admin",  # Usamos el string directamente ya que es un Enum
                is_first_login=True,
                created_at=datetime.utcnow(),
                expires_at=datetime.utcnow() + timedelta(days=365),  # 1 año
                is_active=True
            )
            db.add(admin)
            db.commit()
            db.refresh(admin)
            print("Usuario administrador creado exitosamente")
        else:
            print("El usuario administrador ya existe")

        # Datos de ejemplo para Blog Posts
        blog_posts_data = [
            {
                "title": "Los Secretos de una Nutrición Óptima",
                "content": "Descubre cómo pequeños cambios en tu dieta pueden llevar a grandes mejoras en tu energía y bienestar general. Incluye consejos prácticos y fáciles de implementar.",
                "image_url": "https://via.placeholder.com/600x400/98C1D9/FFFFFF?text=Nutricion",
            },
            {
                "title": "Entrenamiento y Dieta: La Combinación Perfecta",
                "content": "Aprende a sincronizar tu alimentación con tu rutina de ejercicios para maximizar tus resultados. Desde la pre-entrenamiento hasta la recuperación.",
                "image_url": "https://via.placeholder.com/600x400/EE6C4D/FFFFFF?text=Entrenamiento",
            },
            {
                "title": "Recetas Saludables para Cada Día",
                "content": "Una colección de recetas nutritivas y deliciosas que te ayudarán a mantener una dieta equilibrada sin sacrificar el sabor. ¡Ideales para toda la familia!",
                "image_url": "https://via.placeholder.com/600x400/3D5A80/FFFFFF?text=Recetas",
            },
        ]

        # Insertar Blog Posts
        for post_data in blog_posts_data:
            # Asegúrate de que `admin` ya tiene un `id` después de ser commiteado y refrescado
            db_post = BlogPost(
                **post_data,
                author_id=admin.id, # Usar el ID del admin
                published_at=datetime.utcnow(),
                last_updated_at=datetime.utcnow()
            )
            db.add(db_post)
        db.commit()
        print("Publicaciones de blog de ejemplo insertadas exitosamente")
            
    except Exception as e:
        print(f"Error al inicializar la base de datos: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    init_db() 