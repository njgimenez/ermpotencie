from sqlalchemy.orm import Session
import json

import database
import models
import schemas

def import_data():
    db: Session = database.SessionLocal()
    try:
        with open("backend/backup_data.json", "r", encoding="utf-8") as f:
            backup_data = json.load(f)

        # Importar categorías
        for categoria_data in backup_data.get("categorias", []):
            categoria_id = categoria_data.pop("id")
            existing_categoria = db.query(models.Categoria).filter(models.Categoria.id == categoria_id).first()
            if not existing_categoria:
                categoria = models.Categoria(**categoria_data)
                db.add(categoria)
                db.flush() # Para que el ID esté disponible si es necesario
                db.refresh(categoria)
            else:
                # Actualizar categoría existente si es necesario, o simplemente pasar
                pass 
        db.commit()

        # Importar alimentos
        for alimento_data in backup_data.get("alimentos", []):
            alimento_id = alimento_data.pop("id")
            # Asegurarse de que categoria_nombre no se pase al modelo, ya que es una propiedad
            alimento_data.pop("categoria_nombre", None)
            
            existing_alimento = db.query(models.Alimento).filter(models.Alimento.id == alimento_id).first()
            if not existing_alimento:
                alimento = models.Alimento(**alimento_data)
                db.add(alimento)
            else:
                # Actualizar alimento existente si es necesario
                for key, value in alimento_data.items():
                    setattr(existing_alimento, key, value)

        db.commit()

        print("Datos importados desde backend/backup_data.json con éxito.")

    except FileNotFoundError:
        print("No se encontró el archivo backend/backup_data.json. No hay datos para importar.")
    except Exception as e:
        print(f"Error al importar datos: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    import_data() 