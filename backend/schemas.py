from __future__ import annotations

from pydantic import BaseModel, Field
from typing import Optional, List, TYPE_CHECKING
from datetime import datetime
from models import UserRole, PostStatus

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
class TagBase(BaseModel):
    nombre: str

class TagCreate(TagBase):
    pass

class Tag(TagBase):
    id: int
    class Config:
        from_attributes = True

class BlogCategoryBase(BaseModel):
    nombre: str

class BlogCategoryCreate(BlogCategoryBase):
    pass

class BlogCategory(BlogCategoryBase):
    id: int
    class Config:
        from_attributes = True

class BlogPostBase(BaseModel):
    title: str
    excerpt: Optional[str] = None
    content: str
    image_url: Optional[str] = None
    status: PostStatus = PostStatus.DRAFT
    publish_date: Optional[datetime] = None
    category: Optional[str] = None
    tags: List[Tag] = []
    author_name: Optional[str] = None
    meta_description: Optional[str] = None
    featured: bool = False
    allow_comments: bool = True
    pin_to_top: bool = False
    blog_category: Optional[BlogCategory] = None
    blog_category_id: Optional[int] = None

class BlogPostCreate(BlogPostBase):
    pass

class BlogPostUpdate(BaseModel):
    title: Optional[str] = None
    excerpt: Optional[str] = None
    content: Optional[str] = None
    image_url: Optional[str] = None
    status: Optional[PostStatus] = None
    publish_date: Optional[datetime] = None
    category: Optional[str] = None
    tags: Optional[List[str]] = None
    author_name: Optional[str] = None
    meta_description: Optional[str] = None
    featured: Optional[bool] = None
    allow_comments: Optional[bool] = None
    pin_to_top: Optional[bool] = None

class BlogPost(BlogPostBase):
    id: int
    author_id: int
    published_at: Optional[datetime]
    last_updated_at: datetime
    author: User
    is_published: bool

    class Config:
        from_attributes = True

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
    categoria_id: Optional[int] = None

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

if TYPE_CHECKING:
    from .schemas import Tag 