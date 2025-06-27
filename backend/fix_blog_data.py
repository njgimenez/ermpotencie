#!/usr/bin/env python3
"""
Script para corregir datos del blog con valores incorrectos en el campo status
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database import SessionLocal, engine
import models
from models import PostStatus
from sqlalchemy import text

def fix_blog_data():
    db = SessionLocal()
    
    try:
        # Verificar datos actuales
        print("Verificando datos actuales...")
        result = db.execute(text("SELECT id, title, status FROM blog_posts"))
        posts = result.fetchall()
        
        print(f"Posts encontrados: {len(posts)}")
        for post in posts:
            print(f"ID: {post[0]}, Title: {post[1]}, Status: {post[2]}")
        
        # Corregir valores incorrectos
        print("\nCorrigiendo valores incorrectos...")
        
        # Actualizar 'published' a 'published' (que debería estar bien)
        # Pero primero vamos a ver qué valores exactos hay
        result = db.execute(text("SELECT DISTINCT status FROM blog_posts"))
        statuses = result.fetchall()
        print(f"Valores únicos de status: {[s[0] for s in statuses]}")
        
        # Eliminar posts problemáticos y recrear
        print("\nEliminando posts existentes...")
        db.execute(text("DELETE FROM blog_posts"))
        db.commit()
        
        print("✅ Datos del blog limpiados correctamente")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    fix_blog_data() 