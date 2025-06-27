import os
from pathlib import Path
from dotenv import load_dotenv

# Determinar el entorno actual
ENV = os.getenv("ENV", "development")

# Cargar el archivo .env correspondiente
env_file = f".env.{ENV}"
env_path = Path(__file__).parent / env_file
load_dotenv(env_path)

# Configuración de la base de datos
DATABASE_URL = os.getenv("DATABASE_URL")

# Configuración del servidor
HOST = os.getenv("HOST", "0.0.0.0")
PORT = int(os.getenv("PORT", 8001))
DEBUG = os.getenv("DEBUG", "false").lower() == "true"

# Configuración de CORS
ALLOWED_ORIGINS = os.getenv("ALLOWED_ORIGINS", "[]").strip("[]").replace('"', "").split(",") 