#!/usr/bin/env python3
"""
Script para crear entradas de ejemplo en el blog
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database import SessionLocal, engine
import models
from models import PostStatus, UserRole
import datetime

def create_sample_posts():
    db = SessionLocal()
    
    try:
        # Verificar si ya existen posts
        existing_posts = db.query(models.BlogPost).count()
        if existing_posts > 0:
            print(f"Ya existen {existing_posts} entradas en el blog. Saltando creación de datos de ejemplo.")
            return
        
        # Obtener un usuario admin para asignar como autor
        admin_user = db.query(models.User).filter(models.User.role == UserRole.ADMIN).first()
        if not admin_user:
            print("No se encontró un usuario administrador. Creando uno...")
            admin_user = models.User(
                username="admin",
                email="admin@example.com",
                role=UserRole.ADMIN,
                is_active=True
            )
            db.add(admin_user)
            db.commit()
            db.refresh(admin_user)
        
        # Datos de ejemplo
        sample_posts = [
            {
                "title": "Beneficios de una dieta equilibrada",
                "excerpt": "Descubre cómo una alimentación balanceada puede transformar tu salud física y mental, mejorando tu calidad de vida y previniendo enfermedades.",
                "content": """
                <h2>¿Qué es una dieta equilibrada?</h2>
                <p>Una dieta equilibrada es aquella que proporciona todos los nutrientes necesarios en las cantidades adecuadas para mantener una buena salud. Esto incluye carbohidratos, proteínas, grasas, vitaminas, minerales y agua.</p>
                
                <h3>Beneficios principales:</h3>
                <ul>
                    <li><strong>Energía sostenible:</strong> Los carbohidratos complejos proporcionan energía de liberación lenta</li>
                    <li><strong>Desarrollo muscular:</strong> Las proteínas son esenciales para la construcción y reparación de tejidos</li>
                    <li><strong>Salud cardiovascular:</strong> Las grasas saludables protegen el corazón</li>
                    <li><strong>Sistema inmune:</strong> Las vitaminas y minerales fortalecen las defensas</li>
                </ul>
                
                <h3>Consejos prácticos:</h3>
                <p>Incluye en tu dieta diaria:</p>
                <ul>
                    <li>5 porciones de frutas y verduras</li>
                    <li>Granos enteros</li>
                    <li>Proteínas magras</li>
                    <li>Grasas saludables</li>
                </ul>
                """,
                "category": "Nutrición",
                "tags": ["dieta", "salud", "nutrición", "bienestar"],
                "status": PostStatus.PUBLISHED,
                "featured": True,
                "allow_comments": True,
                "pin_to_top": False,
                "image_url": "https://images.unsplash.com/photo-1490645935967-10de6ba17061?w=800&h=400&fit=crop",
                "meta_description": "Descubre los beneficios de una dieta equilibrada y cómo puede mejorar tu salud física y mental."
            },
            {
                "title": "Mitos y realidades sobre los carbohidratos",
                "excerpt": "Desmentimos las creencias populares y te contamos la verdad sobre este macronutriente esencial que ha sido malentendido durante años.",
                "content": """
                <h2>Los carbohidratos no son el enemigo</h2>
                <p>Durante años, los carbohidratos han sido demonizados en las dietas populares. Sin embargo, son una parte esencial de una alimentación saludable.</p>
                
                <h3>Mitos comunes:</h3>
                <ul>
                    <li><strong>Mito:</strong> "Los carbohidratos engordan"</li>
                    <li><strong>Realidad:</strong> El exceso de calorías engorda, no los carbohidratos específicamente</li>
                    <li><strong>Mito:</strong> "Debes eliminarlos para perder peso"</li>
                    <li><strong>Realidad:</strong> Los carbohidratos complejos pueden ayudar en la pérdida de peso</li>
                </ul>
                
                <h3>Tipos de carbohidratos:</h3>
                <p><strong>Carbohidratos simples:</strong> Azúcares refinados, dulces, bebidas azucaradas</p>
                <p><strong>Carbohidratos complejos:</strong> Granos enteros, legumbres, frutas, verduras</p>
                
                <h3>Recomendaciones:</h3>
                <ul>
                    <li>Elige carbohidratos complejos</li>
                    <li>Incluye fibra en tu dieta</li>
                    <li>Modera el consumo de azúcares simples</li>
                    <li>Combina con proteínas y grasas saludables</li>
                </ul>
                """,
                "category": "Nutrición",
                "tags": ["carbohidratos", "mitos", "dieta", "azúcares"],
                "status": PostStatus.PUBLISHED,
                "featured": False,
                "allow_comments": True,
                "pin_to_top": False,
                "image_url": "https://images.unsplash.com/photo-1519996529931-28324d5a630e?w=800&h=400&fit=crop",
                "meta_description": "Descubre la verdad sobre los carbohidratos y por qué son importantes para tu salud."
            },
            {
                "title": "La importancia de la hidratación",
                "excerpt": "No solo es beber agua, sino entender por qué es vital para cada función de tu cuerpo y cómo mantenerte hidratado correctamente.",
                "content": """
                <h2>El agua es vida</h2>
                <p>El agua representa aproximadamente el 60% de nuestro cuerpo y es esencial para prácticamente todas las funciones corporales.</p>
                
                <h3>Funciones del agua en el cuerpo:</h3>
                <ul>
                    <li><strong>Transporte de nutrientes:</strong> Lleva vitaminas y minerales a las células</li>
                    <li><strong>Regulación térmica:</strong> Mantiene la temperatura corporal</li>
                    <li><strong>Eliminación de desechos:</strong> Ayuda a expulsar toxinas</li>
                    <li><strong>Lubricación:</strong> Protege articulaciones y órganos</li>
                </ul>
                
                <h3>Señales de deshidratación:</h3>
                <ul>
                    <li>Sed</li>
                    <li>Orina oscura</li>
                    <li>Fatiga</li>
                    <li>Dolor de cabeza</li>
                    <li>Boca seca</li>
                </ul>
                
                <h3>¿Cuánta agua necesitas?</h3>
                <p>La recomendación general es de 8 vasos al día, pero esto puede variar según:</p>
                <ul>
                    <li>Tu peso corporal</li>
                    <li>Nivel de actividad física</li>
                    <li>Clima</li>
                    <li>Dieta</li>
                </ul>
                
                <h3>Consejos para mantenerse hidratado:</h3>
                <ul>
                    <li>Bebe agua regularmente durante el día</li>
                    <li>Lleva una botella de agua contigo</li>
                    <li>Come frutas y verduras con alto contenido de agua</li>
                    <li>Bebe más agua durante el ejercicio</li>
                </ul>
                """,
                "category": "Salud",
                "tags": ["hidratación", "agua", "salud", "bienestar"],
                "status": PostStatus.PUBLISHED,
                "featured": False,
                "allow_comments": True,
                "pin_to_top": False,
                "image_url": "https://images.unsplash.com/photo-1559827260-dc66d52bef19?w=800&h=400&fit=crop",
                "meta_description": "Descubre por qué la hidratación es fundamental para tu salud y cómo mantenerte hidratado correctamente."
            },
            {
                "title": "Superalimentos: ¿Realidad o marketing?",
                "excerpt": "Analizamos qué hay detrás del término 'superalimento' y cuáles realmente merecen ese título basándonos en evidencia científica.",
                "content": """
                <h2>¿Qué son los superalimentos?</h2>
                <p>El término 'superalimento' no tiene una definición científica oficial, pero generalmente se refiere a alimentos con alta densidad nutricional y beneficios para la salud.</p>
                
                <h3>Superalimentos respaldados por la ciencia:</h3>
                <ul>
                    <li><strong>Arándanos:</strong> Alto contenido de antioxidantes</li>
                    <li><strong>Salmón:</strong> Rico en omega-3</li>
                    <li><strong>Espinacas:</strong> Excelente fuente de hierro y vitaminas</li>
                    <li><strong>Nueces:</strong> Grasas saludables y proteínas</li>
                    <li><strong>Quinoa:</strong> Proteína completa y fibra</li>
                </ul>
                
                <h3>Realidad vs Marketing:</h3>
                <p><strong>Realidad:</strong> Algunos alimentos tienen propiedades nutricionales excepcionales</p>
                <p><strong>Marketing:</strong> El término se usa a menudo para vender productos caros</p>
                
                <h3>Consejos para elegir:</h3>
                <ul>
                    <li>Busca evidencia científica</li>
                    <li>No te dejes llevar por modas</li>
                    <li>Incluye variedad en tu dieta</li>
                    <li>Considera alimentos locales y accesibles</li>
                </ul>
                """,
                "category": "Nutrición",
                "tags": ["superalimentos", "nutrición", "antioxidantes", "salud"],
                "status": PostStatus.PUBLISHED,
                "featured": False,
                "allow_comments": True,
                "pin_to_top": False,
                "image_url": "https://images.unsplash.com/photo-1540420773420-3366772f4999?w=800&h=400&fit=crop",
                "meta_description": "Analizamos qué hay detrás del término superalimento y cuáles realmente merecen ese título."
            },
            {
                "title": "Planificación de comidas para principiantes",
                "excerpt": "Aprende a planificar tus comidas de manera efectiva para ahorrar tiempo, dinero y mantener una alimentación saludable.",
                "content": """
                <h2>¿Por qué planificar las comidas?</h2>
                <p>La planificación de comidas puede transformar tu relación con la alimentación, ayudándote a tomar mejores decisiones y ahorrar recursos.</p>
                
                <h3>Beneficios de la planificación:</h3>
                <ul>
                    <li><strong>Ahorro de tiempo:</strong> Menos decisiones diarias sobre qué comer</li>
                    <li><strong>Ahorro de dinero:</strong> Compras más eficientes</li>
                    <li><strong>Mejor nutrición:</strong> Comidas más balanceadas</li>
                    <li><strong>Reducción del desperdicio:</strong> Usas lo que compras</li>
                </ul>
                
                <h3>Pasos para planificar:</h3>
                <ol>
                    <li><strong>Evalúa tu semana:</strong> Considera tu horario y actividades</li>
                    <li><strong>Planifica el menú:</strong> Decide qué comerás cada día</li>
                    <li><strong>Haz la lista de compras:</strong> Basada en tu plan</li>
                    <li><strong>Prepara por adelantado:</strong> Cocina en lotes cuando sea posible</li>
                </ol>
                
                <h3>Consejos prácticos:</h3>
                <ul>
                    <li>Comienza con 3-4 días de planificación</li>
                    <li>Incluye comidas que te gusten</li>
                    <li>Ten opciones de respaldo</li>
                    <li>Usa ingredientes versátiles</li>
                </ul>
                """,
                "category": "Nutrición",
                "tags": ["planificación", "comidas", "organización", "dieta"],
                "status": PostStatus.PUBLISHED,
                "featured": False,
                "allow_comments": True,
                "pin_to_top": False,
                "image_url": "https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?w=800&h=400&fit=crop",
                "meta_description": "Aprende a planificar tus comidas de manera efectiva para una alimentación más saludable y organizada."
            }
        ]
        
        # Crear las entradas
        for i, post_data in enumerate(sample_posts):
            # Ajustar fechas para que sean diferentes
            publish_date = datetime.datetime.now() - datetime.timedelta(days=i*2)
            
            blog_post = models.BlogPost(
                title=post_data["title"],
                excerpt=post_data["excerpt"],
                content=post_data["content"],
                category=post_data["category"],
                tags=post_data["tags"],
                status=post_data["status"],
                featured=post_data["featured"],
                allow_comments=post_data["allow_comments"],
                pin_to_top=post_data["pin_to_top"],
                image_url=post_data["image_url"],
                meta_description=post_data["meta_description"],
                author_id=admin_user.id,
                author_name=admin_user.username,
                published_at=publish_date,
                last_updated_at=datetime.datetime.now()
            )
            
            db.add(blog_post)
            print(f"Creando entrada: {post_data['title']}")
        
        db.commit()
        print(f"✅ Se crearon {len(sample_posts)} entradas de ejemplo en el blog")
        
    except Exception as e:
        print(f"❌ Error creando entradas de ejemplo: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    create_sample_posts() 