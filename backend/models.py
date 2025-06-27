from sqlalchemy import Column, Integer, String, Float, ForeignKey, Table, DateTime, Boolean, Enum, Text, ARRAY
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import datetime
from database import Base
import enum

class PostStatus(str, enum.Enum):
    DRAFT = "draft"
    PUBLISHED = "published"
    SCHEDULED = "scheduled"

class Alimento(Base):
    __tablename__ = "alimentos"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, index=True)
    marca = Column(String, nullable=True)
    porcion = Column(String)
    calorias = Column(Float)
    proteinas = Column(Float)
    carbohidratos = Column(Float)
    grasas = Column(Float)
    fibra = Column(Float, nullable=True)
    imagen = Column(String, nullable=True)
    categoria_id = Column(Integer, ForeignKey("categorias.id"))
    
    categoria = relationship("Categoria", back_populates="alimentos")

    @property
    def categoria_nombre(self):
        return self.categoria.nombre if self.categoria else None

class Categoria(Base):
    __tablename__ = "categorias"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, unique=True, index=True)
    
    alimentos = relationship("Alimento", back_populates="categoria")

class UserRole(str, enum.Enum):
    ADMIN = "admin"
    PACIENTE = "paciente"
    STAFF = "staff"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    password = Column(String, nullable=False)
    role = Column(Enum(UserRole), nullable=False)
    is_first_login = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    expires_at = Column(DateTime(timezone=True))
    is_active = Column(Boolean, default=True)

class BlogPost(Base):
    __tablename__ = "blog_posts"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True, nullable=False)
    excerpt = Column(Text, nullable=True)
    content = Column(Text, nullable=False)
    image_url = Column(String, nullable=True)
    
    # Estado y programación
    status = Column(Enum(PostStatus), default=PostStatus.DRAFT, nullable=False)
    publish_date = Column(DateTime(timezone=True), nullable=True)
    published_at = Column(DateTime(timezone=True), nullable=True)
    last_updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Categorización
    category = Column(String, nullable=True)
    tags = relationship('Tag', secondary='blogpost_tag', back_populates='posts')
    
    # Autor
    author_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    author_name = Column(String, nullable=True)
    
    # SEO
    meta_description = Column(Text, nullable=True)
    
    # Opciones avanzadas
    featured = Column(Boolean, default=False)
    allow_comments = Column(Boolean, default=True)
    pin_to_top = Column(Boolean, default=False)
    
    # Relaciones
    author = relationship("User")

    blog_category_id = Column(Integer, ForeignKey('blog_categories.id'), nullable=True)
    blog_category = relationship('BlogCategory', back_populates='posts')

    @property
    def is_published(self):
        if self.status == PostStatus.PUBLISHED:
            return True
        elif self.status == PostStatus.SCHEDULED and self.publish_date:
            return datetime.datetime.now() >= self.publish_date
        return False 

# Tabla de asociación muchos a muchos entre BlogPost y Tag
blogpost_tag = Table(
    'blogpost_tag', Base.metadata,
    Column('blog_post_id', Integer, ForeignKey('blog_posts.id'), primary_key=True),
    Column('tag_id', Integer, ForeignKey('tags.id'), primary_key=True)
)

class Tag(Base):
    __tablename__ = 'tags'
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, unique=True, index=True, nullable=False)
    posts = relationship('BlogPost', secondary='blogpost_tag', back_populates='tags')

class BlogCategory(Base):
    __tablename__ = 'blog_categories'
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, unique=True, index=True, nullable=False)
    posts = relationship('BlogPost', back_populates='blog_category') 