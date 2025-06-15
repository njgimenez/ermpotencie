from sqlalchemy import Column, Integer, String, Float, ForeignKey, Table, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base
import datetime
import database

Base = declarative_base()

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

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    email = Column(String, unique=True, index=True, nullable=True)
    full_name = Column(String, nullable=True)

class BlogPost(Base):
    __tablename__ = "blog_posts"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    content = Column(String)
    author_id = Column(Integer, ForeignKey("users.id")) # Suponiendo que hay un modelo de usuario
    published_at = Column(DateTime, default=datetime.datetime.now)
    last_updated_at = Column(DateTime, default=datetime.datetime.now, onupdate=datetime.datetime.now)

    author = relationship("User") 