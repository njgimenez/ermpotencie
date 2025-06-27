from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

import models, schemas
from database import get_db

router = APIRouter(
    prefix="/blog/categories",
    tags=["BlogCategories"]
)

@router.get("/", response_model=List[schemas.BlogCategory])
def get_blog_categories(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return db.query(models.BlogCategory).offset(skip).limit(limit).all()

@router.post("/", response_model=schemas.BlogCategory)
def create_blog_category(cat: schemas.BlogCategoryCreate, db: Session = Depends(get_db)):
    db_cat = db.query(models.BlogCategory).filter(models.BlogCategory.nombre == cat.nombre).first()
    if db_cat:
        raise HTTPException(status_code=400, detail="La categoría ya existe")
    db_cat = models.BlogCategory(nombre=cat.nombre)
    db.add(db_cat)
    db.commit()
    db.refresh(db_cat)
    return db_cat

@router.delete("/{cat_id}", status_code=204)
def delete_blog_category(cat_id: int, db: Session = Depends(get_db)):
    cat = db.query(models.BlogCategory).filter(models.BlogCategory.id == cat_id).first()
    if not cat:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    db.delete(cat)
    db.commit()
    return None

@router.put("/{cat_id}", response_model=schemas.BlogCategory)
def update_blog_category(cat_id: int, cat: schemas.BlogCategoryCreate, db: Session = Depends(get_db)):
    db_cat = db.query(models.BlogCategory).filter(models.BlogCategory.id == cat_id).first()
    if not db_cat:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    db_cat.nombre = cat.nombre
    db.commit()
    db.refresh(db_cat)
    return db_cat 