from sqlalchemy.orm import Session
from .database import SessionLocal, engine
from .models import User, UserRole
from .auth import get_password_hash

def reset_admin_password():
    db: Session = SessionLocal()
    try:
        admin_user = db.query(User).filter(User.username == "admin").first()
        if admin_user:
            new_hashed_password = get_password_hash("admin1234")
            admin_user.password = new_hashed_password
            admin_user.is_first_login = True # Forzar el primer login
            db.commit()
            print("Contraseña de admin reiniciada y is_first_login establecido a True.")
        else:
            print("Usuario admin no encontrado.")
    except Exception as e:
        print(f"Error al resetear la contraseña del admin: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    reset_admin_password() 