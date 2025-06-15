# Proyecto Avena

"Avena" es una plataforma integral de nutrición y bienestar diseñada para ayudar a los usuarios a mejorar su salud. La aplicación consta de un frontend desarrollado con Vue.js y un backend construido con FastAPI, utilizando una base de datos PostgreSQL para la gestión de alimentos y categorías.

## Características Principales

### Frontend (Vue.js)
*   **Autenticación de Usuarios**: Sistema de login y logout para asegurar el acceso a funcionalidades protegidas.
    *   **Credenciales de Prueba**: `usuario: mmujica`, `contraseña: vitaminas1`
*   **Navegación Intuitiva**: Una barra de navegación con enlaces a las secciones principales:
    *   **Inicio**: Página principal de bienvenida con información relevante.
    *   **Guía de Alimentos**: Un vademécum interactivo que muestra información detallada de alimentos en formato de tarjetas. Los datos se obtienen del backend.
    *   **Blog**: Sección para artículos y noticias relacionadas con la nutrición.
    *   **Cargar Productos**: Funcionalidad para que los usuarios autenticados puedan añadir nuevos alimentos a la base de datos (se accede mediante un botón en la barra de navegación).
*   **Diseño Responsivo**: Interfaz de usuario adaptada para diferentes tamaños de pantalla, utilizando Tailwind CSS.

### Backend (FastAPI)
*   **API RESTful**: Proporciona endpoints para interactuar con la base de datos de alimentos y categorías.
*   **Gestión de Alimentos y Categorías**: Permite la creación, lectura, actualización y eliminación de registros de alimentos y sus categorías asociadas.
*   **Base de Datos PostgreSQL**: Utiliza PostgreSQL como sistema de gestión de base de datos relacional, proporcionando robustez y escalabilidad.
*   **Persistencia de Datos**: Incluye scripts para exportar e importar datos, asegurando que la información no se pierda al reiniciar la base de datos de desarrollo.

## Configuración y Ejecución Local

Para ejecutar el proyecto "Avena" en tu máquina local, sigue los siguientes pasos:

### 1. Clona el Repositorio

```bash
git clone https://github.com/njgimenez/avena.git
cd avena
```

### 2. Configuración del Backend

Asegúrate de tener Python 3.9+ instalado y PostgreSQL configurado en tu sistema.

```bash
# Crea y activa un entorno virtual
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

# Instala las dependencias del backend
pip install -r backend/requirements.txt

# Configura la base de datos PostgreSQL
# Asegúrate de tener PostgreSQL instalado y en ejecución
# Crea una base de datos llamada 'avena'
createdb avena

# Inicializa la base de datos y carga datos de ejemplo
python backend/init_db.py
```

Para mantener tus datos al reiniciar la base de datos (por ejemplo, después de una actualización del esquema), puedes usar los scripts de exportación e importación:
```bash
# Antes de ejecutar init_db.py
python backend/export_data.py

# Después de init_db.py
python backend/import_data.py
```

### 3. Ejecutar el Backend

Desde el directorio raíz del proyecto (`nutri`), ejecuta el servidor FastAPI:

```bash
cd backend
uvicorn main:app --host 0.0.0.0 --port 8001 --reload
```
El backend estará disponible en `http://localhost:8001`.

### 4. Configuración del Frontend

Asegúrate de tener Node.js y npm instalados.

```bash
cd frontend

# Instala las dependencias de Node.js
npm install
```

### 5. Ejecutar el Frontend

Desde el directorio `frontend`, ejecuta el servidor de desarrollo de Vue:

```bash
npm run dev
```
El frontend estará disponible en `http://localhost:5173` (o el puerto que te indique Vite).

¡Ahora puedes acceder a la aplicación en tu navegador!

---
