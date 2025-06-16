from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from models import UserRole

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
    role: UserRole

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    username: Optional[str] = None
    role: Optional[UserRole] = None
    is_active: Optional[bool] = None
    expires_at: Optional[datetime] = None

class UserInDB(UserBase):
    id: int
    is_first_login: bool
    created_at: datetime
    expires_at: Optional[datetime]
    is_active: bool

    class Config:
        from_attributes = True

class User(UserInDB):
    pass

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None

class PasswordChange(BaseModel):
    current_password: Optional[str] = None
    new_password: str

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