from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session, joinedload
from typing import List, Optional

import models, schemas
from database import get_db

router = APIRouter(
    prefix="/alimentos",
    tags=["Alimentos"],
)

@router.get("/", response_model=List[schemas.Alimento])
def get_alimentos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    alimentos = db.query(models.Alimento).options(joinedload(models.Alimento.categoria)).offset(skip).limit(limit).all()
    return alimentos

@router.post("/bulk", response_model=List[schemas.Alimento])
def create_alimentos_bulk(alimentos: List[schemas.AlimentoCreate], db: Session = Depends(get_db)):
    db_alimentos = []
    for alimento_data in alimentos:
        db_alimento = models.Alimento(**alimento_data.dict())
        db.add(db_alimento)
        db_alimentos.append(db_alimento)
    db.commit()
    for db_alimento in db_alimentos:
        db.refresh(db_alimento)
    return db_alimentos

@router.get("/{alimento_id}", response_model=schemas.Alimento)
def get_alimento(alimento_id: int, db: Session = Depends(get_db)):
    alimento = db.query(models.Alimento).options(joinedload(models.Alimento.categoria)).filter(models.Alimento.id == alimento_id).first()
    if alimento is None:
        raise HTTPException(status_code=404, detail="Alimento no encontrado")
    return alimento

@router.post("/", response_model=schemas.Alimento)
def create_alimento(alimento: schemas.AlimentoCreate, db: Session = Depends(get_db)):
    db_alimento = models.Alimento(**alimento.dict())
    db.add(db_alimento)
    db.commit()
    db.refresh(db_alimento)
    return db_alimento

@router.put("/{alimento_id}", response_model=schemas.Alimento)
def update_alimento(alimento_id: int, alimento: schemas.AlimentoCreate, db: Session = Depends(get_db)):
    db_alimento = db.query(models.Alimento).filter(models.Alimento.id == alimento_id).first()
    if db_alimento is None:
        raise HTTPException(status_code=404, detail="Alimento no encontrado")
    for key, value in alimento.dict().items():
        setattr(db_alimento, key, value)
    db.commit()
    db.refresh(db_alimento)
    return db_alimento

@router.delete("/{alimento_id}", status_code=204)
def delete_alimento(alimento_id: int, db: Session = Depends(get_db)):
    alimento = db.query(models.Alimento).filter(models.Alimento.id == alimento_id).first()
    if alimento is None:
        raise HTTPException(status_code=404, detail="Alimento no encontrado")
    db.delete(alimento)
    db.commit()
    return None

@router.get("/categoria/{categoria_id}", response_model=List[schemas.Alimento])
def get_alimentos_by_categoria(categoria_id: int, db: Session = Depends(get_db)):
    alimentos = db.query(models.Alimento).options(joinedload(models.Alimento.categoria)).filter(models.Alimento.categoria_id == categoria_id).all()
    return alimentos 