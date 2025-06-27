# NutriInfo (Avena)

Plataforma integral de nutrición y bienestar, con frontend en Vue 3 + TypeScript y backend en FastAPI + PostgreSQL.

---

## Características principales

### Frontend (Vue 3 + Vite + Pinia)
- **Autenticación de usuarios** (login/logout, rutas protegidas)
- **Blog**: creación, edición, borrado y visualización de posts, categorías y etiquetas
- **Carga masiva y edición de alimentos** (vademécum)
- **Visualización de alimentos por categoría**
- **Carga y visualización de imágenes** (subida a backend, URLs públicas)
- **Barra lateral con últimas entradas en el blog**
- **Diseño responsivo con Tailwind CSS**

### Backend (FastAPI)
- **API RESTful** para alimentos, categorías, blog, usuarios, autenticación JWT
- **Gestión de imágenes**: almacenamiento en servidor y referencia por URL
- **Scripts de importación/exportación de datos**
- **Migraciones con Alembic**
- **Variables de entorno para configuración flexible**

---

## Instalación y ejecución local

### 1. Clonar el repositorio
```bash
git clone https://github.com/njgimenez/avena.git
cd avena
```

### 2. Backend
- Requiere Python 3.9+ y PostgreSQL

#### Variables de entorno (ejemplo backend/config.py):
- `DATABASE_URL=postgresql://usuario:contraseña@localhost:5432/avena`
- `HOST=0.0.0.0`
- `PORT=8001`
- `DEBUG=true`
- `ALLOWED_ORIGINS=["http://localhost:5173"]`

#### Instalación y arranque:
```bash
python -m venv venv
source venv/bin/activate
pip install -r backend/requirements.txt
createdb avena  # (o usar tu gestor de BD)
python backend/init_db.py  # Crea tablas y datos de ejemplo
uvicorn backend.main:app --reload --port 8001
```

#### Scripts útiles:
- `python backend/export_data.py` (exporta datos actuales)
- `python backend/import_data.py` (importa backup)

### 3. Frontend
- Requiere Node.js 20+

#### Variables de entorno (frontend/env.local):
- `VITE_API_URL=http://localhost:8001`

#### Instalación y arranque:
```bash
cd frontend
npm install
npm run dev
```

---

## Estructura del proyecto

```
backend/           # Backend FastAPI
  ├── main.py      # App principal
  ├── models.py    # Modelos SQLAlchemy
  ├── schemas.py   # Esquemas Pydantic
  ├── routers/     # Endpoints API
  ├── static/      # Imágenes y archivos estáticos
  ├── alembic/     # Migraciones
  ├── ...
frontend/          # Frontend Vue 3
  ├── src/
  │   ├── views/   # Vistas principales
  │   ├── components/ # Componentes reutilizables
  │   ├── router/  # Rutas Vue Router
  │   ├── stores/  # Pinia stores
  │   └── ...
  ├── public/      # Recursos estáticos
  └── ...
```

---

## Dependencias principales

### Backend (requirements.txt)
- fastapi
- uvicorn
- sqlalchemy
- psycopg2-binary
- python-jose[cryptography]
- passlib, bcrypt
- python-multipart
- pydantic
- python-dotenv

### Frontend (package.json)
- vue
- vue-router
- pinia
- axios
- quill (editor)
- tailwindcss
- typescript
- vite

---

## Funcionalidad implementada
- CRUD de alimentos y categorías
- CRUD de posts, categorías y etiquetas de blog
- Subida y visualización de imágenes (alimentos y blog)
- Autenticación JWT
- Visualización de últimas entradas y navegación entre posts
- Carga masiva de productos vía formulario
- Scripts de migración y respaldo de datos
- Manejo de errores y validaciones robustas

---

## Notas y recomendaciones
- Para producción, configura correctamente las variables de entorno y usa HTTPS.
- Elimina o cambia las credenciales de prueba.
- Regenera dependencias con `npm install` y `pip install -r requirements.txt` tras limpiar el proyecto.
- Si necesitas limpiar imágenes huérfanas, crea un script que compare la base de datos con la carpeta de imágenes.

---

¿Dudas o sugerencias? Abre un issue o contacta al autor.
