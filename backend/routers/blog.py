from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session, joinedload
from typing import List, Optional
import datetime
from sqlalchemy import or_

import models, schemas
from database import get_db
from auth import get_current_user, oauth2_scheme, SECRET_KEY, ALGORITHM
from models import UserRole, PostStatus, Tag # Importar UserRole, PostStatus y Tag


router = APIRouter(
    prefix="/blog",
    tags=["Blog"],
)

@router.post("/posts", response_model=schemas.BlogPost)
def create_blog_post(
    blog_post: schemas.BlogPostCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user) # Re-activar autenticación
):
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Solo los administradores pueden crear entradas de blog")

    post_data = blog_post.model_dump(exclude={"tags", "blog_category"})
    # Manejar la fecha de publicación según el estado
    if blog_post.status == PostStatus.PUBLISHED:
        post_data["published_at"] = datetime.datetime.now()
    elif blog_post.status == PostStatus.SCHEDULED and blog_post.publish_date:
        post_data["published_at"] = blog_post.publish_date
    if not post_data.get("author_name"):
        post_data["author_name"] = current_user.username

    db_blog_post = models.BlogPost(
        **post_data,
        author_id=current_user.id,
        last_updated_at=datetime.datetime.now()
    )
    # Asociar categoría de blog
    if blog_post.blog_category_id:
        db_blog_post.blog_category_id = blog_post.blog_category_id
    # Manejar etiquetas: buscar o crear
    tag_objs = []
    for tag_data in blog_post.tags:
        if isinstance(tag_data, dict):
            tag_name = tag_data.get("nombre")
        elif hasattr(tag_data, "nombre"):
            tag_name = tag_data.nombre
        else:
            tag_name = str(tag_data)
        tag = db.query(Tag).filter(Tag.nombre == tag_name).first()
        if not tag:
            tag = Tag(nombre=tag_name)
            db.add(tag)
            db.commit()
            db.refresh(tag)
        tag_objs.append(tag)
    db_blog_post.tags = tag_objs
    db.add(db_blog_post)
    db.commit()
    db.refresh(db_blog_post)
    return db_blog_post

@router.get("/posts")
def get_blog_posts(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    status: Optional[PostStatus] = Query(None),
    category: Optional[str] = Query(None),
    featured: Optional[bool] = Query(None),
    published_only: bool = Query(True),
    search: Optional[str] = Query(None),
    db: Session = Depends(get_db)
):
    query = db.query(models.BlogPost).options(
        joinedload(models.BlogPost.author),
        joinedload(models.BlogPost.tags),
        joinedload(models.BlogPost.blog_category)
    )
    
    # Filtrar por estado
    if status:
        query = query.filter(models.BlogPost.status == status)
    elif published_only:
        # Solo mostrar posts publicados o programados que ya deberían estar publicados
        query = query.filter(
            (models.BlogPost.status == PostStatus.PUBLISHED) |
            ((models.BlogPost.status == PostStatus.SCHEDULED) & 
             (models.BlogPost.publish_date <= datetime.datetime.now()))
        )
    
    # Filtrar por categoría
    if category:
        query = query.filter(models.BlogPost.category == category)
    
    # Filtrar por destacados
    if featured is not None:
        query = query.filter(models.BlogPost.featured == featured)
    
    # Búsqueda por título y contenido
    if search:
        search_term = f"%{search}%"
        query = query.filter(
            or_(
                models.BlogPost.title.ilike(search_term),
                models.BlogPost.content.ilike(search_term),
                models.BlogPost.excerpt.ilike(search_term)
            )
        )
    
    # Obtener el total de posts que coinciden con los filtros
    total_count = query.count()
    
    # Ordenar por fecha de publicación (más recientes primero)
    query = query.order_by(models.BlogPost.published_at.desc())
    
    blog_posts = query.offset(skip).limit(limit).all()
    
    # Agregar información de paginación a la respuesta
    response = {
        "posts": blog_posts,
        "total": total_count,
        "skip": skip,
        "limit": limit,
        "has_more": skip + limit < total_count
    }
    
    return response

@router.get("/posts/{post_id}", response_model=schemas.BlogPost)
def get_blog_post(post_id: int, db: Session = Depends(get_db)):
    blog_post = db.query(models.BlogPost).options(
        joinedload(models.BlogPost.author),
        joinedload(models.BlogPost.tags),
        joinedload(models.BlogPost.blog_category)
    ).filter(models.BlogPost.id == post_id).first()
    if blog_post is None:
        raise HTTPException(status_code=404, detail="Entrada de blog no encontrada")
    return blog_post

@router.put("/posts/{post_id}", response_model=schemas.BlogPost)
def update_blog_post(
    post_id: int,
    blog_post: schemas.BlogPostCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    post = db.query(models.BlogPost).filter(models.BlogPost.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Entrada no encontrada")
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Solo los administradores pueden editar entradas de blog")
    for key, value in blog_post.model_dump(exclude={"tags", "blog_category"}).items():
        setattr(post, key, value)
    # Asociar categoría de blog
    if blog_post.blog_category_id:
        post.blog_category_id = blog_post.blog_category_id
    # Manejar etiquetas
    tag_objs = []
    for tag_data in blog_post.tags:
        if isinstance(tag_data, dict):
            tag_name = tag_data.get("nombre")
        elif hasattr(tag_data, "nombre"):
            tag_name = tag_data.nombre
        else:
            tag_name = str(tag_data)
        tag = db.query(Tag).filter(Tag.nombre == tag_name).first()
        if not tag:
            tag = Tag(nombre=tag_name)
            db.add(tag)
            db.commit()
            db.refresh(tag)
        tag_objs.append(tag)
    post.tags = tag_objs
    db.commit()
    db.refresh(post)
    return post

@router.delete("/posts/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_blog_post(
    post_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user) # Re-activar autenticación
):
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Solo los administradores pueden eliminar entradas de blog")

    blog_post = db.query(models.BlogPost).filter(models.BlogPost.id == post_id).first()
    if blog_post is None:
        raise HTTPException(status_code=404, detail="Entrada de blog no encontrada")

    db.delete(blog_post)
    db.commit()
    return

@router.get("/tags", response_model=List[str])
def get_blog_tags(db: Session = Depends(get_db)):
    """Obtener todas las etiquetas únicas de los posts"""
    all_tags = []
    posts = db.query(models.BlogPost.tags).filter(
        models.BlogPost.tags.isnot(None)
    ).all()
    
    for post in posts:
        if post[0]:  # Si tags no es None
            all_tags.extend(post[0])
    
    # Retornar etiquetas únicas
    return list(set(all_tags))

@router.post("/posts/{post_id}/publish", response_model=schemas.BlogPost)
def publish_blog_post(
    post_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    """Publicar una entrada de blog que está en borrador"""
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Solo los administradores pueden publicar entradas de blog")

    blog_post = db.query(models.BlogPost).filter(models.BlogPost.id == post_id).first()
    if blog_post is None:
        raise HTTPException(status_code=404, detail="Entrada de blog no encontrada")

    blog_post.status = PostStatus.PUBLISHED
    blog_post.published_at = datetime.datetime.now()
    blog_post.last_updated_at = datetime.datetime.now()
    
    db.add(blog_post)
    db.commit()
    db.refresh(blog_post)
    return blog_post 