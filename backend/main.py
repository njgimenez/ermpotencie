import os
import uuid
import base64
from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from datetime import datetime

import models
from database import engine, SessionLocal
from routers import blog, auth, users, alimentos, categorias, tags, blog_categories
from import_data import import_data # Importar la función de importación
from config import ALLOWED_ORIGINS, DEBUG, HOST, PORT
from init_db import init_db  # Solo importar la función de inicialización
# from init_db_simple import init_db_simple  # Importar la función de inicialización simple

# Crear todas las tablas definidas en models.py con manejo de errores
try:
    models.Base.metadata.create_all(bind=engine)
    print("✅ Tablas de la base de datos creadas exitosamente")
except Exception as e:
    print(f"⚠️ Error al crear tablas de la base de datos: {e}")
    print("🔄 Continuando sin crear tablas...")

# Importar datos de respaldo al iniciar la aplicación con manejo de errores
try:
    import_data()
    print("✅ Datos importados exitosamente")
except Exception as e:
    print(f"⚠️ Error al importar datos: {e}")
    print("🔄 Continuando sin importar datos...")

app = FastAPI(title="NutriInfo API", debug=DEBUG)

# Configuración de CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],  # Permite todos los métodos (GET, POST, PUT, DELETE, etc.)
    allow_headers=["*"],  # Permite todos los encabezados
)

# Montar el directorio de archivos estáticos
# Asegúrate de que esta ruta sea correcta y accesible
app.mount("/static", StaticFiles(directory="static"), name="static")

# Incluir los enrutadores
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(blog.router)
app.include_router(alimentos.router)
app.include_router(categorias.router)
app.include_router(tags.router)
app.include_router(blog_categories.router)

# Dependencia para obtener la sesión de la base de datos
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/", response_class=HTMLResponse)
async def read_root():
    return "<h1>Bienvenido al backend de NutriInfo!</h1>"

@app.post("/upload-image/")
async def upload_image(file: UploadFile = File(...)):
    # Define el directorio donde se guardarán las imágenes
    upload_dir = "static/images/uploads"
    os.makedirs(upload_dir, exist_ok=True)

    # Genera un nombre de archivo único
    file_extension = os.path.splitext(file.filename)[1]
    unique_filename = f"{uuid.uuid4()}{file_extension}"
    file_path = os.path.join(upload_dir, unique_filename)

    # Guarda el archivo en el servidor
    try:
        with open(file_path, "wb") as buffer:
            content = await file.read()
            buffer.write(content)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Could not upload file: {e}")

    # Construye la URL pública de la imagen usando variables de entorno
    base_url = os.getenv("BASE_URL", "https://nutri-backend.fly.dev")
    image_url = f"{base_url}/static/images/uploads/{unique_filename}"
    
    return {"url": image_url}

@app.post("/migrate-base64-images/")
async def migrate_base64_images():
    """
    Endpoint para migrar imágenes de base64 a URLs de archivos
    """
    try:
        db: Session = SessionLocal()
        
        # Buscar posts con imágenes en base64
        posts = db.query(models.BlogPost).filter(
            models.BlogPost.image_url.like("data:image/%")
        ).all()
        
        migrated_count = 0
        errors = []
        
        for post in posts:
            try:
                # Extraer la extensión del archivo
                header, encoded = post.image_url.split(",", 1)
                ext = header.split(";")[0].split("/")[1]  # png, jpeg, etc
                
                # Generar nombre único
                filename = f"{uuid.uuid4()}.{ext}"
                file_path = os.path.join("static/images/uploads", filename)
                
                # Crear directorio si no existe
                os.makedirs("static/images/uploads", exist_ok=True)
                
                # Guardar archivo
                with open(file_path, "wb") as f:
                    f.write(base64.b64decode(encoded))
                
                # Actualizar URL en la base de datos
                base_url = os.getenv("BASE_URL", f"https://nutri-backend.fly.dev")
                new_url = f"{base_url}/static/images/uploads/{filename}"
                post.image_url = new_url
                
                db.add(post)
                migrated_count += 1
                
            except Exception as e:
                errors.append(f"Error en post ID {post.id}: {str(e)}")
        
        # Guardar cambios
        db.commit()
        db.close()
        
        return {
            "success": True,
            "migrated_count": migrated_count,
            "errors": errors,
            "message": f"Migración completada. {migrated_count} imágenes migradas."
        }
        
    except Exception as e:
        if 'db' in locals():
            db.close()
        raise HTTPException(status_code=500, detail=f"Error en migración: {str(e)}")

@app.post("/init-database/")
async def initialize_database():
    """
    Endpoint para inicializar la base de datos con datos de ejemplo
    """
    try:
        # Verificar si ya hay datos en la base de datos
        db: Session = SessionLocal()
        user_count = db.query(models.User).count()
        db.close()
        
        if user_count > 0:
            return {
                "success": False,
                "message": "La base de datos ya contiene datos. No se puede inicializar nuevamente.",
                "user_count": user_count
            }
        
        # Ejecutar la inicialización
        success = init_db()
        
        if success:
            return {
                "success": True,
                "message": "Base de datos inicializada exitosamente con datos de ejemplo."
            }
        else:
            raise HTTPException(status_code=500, detail="Error al inicializar la base de datos")
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error en inicialización: {str(e)}")

@app.post("/init-blog-posts/")
async def initialize_blog_posts():
    """
    Endpoint para inicializar solo los posts del blog
    """
    try:
        db: Session = SessionLocal()
        
        # Verificar si ya hay posts del blog
        post_count = db.query(models.BlogPost).count()
        if post_count > 0:
            return {
                "success": False,
                "message": f"Ya existen {post_count} posts del blog. No se pueden agregar más.",
                "post_count": post_count
            }
        
        # Verificar que exista al menos un usuario (autor)
        user_count = db.query(models.User).count()
        if user_count == 0:
            raise HTTPException(status_code=400, detail="No hay usuarios en la base de datos para asignar como autores")
        
        # Insertar Blog Posts
        print("📝 Insertando posts del blog...")
        for post_data in blog_posts_data:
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
            
            db_post = models.BlogPost(**post_data)
            db.add(db_post)
        
        db.commit()
        db.close()
        
        return {
            "success": True,
            "message": f"Se agregaron {len(blog_posts_data)} posts del blog exitosamente."
        }
        
    except Exception as e:
        if 'db' in locals():
            db.close()
        raise HTTPException(status_code=500, detail=f"Error al inicializar posts del blog: {str(e)}")

@app.post("/init-database-complete/")
async def initialize_database_complete():
    """
    Endpoint para inicializar completamente la base de datos con todos los datos necesarios
    """
    try:
        # Ejecutar la inicialización simple
        # success = init_db_simple()
        success = False # Deshabilitado temporalmente
        
        if success:
            return {
                "success": True,
                "message": "Base de datos inicializada completamente con todos los datos necesarios."
            }
        else:
            return {
                "success": False,
                "message": "Error al inicializar la base de datos completa (init_db_simple no encontrado)."
            }
    except Exception as e:
        return {
            "success": False,
            "message": f"Error: {str(e)}"
        } 