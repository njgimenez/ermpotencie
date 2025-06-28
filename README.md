# NutriInfo (Avena)

Plataforma integral de nutrición y bienestar, con frontend en Vue 3 + TypeScript y backend en FastAPI + PostgreSQL.

**🌐 URLs de Producción:**
- **Frontend**: https://avena-njgimenez-7041-nelson-gimenezs-projects.vercel.app
- **Backend API**: https://nutri-backend.fly.dev
- **Documentación API**: https://nutri-backend.fly.dev/docs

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
- **API RESTful** para alimentos, blog, usuarios y autenticación
- **Base de datos PostgreSQL** (Supabase en producción)
- **Autenticación JWT** con tokens de acceso
- **Subida de imágenes** con almacenamiento en servidor
- **Migración automática de datos** al iniciar
- **CORS configurado** para frontend
- **Documentación automática** con Swagger UI

---

## Tecnologías utilizadas

### Frontend
- **Vue 3** con Composition API
- **TypeScript** para tipado estático
- **Vite** como bundler y dev server
- **Pinia** para gestión de estado
- **Vue Router** para navegación
- **Tailwind CSS** para estilos
- **Quill** para editor de texto rico
- **Axios** para peticiones HTTP

### Backend
- **FastAPI** framework web
- **SQLAlchemy** ORM
- **PostgreSQL** base de datos
- **Alembic** para migraciones
- **Pydantic** para validación de datos
- **JWT** para autenticación
- **Python-multipart** para subida de archivos
- **Uvicorn** servidor ASGI

### Infraestructura
- **Vercel** - Despliegue del frontend
- **Fly.io** - Despliegue del backend
- **Supabase** - Base de datos PostgreSQL en la nube

---

## Instalación y desarrollo local

### Prerrequisitos
- Node.js 18+ y npm
- Python 3.12+
- PostgreSQL (local o Supabase)

### Backend

1. **Clonar el repositorio:**
```bash
git clone <repository-url>
cd nutri/backend
```

2. **Crear entorno virtual:**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# o
venv\Scripts\activate  # Windows
```

3. **Instalar dependencias:**
```bash
pip install -r requirements.txt
```

4. **Configurar variables de entorno:**
```bash
# Crear archivo .env.development
DATABASE_URL="postgresql://usuario:password@localhost:5432/nutrinfo"
ENV="development"
DEBUG="true"
ALLOWED_ORIGINS="http://localhost:5173"
```

5. **Ejecutar migraciones:**
```bash
alembic upgrade head
```

6. **Iniciar servidor:**
```bash
uvicorn main:app --reload --port 8001
```

### Frontend

1. **Instalar dependencias:**
```bash
cd frontend
npm install
```

2. **Configurar variables de entorno:**
```bash
# Crear archivo env.local
VITE_API_URL=http://localhost:8001
```

3. **Iniciar servidor de desarrollo:**
```bash
npm run dev
```

---

## Estructura del proyecto

```
nutri/
├── backend/                 # API FastAPI
│   ├── routers/            # Endpoints de la API
│   ├── static/             # Archivos estáticos (imágenes)
│   ├── alembic/            # Migraciones de base de datos
│   ├── main.py             # Punto de entrada
│   ├── models.py           # Modelos SQLAlchemy
│   ├── schemas.py          # Esquemas Pydantic
│   ├── database.py         # Configuración de BD
│   ├── config.py           # Configuración general
│   ├── requirements.txt    # Dependencias Python
│   ├── Dockerfile          # Configuración Docker
│   └── fly.toml           # Configuración Fly.io
├── frontend/               # Aplicación Vue 3
│   ├── src/
│   │   ├── components/     # Componentes Vue
│   │   ├── views/          # Páginas/Vistas
│   │   ├── router/         # Configuración de rutas
│   │   ├── stores/         # Stores Pinia
│   │   ├── assets/         # Recursos estáticos
│   │   └── main.ts         # Punto de entrada
│   ├── public/             # Archivos públicos
│   ├── package.json        # Dependencias Node.js
│   └── vite.config.ts      # Configuración Vite
└── README.md
```

---

## Variables de entorno

### Backend (.env.development)
```env
DATABASE_URL=postgresql://usuario:password@localhost:5432/nutrinfo
ENV=development
DEBUG=true
ALLOWED_ORIGINS=http://localhost:5173
HOST=0.0.0.0
PORT=8001
```

### Frontend (env.local)
```env
VITE_API_URL=http://localhost:8001
```

---

## Despliegue

### Backend en Fly.io
1. Instalar Fly CLI: `curl -L https://fly.io/install.sh | sh`
2. Login: `flyctl auth login`
3. Configurar variables de entorno: `flyctl secrets set DATABASE_URL="..." ENV="production"`
4. Desplegar: `flyctl deploy`

### Frontend en Vercel
1. Instalar Vercel CLI: `npm i -g vercel`
2. Login: `vercel login`
3. Configurar variables de entorno en dashboard de Vercel
4. Desplegar: `vercel --prod`

---

## API Endpoints principales

### Autenticación
- `POST /auth/login` - Iniciar sesión
- `POST /auth/register` - Registrar usuario
- `GET /auth/me` - Obtener usuario actual

### Blog
- `GET /blog/` - Listar posts
- `POST /blog/` - Crear post
- `GET /blog/{id}` - Obtener post
- `PUT /blog/{id}` - Actualizar post
- `DELETE /blog/{id}` - Eliminar post

### Alimentos
- `GET /alimentos/` - Listar alimentos
- `POST /alimentos/` - Crear alimento
- `PUT /alimentos/{id}` - Actualizar alimento
- `DELETE /alimentos/{id}` - Eliminar alimento

### Imágenes
- `POST /upload-image/` - Subir imagen
- `GET /static/images/{filename}` - Obtener imagen

---

## Contribución

1. Fork el proyecto
2. Crear rama feature: `git checkout -b feature/nueva-funcionalidad`
3. Commit cambios: `git commit -m 'feat: agregar nueva funcionalidad'`
4. Push a la rama: `git push origin feature/nueva-funcionalidad`
5. Abrir Pull Request

---

## Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

---

## Soporte

Para soporte técnico o preguntas, contactar a través de:
- Email: njgimenez@gmail.com
- GitHub Issues: [Crear issue](https://github.com/njgimenez/avena/issues)
