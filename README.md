# Proyecto Avena

"Avena" es una plataforma integral de nutrición y bienestar diseñada para ayudar a los usuarios a mejorar su salud. La aplicación consta de un frontend desarrollado con Vue.js y un backend construido con FastAPI, utilizando una base de datos SQLite para la gestión de alimentos y categorías.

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
*   **Base de Datos SQLite**: Utiliza SQLite para almacenar los datos, lo que facilita la configuración y el desarrollo local.
*   **Persistencia de Datos**: Incluye scripts para exportar e importar datos, asegurando que la información no se pierda al reiniciar la base de datos de desarrollo.

## Estructura del Proyecto

```
.
├── backend/                  # Lógica de servidor con FastAPI y base de datos
│   ├── main.py               # Punto de entrada de la API
│   ├── models.py             # Modelos de base de datos (SQLAlchemy)
│   ├── schemas.py            # Esquemas de datos (Pydantic)
│   ├── routers/              # Endpoints de la API
│   │   ├── alimentos.py
│   │   └── categorias.py
│   ├── init_db.py            # Script para inicializar la base de datos
│   ├── export_data.py        # Script para exportar datos
│   └── import_data.py        # Script para importar datos
├── frontend/                 # Aplicación cliente con Vue.js
│   ├── public/               # Archivos estáticos (imágenes, etc.)
│   ├── src/                  # Código fuente de Vue.js
│   │   ├── assets/           # Estilos CSS
│   │   ├── components/       # Componentes reutilizables
│   │   ├── layouts/          # Componentes de diseño (e.g., MainLayout.vue)
│   │   ├── stores/           # Almacén de estado (Pinia)
│   │   ├── router/           # Configuración de rutas (Vue Router)
│   │   ├── views/            # Vistas de la aplicación (e.g., Login.vue, Home.vue)
│   │   └── App.vue           # Componente principal de la aplicación
│   ├── package.json          # Dependencias y scripts de frontend
│   ├── postcss.config.js
│   └── tailwind.config.js
├── venv/                     # Entorno virtual de Python
└── README.md                 # Este archivo
```

## Configuración y Ejecución Local

Para ejecutar el proyecto "Avena" en tu máquina local, sigue los siguientes pasos:

### 1. Clona el Repositorio

```bash
git clone https://github.com/njgimenez/avena.git
cd avena
```

### 2. Configuración del Backend

Asegúrate de tener Python 3.9+ instalado.

```bash
# Crea y activa un entorno virtual
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

# Instala las dependencias del backend
pip install -r backend/requirements.txt

# Inicializa la base de datos y carga datos de ejemplo (esto borrará datos existentes)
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