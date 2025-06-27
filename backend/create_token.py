#!/usr/bin/env python3
"""
Script para generar un nuevo token JWT para el usuario admin
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from auth import create_access_token
from datetime import timedelta

def create_admin_token():
    # Crear token para el usuario admin
    token_data = {"sub": "admin"}
    token = create_access_token(
        data=token_data,
        expires_delta=timedelta(days=30)  # Token válido por 30 días
    )
    
    print("✅ Nuevo token generado para admin:")
    print(f"Token: {token}")
    print("\n📋 Copia este token y reemplázalo en el localStorage del navegador:")
    print("localStorage.setItem('token', 'TU_TOKEN_AQUI')")
    
    return token

if __name__ == "__main__":
    create_admin_token() 