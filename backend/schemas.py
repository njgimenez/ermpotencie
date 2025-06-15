from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

# Esquemas para Alimentos
class AlimentoBase(BaseModel):
    nombre: str
    marca: Optional[str] = None
    porcion: str
    calorias: float
    proteinas: float
    carbohidratos: float
    grasas: float
    fibra: Optional[float] = None
    imagen: Optional[str] = None
    categoria_id: int

class AlimentoCreate(AlimentoBase):
    pass

class Alimento(AlimentoBase):
    id: int
    categoria_nombre: Optional[str]  # Hacemos que sea opcional, ahora se derivará de la propiedad del modelo

    class Config:
        from_attributes = True # Cambiado de orm_mode

# Esquemas para Categorías
class CategoriaBase(BaseModel):
    nombre: str

class CategoriaCreate(CategoriaBase):
    pass

class Categoria(CategoriaBase):
    id: int

    class Config:
        from_attributes = True # Cambiado de orm_mode

# Esquemas para Usuarios
class UserBase(BaseModel):
    username: str
    email: Optional[str] = None
    full_name: Optional[str] = None

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int

    class Config:
        from_attributes = True # Cambiado de orm_mode

# Esquemas para Blog Posts
class BlogPostBase(BaseModel):
    title: str
    content: str

class BlogPostCreate(BlogPostBase):
    pass

class BlogPostUpdate(BlogPostBase):
    title: Optional[str] = None
    content: Optional[str] = None

class BlogPost(BlogPostBase):
    id: int
    author_id: int
    published_at: datetime
    last_updated_at: datetime
    author: User

    class Config:
        from_attributes = True # Cambiado de orm_mode 