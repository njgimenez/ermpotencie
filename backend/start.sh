#!/bin/bash

# Script de inicio para la aplicación
echo "🚀 Iniciando NutriInfo Backend..."

# Arreglar esquema de la base de datos primero
echo "🔧 Arreglando esquema de la base de datos..."
python fix_schema_only.py

# Ejecutar inicialización de la base de datos
echo "📊 Inicializando base de datos..."
python init_db.py

# Verificar si la inicialización fue exitosa
if [ $? -eq 0 ]; then
    echo "✅ Base de datos inicializada correctamente"
else
    echo "⚠️  La base de datos ya existe o hubo un error de conexión (esto es normal en redeploys)"
    echo "🔄 Continuando con el arranque de la aplicación..."
fi

# Iniciar la aplicación
echo "🌐 Iniciando servidor FastAPI..."
exec uvicorn main:app --host 0.0.0.0 --port 8001 