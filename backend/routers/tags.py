from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

import models, schemas
from database import get_db

router = APIRouter(
    prefix="/tags",
    tags=["Tags"]
)

@router.get("/", response_model=List[schemas.Tag])
def get_tags(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return db.query(models.Tag).offset(skip).limit(limit).all()

@router.post("/", response_model=schemas.Tag)
def create_tag(tag: schemas.TagCreate, db: Session = Depends(get_db)):
    db_tag = db.query(models.Tag).filter(models.Tag.nombre == tag.nombre).first()
    if db_tag:
        raise HTTPException(status_code=400, detail="La etiqueta ya existe")
    db_tag = models.Tag(nombre=tag.nombre)
    db.add(db_tag)
    db.commit()
    db.refresh(db_tag)
    return db_tag

@router.delete("/{tag_id}", status_code=204)
def delete_tag(tag_id: int, db: Session = Depends(get_db)):
    tag = db.query(models.Tag).filter(models.Tag.id == tag_id).first()
    if not tag:
        raise HTTPException(status_code=404, detail="Etiqueta no encontrada")
    db.delete(tag)
    db.commit()
    return None 