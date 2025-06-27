#!/usr/bin/env python3
"""
Script para verificar y crear usuario admin si es necesario
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database import SessionLocal
from models import User, UserRole
from auth import get_password_hash

def check_and_create_admin():
    db = SessionLocal()
    
    try:
        # Verificar si existe el usuario admin
        admin = db.query(User).filter(User.username == 'admin').first()
        
        if admin:
            print(f"✅ Usuario admin existe con rol: {admin.role}")
            return admin
        else:
            print("❌ Usuario admin no existe. Creando...")
            
            # Crear usuario admin
            admin_user = User(
                username="admin",
                password=get_password_hash("admin123"),  # Contraseña por defecto
                role=UserRole.ADMIN,
                is_active=True
            )
            
            db.add(admin_user)
            db.commit()
            db.refresh(admin_user)
            
            print("✅ Usuario admin creado exitosamente")
            print(f"   Username: admin")
            print(f"   Password: admin123")
            print(f"   Role: {admin_user.role}")
            
            return admin_user
            
    except Exception as e:
        print(f"❌ Error: {e}")
        db.rollback()
        return None
    finally:
        db.close()

if __name__ == "__main__":
    check_and_create_admin() 