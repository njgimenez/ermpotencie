from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

import models, schemas
from database import get_db
from .auth import oauth2_scheme, verify_password, create_access_token, SECRET_KEY, ALGORITHM
from jose import JWTError, jwt


router = APIRouter(
    prefix="/blog",
    tags=["Blog"],
)


def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="No se pudieron validar las credenciales",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    user = db.query(models.User).filter(models.User.username == username).first()
    if user is None:
        raise credentials_exception
    return user


@router.post("/", response_model=schemas.BlogPost)
def create_blog_post(blog_post: schemas.BlogPostCreate, db: Session = Depends(get_db), current_user: schemas.User = Depends(get_current_user)):
    db_blog_post = models.BlogPost(**blog_post.dict(), author_id=current_user.id)
    db.add(db_blog_post)
    db.commit()
    db.refresh(db_blog_post)
    return db_blog_post

@router.get("/", response_model=List[schemas.BlogPost])
def get_blog_posts(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    blog_posts = db.query(models.BlogPost).offset(skip).limit(limit).all()
    return blog_posts

@router.get("/{post_id}", response_model=schemas.BlogPost)
def get_blog_post(post_id: int, db: Session = Depends(get_db)):
    blog_post = db.query(models.BlogPost).filter(models.BlogPost.id == post_id).first()
    if blog_post is None:
        raise HTTPException(status_code=404, detail="Entrada de blog no encontrada")
    return blog_post

@router.put("/{post_id}", response_model=schemas.BlogPost)
def update_blog_post(post_id: int, blog_post_update: schemas.BlogPostUpdate, db: Session = Depends(get_db), current_user: schemas.User = Depends(get_current_user)):
    blog_post = db.query(models.BlogPost).filter(models.BlogPost.id == post_id).first()
    if blog_post is None:
        raise HTTPException(status_code=404, detail="Entrada de blog no encontrada")
    if blog_post.author_id != current_user.id:
        raise HTTPException(status_code=403, detail="No tienes permiso para editar esta entrada")
    
    for key, value in blog_post_update.dict(exclude_unset=True).items():
        setattr(blog_post, key, value)
    
    db.add(blog_post)
    db.commit()
    db.refresh(blog_post)
    return blog_post

@router.delete("/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_blog_post(post_id: int, db: Session = Depends(get_db), current_user: schemas.User = Depends(get_current_user)):
    blog_post = db.query(models.BlogPost).filter(models.BlogPost.id == post_id).first()
    if blog_post is None:
        raise HTTPException(status_code=404, detail="Entrada de blog no encontrada")
    if blog_post.author_id != current_user.id:
        raise HTTPException(status_code=403, detail="No tienes permiso para eliminar esta entrada")
    
    db.delete(blog_post)
    db.commit()
    return 