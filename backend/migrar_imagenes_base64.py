import os
import base64
import uuid
from sqlalchemy.orm import Session
from models import BlogPost
from database import SessionLocal

# Configuración
UPLOAD_DIR = "static/images/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)
BASE_URL = "https://nutri-backend.fly.dev/static/images/uploads/"

def is_base64_image(data):
    return isinstance(data, str) and data.startswith("data:image/")

def save_base64_image(data_url):
    # data_url: "data:image/png;base64,..."
    header, encoded = data_url.split(",", 1)
    ext = header.split(";")[0].split("/")[1]  # png, jpeg, etc
    filename = f"{uuid.uuid4()}.{ext}"
    file_path = os.path.join(UPLOAD_DIR, filename)
    with open(file_path, "wb") as f:
        f.write(base64.b64decode(encoded))
    return BASE_URL + filename

def main():
    db: Session = SessionLocal()
    posts = db.query(BlogPost).filter(BlogPost.image_url.like("data:image/%")).all()
    print(f"Entradas encontradas con imagen base64: {len(posts)}")
    for post in posts:
        try:
            print(f"Procesando post ID {post.id}...")
            new_url = save_base64_image(post.image_url)
            post.image_url = new_url
            db.add(post)
            print(f"Imagen migrada a: {new_url}")
        except Exception as e:
            print(f"Error procesando post ID {post.id}: {e}")
    db.commit()
    db.close()
    print("¡Migración completada!")

if __name__ == "__main__":
    main() 