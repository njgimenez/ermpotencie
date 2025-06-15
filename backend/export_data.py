from sqlalchemy.orm import Session
import json

import database
import models
import schemas

def export_data():
    db: Session = database.SessionLocal()
    try:
        # Exportar categorías
        categorias_db = db.query(models.Categoria).all()
        categorias_data = [schemas.Categoria.model_validate(c).model_dump() for c in categorias_db]

        # Exportar alimentos
        alimentos_db = db.query(models.Alimento).all()
        alimentos_data = [
            schemas.Alimento.model_validate(a).model_dump()
            for a in alimentos_db
        ]

        backup_data = {
            "categorias": categorias_data,
            "alimentos": alimentos_data
        }

        with open("backend/backup_data.json", "w", encoding="utf-8") as f:
            json.dump(backup_data, f, ensure_ascii=False, indent=4)
        print("Datos exportados a backend/backup_data.json con éxito.")

    except Exception as e:
        print(f"Error al exportar datos: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    export_data() 