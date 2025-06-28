# Dockerfile

FROM python:3.12-slim

WORKDIR /app

# Instalar dependencias del sistema
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Instalar dependencias de Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar código de la app
COPY . .

# Crear directorio para imágenes estáticas
RUN mkdir -p static/images/uploads

# Hacer ejecutable el script de inicio
RUN chmod +x start.sh

# Establecer el entorno de producción
ENV ENV=production
ENV DEBUG=false

# Exponer el puerto
EXPOSE 8001

# Usar el script de inicio
CMD ["./start.sh"]
