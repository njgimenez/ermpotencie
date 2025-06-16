from sqlalchemy.orm import sessionmaker
from models import Base, Categoria, Alimento, User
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
            print("Usuario administrador creado exitosamente")
        else:
            print("El usuario administrador ya existe")
            
    except Exception as e:
        print(f"Error al inicializar la base de datos: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    init_db() 