# 🌾 Avena - Plataforma Integral de Nutrición

Una aplicación web moderna para la gestión de información nutricional, con sistema de usuarios, blog y guía de alimentos.

## 🚀 Características Principales

### 📊 Gestión de Alimentos (Guía de Alimentos)
- **Catálogo completo** de alimentos con información nutricional detallada
- **Búsqueda avanzada** por nombre y filtrado por categorías
- **Infinite scroll** para navegación fluida
- **Edición y eliminación** de alimentos (solo administradores)
- **Subida de imágenes** con recorte integrado
- **Previsualización** de imágenes en modal
- **Animaciones escalonadas** para mejor UX
- **Diseño responsive** con tarjetas elegantes

### 👥 Sistema de Usuarios
- **Autenticación segura** con JWT
- **Roles de usuario**: Admin, Paciente, Staff
- **Cambio de contraseña** obligatorio en primer login
- **Gestión de usuarios** (solo administradores)
- **Sesiones persistentes**

### 📝 Blog Nutricional
- **Sistema completo de blog** con categorías y etiquetas
- **Editor rico** para contenido nutricional
- **Estados de publicación**: Borrador, Publicado, Programado
- **Gestión de categorías y etiquetas**
- **Búsqueda y filtrado** de artículos
- **Compartir en redes sociales**

### 🛠️ Panel de Administración
- **Carga masiva** de productos
- **Gestión de categorías** de alimentos
- **Administración de usuarios**
- **Gestión de contenido** del blog

## 🛠️ Tecnologías Utilizadas

### Backend
- **FastAPI** - Framework web moderno y rápido
- **SQLAlchemy** - ORM para base de datos
- **PostgreSQL** - Base de datos principal
- **Pydantic** - Validación de datos
- **JWT** - Autenticación segura
- **Pillow** - Procesamiento de imágenes

### Frontend
- **Vue.js 3** - Framework progresivo
- **TypeScript** - Tipado estático
- **Tailwind CSS** - Framework de estilos
- **Vue Router** - Enrutamiento
- **Pinia** - Gestión de estado
- **Axios** - Cliente HTTP
- **Vue Advanced Cropper** - Recorte de imágenes

### DevOps
- **Docker** - Containerización
- **Git** - Control de versiones
- **GitHub** - Repositorio remoto

## 📦 Instalación

### Prerrequisitos
- Python 3.8+
- Node.js 16+
- PostgreSQL 12+
- Docker (opcional)

### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
pip install -r requirements.txt

# Configurar variables de entorno
cp .env.example .env
# Editar .env con tus configuraciones

# Inicializar base de datos
python init_db_complete.py

# Ejecutar servidor
uvicorn main:app --reload
```

### Frontend
```bash
cd frontend
npm install

# Configurar variables de entorno
cp .env.example .env
# Editar .env con la URL del backend

# Ejecutar en desarrollo
npm run dev

# Construir para producción
npm run build
```

## 🗄️ Estructura de la Base de Datos

### Tablas Principales
- **users** - Usuarios del sistema
- **alimentos** - Catálogo de alimentos
- **categorias** - Categorías de alimentos
- **blog_posts** - Artículos del blog
- **blog_categories** - Categorías del blog
- **tags** - Etiquetas del blog

## 🔧 Configuración

### Variables de Entorno Backend (.env)
```env
DATABASE_URL=postgresql://user:password@localhost/avena_db
SECRET_KEY=your-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### Variables de Entorno Frontend (.env)
```env
VITE_API_URL=http://localhost:8000
```

## 🚀 Funcionalidades Destacadas

### 🎨 Interfaz Moderna
- **Diseño responsive** que se adapta a todos los dispositivos
- **Animaciones suaves** y transiciones elegantes
- **Modo claro** con efectos visuales modernos
- **Glassmorphism** en elementos específicos
- **Sombras 3D** y bordes elegantes

### 📱 Experiencia de Usuario
- **Infinite scroll** para navegación fluida
- **Búsqueda en tiempo real** con filtros
- **Previsualización** de imágenes
- **Confirmaciones** para acciones destructivas
- **Feedback visual** para todas las acciones

### 🔒 Seguridad
- **Autenticación JWT** segura
- **Autorización por roles** granular
- **Validación de datos** en frontend y backend
- **Protección CSRF** implícita
- **Sanitización** de entradas

## 📊 API Endpoints

### Autenticación
- `POST /auth/login` - Iniciar sesión
- `POST /auth/change-password` - Cambiar contraseña

### Alimentos
- `GET /alimentos/` - Listar alimentos
- `POST /alimentos/` - Crear alimento
- `PUT /alimentos/{id}` - Actualizar alimento
- `DELETE /alimentos/{id}` - Eliminar alimento
- `POST /alimentos/bulk` - Carga masiva

### Blog
- `GET /blog/posts/` - Listar artículos
- `POST /blog/posts/` - Crear artículo
- `PUT /blog/posts/{id}` - Actualizar artículo
- `DELETE /blog/posts/{id}` - Eliminar artículo

### Usuarios
- `GET /users/` - Listar usuarios
- `POST /users/` - Crear usuario
- `PUT /users/{id}` - Actualizar usuario
- `DELETE /users/{id}` - Eliminar usuario

## 🧪 Testing

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm run test
```

## 📈 Despliegue

### Docker
```bash
# Construir imágenes
docker-compose build

# Ejecutar servicios
docker-compose up -d
```

### Producción
```bash
# Backend
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker

# Frontend
npm run build
# Servir archivos estáticos con nginx
```

## 🤝 Contribución

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📝 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## 👨‍💻 Autores

- **Desarrollador Principal** - [Tu Nombre]
- **Contribuidores** - Lista de contribuidores

## 🙏 Agradecimientos

- FastAPI por el excelente framework
- Vue.js por la experiencia de desarrollo
- Tailwind CSS por los estilos increíbles
- La comunidad open source por las librerías utilizadas

## 📞 Soporte

Para soporte técnico o preguntas:
- 📧 Email: soporte@avena.com
- 📱 WhatsApp: +1234567890
- 🌐 Website: https://avena.com

---

**Avena** - Nutrición inteligente para una vida saludable 🌾
