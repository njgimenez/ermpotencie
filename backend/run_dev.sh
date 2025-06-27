#!/bin/bash

# Establecer el entorno de desarrollo
export ENV=development
 
# Ejecutar el servidor
uvicorn main:app --host 0.0.0.0 --port 8001 --reload 