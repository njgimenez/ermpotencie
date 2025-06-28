import os
import uuid
from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

import models
from database import engine
from routers import blog, auth, users, alimentos, categorias, tags, blog_categories
from import_data import import_data # Importar la función de importación
from config import ALLOWED_ORIGINS, DEBUG, HOST, PORT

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
    base_url = os.getenv("BASE_URL", f"http://{HOST}:{PORT}")
    image_url = f"{base_url}/static/images/uploads/{unique_filename}"
    
    return {"url": image_url} 