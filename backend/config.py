import os
from pathlib import Path
from dotenv import load_dotenv

# Cargar siempre el archivo .env por defecto
env_path = Path(__file__).parent / ".env"
load_dotenv(env_path)

# Configuración de la base de datos
DATABASE_URL = os.getenv("DATABASE_URL")

# Configuración del servidor
HOST = os.getenv("HOST", "0.0.0.0")
PORT = int(os.getenv("PORT", 8001))
DEBUG = os.getenv("DEBUG", "false").lower() == "true"

# Configuración de CORS
ALLOWED_ORIGINS = os.getenv("ALLOWED_ORIGINS", "[]").strip("[]").replace('"', "").split(",") 