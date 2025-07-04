from sqlalchemy.orm import sessionmaker
from models import Base, Categoria, Alimento, User, BlogPost, Tag, BlogCategory
from database import engine, SessionLocal
from auth import get_password_hash
from datetime import datetime, timedelta
from sqlalchemy.sql import text
from sqlalchemy import inspect
import os
import requests
from urllib.parse import urlparse

def verify_image_url(url):
    """Verificar si una URL de imagen es accesible"""
    if not url:
        return False
    
    try:
        # Verificar URLs locales
        if url.startswith('/static/'):
            return True  # Asumimos que las imágenes locales existen
        
        # Verificar URLs externas
        response = requests.head(url, timeout=10, allow_redirects=True)
        return response.status_code == 200
    except Exception as e:
        print(f"⚠️  Error verificando URL {url}: {e}")
        return False

def fix_database_schema():
    """Arreglar el esquema de la base de datos agregando columnas faltantes"""
    print("🔧 Verificando y arreglando esquema de la base de datos...")
    
    try:
        # Obtener columnas existentes
        inspector = inspect(engine)
        columns = inspector.get_columns('blog_posts')
        existing_columns = [col['name'] for col in columns]
        
        print(f"📋 Columnas existentes en blog_posts: {', '.join(existing_columns)}")
        
        # Definir las columnas que deberían existir
        required_columns = {
            'excerpt': 'ALTER TABLE blog_posts ADD COLUMN excerpt TEXT;',
            'image_url': 'ALTER TABLE blog_posts ADD COLUMN image_url VARCHAR;',
            'status': 'ALTER TABLE blog_posts ADD COLUMN status VARCHAR NOT NULL DEFAULT \'draft\';',
            'publish_date': 'ALTER TABLE blog_posts ADD COLUMN publish_date TIMESTAMP WITH TIME ZONE;',
            'published_at': 'ALTER TABLE blog_posts ADD COLUMN published_at TIMESTAMP WITH TIME ZONE;',
            'last_updated_at': 'ALTER TABLE blog_posts ADD COLUMN last_updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP;',
            'category': 'ALTER TABLE blog_posts ADD COLUMN category VARCHAR;',
            'author_name': 'ALTER TABLE blog_posts ADD COLUMN author_name VARCHAR;',
            'meta_description': 'ALTER TABLE blog_posts ADD COLUMN meta_description TEXT;',
            'featured': 'ALTER TABLE blog_posts ADD COLUMN featured BOOLEAN DEFAULT FALSE;',
            'allow_comments': 'ALTER TABLE blog_posts ADD COLUMN allow_comments BOOLEAN DEFAULT TRUE;',
            'pin_to_top': 'ALTER TABLE blog_posts ADD COLUMN pin_to_top BOOLEAN DEFAULT FALSE;',
            'blog_category_id': 'ALTER TABLE blog_posts ADD COLUMN blog_category_id INTEGER REFERENCES blog_categories(id);'
        }
        
        added_columns = []
        
        with engine.connect() as conn:
            for column_name, sql in required_columns.items():
                if column_name not in existing_columns:
                    try:
                        conn.execute(text(sql))
                        added_columns.append(column_name)
                        print(f"✅ Agregada columna: {column_name}")
                    except Exception as e:
                        print(f"⚠️  Error agregando columna {column_name}: {e}")
            
            conn.commit()
        
        if added_columns:
            print(f"✅ Se agregaron {len(added_columns)} columnas: {', '.join(added_columns)}")
        else:
            print("✅ Todas las columnas ya existen")
            
    except Exception as e:
        print(f"⚠️  Error verificando esquema: {e}")

def init_db():
    """Inicializar la base de datos con todos los datos necesarios"""
    try:
        print("🔍 Verificando conexión a la base de datos...")
        db = SessionLocal()
        db.execute(text("SELECT 1"))
        print("✅ Conexión a la base de datos establecida")
        
        # ELIMINAR TODAS LAS SECUENCIAS HUÉRFANAS (PostgreSQL)
        print("🗑️  Eliminando secuencias huérfanas...")
        with engine.connect() as conn:
            inspector = inspect(engine)
            seqs = conn.execute(text("""
                SELECT sequence_name FROM information_schema.sequences WHERE sequence_schema='public';
            """)).fetchall()
            for seq in seqs:
                seq_name = seq[0]
                try:
                    conn.execute(text(f"DROP SEQUENCE IF EXISTS {seq_name} CASCADE"))
                    print(f"✅ Secuencia {seq_name} eliminada")
                except Exception as e:
                    print(f"⚠️  Error eliminando secuencia {seq_name}: {e}")
            conn.commit()
        print("✅ Secuencias huérfanas eliminadas")
        
        # ELIMINAR TODA LA DATA Y ESTRUCTURAS EXISTENTES
        print("🗑️  Eliminando todas las tablas y datos existentes...")
        with engine.connect() as conn:
            conn.execute(text("SET session_replication_role = replica;"))
            inspector = inspect(engine)
            tables = inspector.get_table_names()
            tables_to_drop = [
                'blogpost_tag', 'blog_posts', 'blog_categories', 'tags',
                'alimentos', 'categorias', 'users', 'alembic_version'
            ]
            for table in tables_to_drop:
                if table in tables:
                    try:
                        conn.execute(text(f"DROP TABLE IF EXISTS {table} CASCADE"))
                        print(f"✅ Tabla {table} eliminada")
                    except Exception as e:
                        print(f"⚠️  Error eliminando tabla {table}: {e}")
            conn.execute(text("SET session_replication_role = DEFAULT;"))
            conn.commit()
        print("✅ Todas las tablas eliminadas exitosamente")
        
        # CREAR LAS TABLAS DESDE CERO
        print("🔧 Creando tablas desde cero...")
        Base.metadata.create_all(bind=engine)
        print("✅ Tablas creadas exitosamente")

        # AHORA SÍ: ARREGLAR ESQUEMA SI ES NECESARIO
        try:
            fix_database_schema()
        except Exception as e:
            print(f"⚠️  Error arreglando esquema: {e}")
        
        # Datos extraídos de la base de datos actual

        # Datos de categorías
        categorias = [
        {
                "id": 2,
                "nombre": "Carnes"
        },
        {
                "id": 3,
                "nombre": "Frutas"
        },
        {
                "id": 4,
                "nombre": "Verduras"
        },
        {
                "id": 5,
                "nombre": "Cereales"
        },
        {
                "id": 6,
                "nombre": "Bebidas"
        }
]

        # Datos de alimentos
        alimentos = [
        {
                "id": 7,
                "nombre": "Arroz Integral",
                "marca": "Costeño",
                "porcion": "750 g",
                "calorias": 1500.0,
                "proteinas": 0.0,
                "carbohidratos": 0.0,
                "grasas": 0.0,
                "fibra": 0.0,
                "imagen": "https://plazavea.vteximg.com.br/arquivos/ids/27595661-450-450/912752.jpg?v=638319169622030000",
                "categoria_id": 5
        },
        {
                "id": 1,
                "nombre": "Leche Deslactosada",
                "marca": "Santa Clara",
                "porcion": "100 ml",
                "calorias": 50.0,
                "proteinas": 3.3,
                "carbohidratos": 4.8,
                "grasas": 1.5,
                "fibra": 0.0,
                "imagen": "/static/images/cropped_image_1.png",
                "categoria_id": None
        },
        {
                "id": 2,
                "nombre": "Leche Deslactosada Light",
                "marca": "Santa Clara",
                "porcion": "100 ml",
                "calorias": 36.0,
                "proteinas": 3.4,
                "carbohidratos": 4.9,
                "grasas": 0.1,
                "fibra": 0.0,
                "imagen": "/static/images/cropped_image_2.png",
                "categoria_id": None
        },
        {
                "id": 3,
                "nombre": "Leche con Proteína sabor Vainilla",
                "marca": "LALA",
                "porcion": "100 ml",
                "calorias": 71.0,
                "proteinas": 15.0,
                "carbohidratos": 5.0,
                "grasas": 1.0,
                "fibra": 0.0,
                "imagen": "/static/images/cropped_image_3.png",
                "categoria_id": None
        },
        {
                "id": 4,
                "nombre": "Leche Entera Orgánica",
                "marca": "LALA",
                "porcion": "100 ml",
                "calorias": 58.0,
                "proteinas": 3.2,
                "carbohidratos": 4.7,
                "grasas": 3.0,
                "fibra": 0.0,
                "imagen": "/static/images/cropped_image_4.png",
                "categoria_id": None
        },
        {
                "id": 5,
                "nombre": "Leche Semidescremada",
                "marca": "LALA",
                "porcion": "100 ml",
                "calorias": 46.0,
                "proteinas": 3.3,
                "carbohidratos": 4.8,
                "grasas": 1.5,
                "fibra": 0.0,
                "imagen": "/static/images/cropped_image_5.png",
                "categoria_id": None
        },
        {
                "id": 6,
                "nombre": "Leche Fresca Deslactosada",
                "marca": "LALA",
                "porcion": "100 ml",
                "calorias": 42.0,
                "proteinas": 3.2,
                "carbohidratos": 4.8,
                "grasas": 1.2,
                "fibra": 0.0,
                "imagen": "/static/images/cropped_image_6.png",
                "categoria_id": None
        }
]

        # Datos de usuarios
        users_data = [
        {
                "id": 2,
                "username": "ngimenez",
                "password": "$2b$12$h8MHlLEGS39/uRlD0fwU/u4ZC.UrYOW806U2oeDhlYyKV2FuwH8pm",
                "role": "PACIENTE",
                "is_first_login": False,
                "created_at": "2025-06-15T14:39:09.502640-05:00",
                "expires_at": "2025-07-15T19:39:09.729436-05:00",
                "is_active": True
        },
        {
                "id": 1,
                "username": "admin",
                "password": "$2b$12$nlVIYHFtPmIN/Gx8lOa9DOpvQMrOGEIVIcSl6K9WSY57fdYPyof5y",
                "role": "ADMIN",
                "is_first_login": False,
                "created_at": "2025-06-15T19:11:03.242329-05:00",
                "expires_at": "2026-06-15T19:11:03.242353-05:00",
                "is_active": True
        },
        {
                "id": 3,
                "username": "mmujica",
                "password": "$2b$12$E95dAOHt3Yj9mOC9URsSI.UExYH2sfYxsNofVINdr.j0V5L/G/Pum",
                "role": "PACIENTE",
                "is_first_login": False,
                "created_at": "2025-06-15T15:02:40.187235-05:00",
                "expires_at": "2025-07-15T20:02:40.426672-05:00",
                "is_active": True
        },
        {
                "id": 4,
                "username": "pperez",
                "password": "$2b$12$TZe3BU6xX1f5vzJrc.vsE.PlglZktdM7AFFcla2KB/rY7L4usnk62",
                "role": "PACIENTE",
                "is_first_login": False,
                "created_at": "2025-06-15T15:05:04.414916-05:00",
                "expires_at": "2025-07-15T20:05:04.643309-05:00",
                "is_active": True
        },
        {
                "id": 5,
                "username": "Gandres",
                "password": "$2b$12$c/QwMU8UMMrtVexIUJO/ueOW.a4QROojdGd6D88SAep/4LwptJVt.",
                "role": "PACIENTE",
                "is_first_login": False,
                "created_at": "2025-06-15T21:26:34.095436-05:00",
                "expires_at": "2025-07-16T02:26:34.354436-05:00",
                "is_active": True
        }
]

        # Datos de categorías del blog
        blog_categories_data = [
        {
                "id": 3,
                "nombre": "Nutrición"
        },
        {
                "id": 4,
                "nombre": "Salud"
        }
]

        # Datos de tags
        tags_data = [
        {
                "id": 2,
                "nombre": "salud"
        },
        {
                "id": 3,
                "nombre": "nutrición"
        },
        {
                "id": 4,
                "nombre": "bienestar"
        },
        {
                "id": 5,
                "nombre": "carbohidratos"
        },
        {
                "id": 6,
                "nombre": "mitos"
        },
        {
                "id": 9,
                "nombre": "agua"
        },
        {
                "id": 10,
                "nombre": "superalimentos"
        },
        {
                "id": 11,
                "nombre": "antioxidantes"
        },
        {
                "id": 12,
                "nombre": "planificación"
        },
        {
                "id": 13,
                "nombre": "comidas"
        },
        {
                "id": 14,
                "nombre": "organización"
        },
        {
                "id": 16,
                "nombre": "Mujer"
        },
        {
                "id": 17,
                "nombre": "Antojos"
        },
        {
                "id": 18,
                "nombre": "Dieta"
        },
        {
                "id": 19,
                "nombre": "Arroz"
        },
        {
                "id": 20,
                "nombre": "hierro"
        }
]

        # Datos de posts del blog
        blog_posts_data = [
        {
                "id": 5,
                "title": "Beneficios de una dieta equilibrada",
                "content": "<p>\n                </p><h2>¿Qué es una dieta equilibrada?</h2><p>\n                </p><p>Una dieta equilibrada es aquella que proporciona todos los nutrientes necesarios en las cantidades adecuadas para mantener una buena salud. Esto incluye carbohidratos, proteínas, grasas, vitaminas, minerales y agua.</p><p>\n                \n                </p><h3>Beneficios principales:</h3><p>\n                </p><p><br></p><p>\n                \n                </p><h3>Consejos prácticos:</h3><p>\n                </p><p>Incluye en tu dieta diaria:</p><p>\n                </p><p><br></p><p>\n                </p>",
                "author_id": 1,
                "published_at": "2025-06-26T19:36:33.394278-05:00",
                "last_updated_at": "2025-06-27T11:43:59.633260-05:00",
                "excerpt": "Descubre cómo una alimentación balanceada puede transformar tu salud física y mental, mejorando tu calidad de vida y previniendo enfermedades.",
                "image_url": "https://images.unsplash.com/photo-1490645935967-10de6ba17061?w=800&h=400&fit=crop",
                "status": "PUBLISHED",
                "publish_date": None,
                "category": "Nutrición",
                "author_name": "admin",
                "meta_description": "Descubre los beneficios de una dieta equilibrada y cómo puede mejorar tu salud física y mental.",
                "featured": True,
                "allow_comments": True,
                "pin_to_top": False,
                "blog_category_id": 3
        },
        {
                "id": 11,
                "title": "Nutrición con propósito: construyendo salud desde el vientre hasta la infancia",
                "content": "<h4><strong>Por qué los primeros 1,000 días importan tanto</strong></h4><p>Desde el momento en que una nueva vida se gesta en el vientre, comienza una etapa crucial: los <strong>primeros 1,000 días</strong>, que comprenden el embarazo, la lactancia y los primeros dos años de vida del niño. Este período es una ventana única de oportunidad en la que la nutrición tiene un impacto directo en el desarrollo cerebral, la formación del sistema inmunológico y la prevención de enfermedades crónicas como la obesidad, la diabetes y las alergias.</p><p>Estudios recientes han demostrado que <strong>una alimentación deficiente durante esta etapa puede tener efectos irreversibles</strong> en la salud futura. Pero también nos muestran el lado positivo: una nutrición adecuada puede ser una verdadera inversión en salud a largo plazo.</p><h4><strong>Nutrición en el embarazo: alimentar dos cuerpos, pero también dos futuros</strong></h4><p>Durante el embarazo, las necesidades nutricionales de la madre cambian significativamente. No se trata de “comer por dos”, sino de <strong>comer con conciencia por dos</strong>. Nutrientes clave como <strong>ácido fólico, hierro, calcio, yodo y omega-3</strong> son esenciales para el desarrollo adecuado del feto y para mantener la energía y bienestar de la madre.</p><p>Además, hay una creciente evidencia de que lo que una madre come puede influir en la expresión genética del bebé, un fenómeno conocido como <strong>epigenética nutricional</strong>. Es decir, la dieta materna puede activar o desactivar ciertos genes relacionados con enfermedades futuras.</p><h4><strong>Los primeros alimentos del bebé: más que papillas</strong></h4><p>La introducción de alimentos sólidos (entre los 6 y 12 meses) es mucho más que un cambio de textura o sabor. Es una etapa crítica para:</p><ol><li data-list=\"bullet\"><span class=\"ql-ui\" contenteditable=\"false\"></span>Prevenir deficiencias nutricionales, como hierro y zinc.</li><li data-list=\"bullet\"><span class=\"ql-ui\" contenteditable=\"false\"></span>Estimular el desarrollo neuromotor a través del acto de masticar.</li><li data-list=\"bullet\"><span class=\"ql-ui\" contenteditable=\"false\"></span>Formar preferencias alimentarias saludables que se mantendrán toda la vida.</li></ol><p>Incluir alimentos reales, variados y nutritivos desde el inicio —como frutas, vegetales, legumbres, pescados grasos y cereales integrales— es una de las mejores estrategias preventivas.</p><h4><strong>Niños selectivos o mal comedores: ¿es normal o hay que intervenir?</strong></h4><p>Es normal que los niños tengan etapas de menor apetito o rechacen ciertos alimentos, pero <strong>no debemos normalizar una dieta pobre en calidad</strong> solo porque \"ya comerá después\". El entorno familiar, la exposición constante a nuevos alimentos y un enfoque sin presiones son claves para desarrollar una relación sana con la comida.</p><p>Como nutricionista clínica, recomiendo evitar frases como “si no comes, no hay postre” y en su lugar crear rutinas, servir porciones pequeñas y comer en familia sin pantallas.</p><h4><strong>Cuidar su nutrición es cuidar su presente... y su futuro</strong></h4><p>Una buena nutrición no se trata de perfección, sino de equilibrio y consistencia. Comer saludable no tiene que ser costoso ni complicado. Se trata de entender que <strong>cada decisión alimentaria construye un cuerpo, una mente y un futuro</strong>.</p>",
                "author_id": 1,
                "published_at": "2025-06-26T19:54:19.006537-05:00",
                "last_updated_at": "2025-06-27T11:43:42.617821-05:00",
                "excerpt": "Los primeros 1,000 días de vida —desde el embarazo hasta los 2 años— son una ventana única para impactar la salud a largo plazo. En esta entrada te explico por qué una buena nutrición en embarazadas y niños pequeños no es solo importante, sino determinante. Con base científica, ejemplos prácticos y un enfoque humano, este espacio es para quienes buscan alimentar con amor… y con conocimiento.",
                "image_url": "http://localhost:8001/static/images/uploads/88f2f6ec-aa05-48bc-9e05-a9360dfcd12e.png",
                "status": "PUBLISHED",
                "publish_date": None,
                "category": "",
                "author_name": "Nelson Gimenez",
                "meta_description": None,
                "featured": True,
                "allow_comments": True,
                "pin_to_top": False,
                "blog_category_id": 4
        },
        {
                "id": 6,
                "title": "Mitos y realidades sobre los carbohidratos",
                "content": "<p>\n                </p><h2>Los carbohidratos no son el enemigo</h2><p>\n                </p><p>Durante años, los carbohidratos han sido demonizados en las dietas populares. Sin embargo, son una parte esencial de una alimentación saludable.</p><p>\n                \n                </p><h3>Mitos comunes:</h3><p>\n                </p><p><br></p><p>\n                \n                </p><h3>Tipos de carbohidratos:</h3><p>\n                </p><p><strong>Carbohidratos simples:</strong> Azúcares refinados, dulces, bebidas azucaradas</p><p>\n                </p><p><strong>Carbohidratos complejos:</strong> Granos enteros, legumbres, frutas, verduras</p><p>\n                \n                </p><h3>Recomendaciones:</h3><p>\n                </p><p><br></p><p>\n                </p>",
                "author_id": 1,
                "published_at": "2025-06-24T19:36:33.394570-05:00",
                "last_updated_at": "2025-06-27T11:44:12.954235-05:00",
                "excerpt": "Desmentimos las creencias populares y te contamos la verdad sobre este macronutriente esencial que ha sido malentendido durante años.",
                "image_url": "https://images.unsplash.com/photo-1519996529931-28324d5a630e?w=800&h=400&fit=crop",
                "status": "PUBLISHED",
                "publish_date": None,
                "category": "Nutrición",
                "author_name": "admin",
                "meta_description": "Descubre la verdad sobre los carbohidratos y por qué son importantes para tu salud.",
                "featured": False,
                "allow_comments": True,
                "pin_to_top": False,
                "blog_category_id": 3
        },
        {
                "id": 7,
                "title": "La importancia de la hidratación",
                "content": "<p>\n                </p><h2>El agua es vida</h2><p>\n                </p><p>El agua representa aproximadamente el 60% de nuestro cuerpo y es esencial para prácticamente todas las funciones corporales.</p><p>\n                \n                </p><h3>Funciones del agua en el cuerpo:</h3><p>\n                </p><p><br></p><p>\n                \n                </p><h3>Señales de deshidratación:</h3><p>\n                </p><p><br></p><p>\n                \n                </p><h3>¿Cuánta agua necesitas?</h3><p>\n                </p><p>La recomendación general es de 8 vasos al día, pero esto puede variar según:</p><p>\n                </p><p><br></p><p>\n                \n                </p><h3>Consejos para mantenerse hidratado:</h3><p>\n                </p><p><br></p><p>\n                </p>",
                "author_id": 1,
                "published_at": "2025-06-22T19:36:33.394718-05:00",
                "last_updated_at": "2025-06-27T11:44:44.018427-05:00",
                "excerpt": "No solo es beber agua, sino entender por qué es vital para cada función de tu cuerpo y cómo mantenerte hidratado correctamente.",
                "image_url": "https://images.unsplash.com/photo-1559827260-dc66d52bef19?w=800&h=400&fit=crop",
                "status": "PUBLISHED",
                "publish_date": None,
                "category": "Salud",
                "author_name": "admin",
                "meta_description": "Descubre por qué la hidratación es fundamental para tu salud y cómo mantenerte hidratado correctamente.",
                "featured": False,
                "allow_comments": True,
                "pin_to_top": False,
                "blog_category_id": 4
        },
        {
                "id": 8,
                "title": "Superalimentos: ¿Realidad o marketing?",
                "content": "<p>\n                </p><h2>¿Qué son los superalimentos?</h2><p>\n                </p><p>El término 'superalimento' no tiene una definición científica oficial, pero generalmente se refiere a alimentos con alta densidad nutricional y beneficios para la salud.</p><p>\n                \n                </p><h3>Superalimentos respaldados por la ciencia:</h3><p>\n                </p><p><br></p><p>\n                \n                </p><h3>Realidad vs Marketing:</h3><p>\n                </p><p><strong>Realidad:</strong> Algunos alimentos tienen propiedades nutricionales excepcionales</p><p>\n                </p><p><strong>Marketing:</strong> El término se usa a menudo para vender productos caros</p><p>\n                \n                </p><h3>Consejos para elegir:</h3><p>\n                </p><p><br></p><p>\n                </p>",
                "author_id": 1,
                "published_at": "2025-06-20T19:36:33.394818-05:00",
                "last_updated_at": "2025-06-27T11:45:05.368847-05:00",
                "excerpt": "Analizamos qué hay detrás del término 'superalimento' y cuáles realmente merecen ese título basándonos en evidencia científica.",
                "image_url": "https://images.unsplash.com/photo-1540420773420-3366772f4999?w=800&h=400&fit=crop",
                "status": "PUBLISHED",
                "publish_date": None,
                "category": "Nutrición",
                "author_name": "admin",
                "meta_description": "Analizamos qué hay detrás del término superalimento y cuáles realmente merecen ese título.",
                "featured": False,
                "allow_comments": True,
                "pin_to_top": False,
                "blog_category_id": 3
        },
        {
                "id": 12,
                "title": "Antojos en el embarazo: ¿capricho, necesidad o señal del cuerpo?",
                "content": "<h3><strong>¿Qué son realmente los antojos?</strong></h3><p>Los antojos durante el embarazo son <strong>deseos intensos y específicos de ciertos alimentos</strong>, que pueden surgir en cualquier momento y, a veces, ser difíciles de resistir. No es raro que una embarazada quiera a medianoche helado, mango con sal, o incluso ¡algo que nunca le había gustado antes!</p><p><br></p><h3><strong>¿Capricho o necesidad?</strong></h3><p>Aunque muchas veces se dice que los antojos son simplemente emocionales o culturales, en algunos casos pueden tener una base fisiológica. Por ejemplo:</p><ol><li data-list=\"bullet\"><span class=\"ql-ui\" contenteditable=\"false\"></span><strong>Deseo por hielo o tierra (pica):</strong> puede estar asociado a deficiencia de hierro.</li><li data-list=\"bullet\"><span class=\"ql-ui\" contenteditable=\"false\"></span><strong>Ansias por dulces:</strong> pueden relacionarse con cambios en los niveles de glucosa o estados de ansiedad.</li><li data-list=\"bullet\"><span class=\"ql-ui\" contenteditable=\"false\"></span><strong>Craving por alimentos ácidos o salados:</strong> puede ser el cuerpo tratando de equilibrar electrolitos o presión arterial.</li></ol><p>Pero atención: <strong>no todos los antojos significan una carencia</strong>. A veces son simplemente parte de la montaña rusa hormonal del embarazo.</p><p><br></p><h3><strong>¿Debo ceder siempre a los antojos?</strong></h3><p>No necesariamente. El objetivo es <strong>escuchar al cuerpo con conciencia</strong>, y distinguir entre:</p><ol><li data-list=\"bullet\"><span class=\"ql-ui\" contenteditable=\"false\"></span>Un antojo que puede ser una señal (por ejemplo, querer carne roja cuando hay déficit de hierro).</li><li data-list=\"bullet\"><span class=\"ql-ui\" contenteditable=\"false\"></span>Un antojo constante de alimentos ultraprocesados, que puede ser más emocional que físico.</li></ol><p>Como regla general:</p><p> ✅ Responde con alimentos reales siempre que puedas.</p><p> ✅ Evita la culpa: comer una dona de vez en cuando no define tu salud.</p><p> ✅ Busca alternativas nutritivas que satisfagan ese deseo (por ejemplo, chocolate negro con fruta si deseas dulce).</p><p> ✅ Hidrátate bien y duerme: a veces confundimos cansancio o sed con hambre.</p><p><br></p><h3><strong>Cuando los antojos se vuelven una alerta</strong></h3><p>Si los antojos son por sustancias no alimenticias (tierra, tiza, jabón) o si interfieren con una alimentación saludable, es importante consultar con un profesional. En algunos casos puede haber <strong>deficiencias nutricionales reales</strong> que requieren suplementación.</p><h3><strong>En resumen...</strong></h3><p>Los antojos son parte del embarazo, pero no tienen por qué controlarte. Puedes escucharlos, interpretarlos y decidir cómo responderles, siempre desde el equilibrio y sin culpa. Alimentarte bien también es un acto de amor hacia ti y hacia el bebé que estás formando.</p>",
                "author_id": 1,
                "published_at": "2025-06-27T09:28:59.107196-05:00",
                "last_updated_at": "2025-06-27T11:43:21.702250-05:00",
                "excerpt": "Los antojos en el embarazo son famosos… y también incomprendidos. ¿Por qué ocurren? ¿Qué significan? ¿Debemos satisfacerlos todos? En esta entrada te explico, con base científica y en lenguaje claro, qué hay detrás de los antojos, cómo manejarlos sin culpas y cómo reconocer cuándo pueden estar avisando de una carencia nutricional.",
                "image_url": "http://localhost:8001/static/images/uploads/34d9297e-f45f-4fd3-bbe7-e68f82b339ae.png",
                "status": "PUBLISHED",
                "publish_date": None,
                "category": "",
                "author_name": "Lic. Maria Gabriela Mujica",
                "meta_description": None,
                "featured": True,
                "allow_comments": False,
                "pin_to_top": False,
                "blog_category_id": 4
        },
        {
                "id": 9,
                "title": "Planificación de comidas para principiantes",
                "content": "<p>\n                </p><h2>¿Por qué planificar las comidas?</h2><p>\n                </p><p>La planificación de comidas puede transformar tu relación con la alimentación, ayudándote a tomar mejores decisiones y ahorrar recursos.</p><p>\n                \n                </p><h3>Beneficios de la planificación:</h3><p>\n                </p><p><br></p><p>\n                \n                </p><h3>Pasos para planificar:</h3><p>\n                </p><ol><li><span class=\"ql-ui\" contenteditable=\"false\"></span><strong>Evalúa tu semana:</strong> Considera tu horario y actividades</li><li><span class=\"ql-ui\" contenteditable=\"false\"></span><strong>Planifica el menú:</strong> Decide qué comerás cada día</li><li><span class=\"ql-ui\" contenteditable=\"false\"></span><strong>Haz la lista de compras:</strong> Basada en tu plan</li><li><span class=\"ql-ui\" contenteditable=\"false\"></span><strong>Prepara por adelantado:</strong> Cocina en lotes cuando sea posible</li></ol><p>\n                \n                </p><h3>Consejos prácticos:</h3><p>\n                </p><p><br></p><p>\n                </p>",
                "author_id": 1,
                "published_at": "2025-06-18T19:36:33.394895-05:00",
                "last_updated_at": "2025-06-27T11:45:15.256724-05:00",
                "excerpt": "Aprende a planificar tus comidas de manera efectiva para ahorrar tiempo, dinero y mantener una alimentación saludable.",
                "image_url": "https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?w=800&h=400&fit=crop",
                "status": "PUBLISHED",
                "publish_date": None,
                "category": "Nutrición",
                "author_name": "admin",
                "meta_description": "Aprende a planificar tus comidas de manera efectiva para una alimentación más saludable y organizada.",
                "featured": False,
                "allow_comments": True,
                "pin_to_top": False,
                "blog_category_id": 3
        }
]

        # Datos de relación blogpost_tag
        blogpost_tag_data = [
        {
                "blog_post_id": 12,
                "tag_id": 4
        },
        {
                "blog_post_id": 12,
                "tag_id": 2
        },
        {
                "blog_post_id": 12,
                "tag_id": 3
        },
        {
                "blog_post_id": 12,
                "tag_id": 5
        },
        {
                "blog_post_id": 11,
                "tag_id": 4
        },
        {
                "blog_post_id": 11,
                "tag_id": 6
        },
        {
                "blog_post_id": 5,
                "tag_id": 3
        },
        {
                "blog_post_id": 5,
                "tag_id": 16
        },
        {
                "blog_post_id": 6,
                "tag_id": 4
        },
        {
                "blog_post_id": 6,
                "tag_id": 6
        },
        {
                "blog_post_id": 7,
                "tag_id": 9
        },
        {
                "blog_post_id": 7,
                "tag_id": 19
        },
        {
                "blog_post_id": 8,
                "tag_id": 6
        },
        {
                "blog_post_id": 8,
                "tag_id": 20
        },
        {
                "blog_post_id": 9,
                "tag_id": 4
        },
        {
                "blog_post_id": 9,
                "tag_id": 6
        }
]

        # Datos de versión de alembic
        alembic_version_data = [
        {
                "version_num": "2223790249f1"
        }
]

        # Reemplazar 'null' por None en todos los datos antes de insertarlos
        import copy
        def replace_nulls(obj):
            if isinstance(obj, dict):
                return {k: replace_nulls(v) for k, v in obj.items()}
            elif isinstance(obj, list):
                return [replace_nulls(i) for i in obj]
            elif obj == 'null':
                return None
            else:
                return obj
        categorias = replace_nulls(categorias)
        alimentos = replace_nulls(alimentos)
        users_data = replace_nulls(users_data)
        blog_categories_data = replace_nulls(blog_categories_data)
        tags_data = replace_nulls(tags_data)
        blog_posts_data = replace_nulls(blog_posts_data)
        blogpost_tag_data = replace_nulls(blogpost_tag_data)
        alembic_version_data = replace_nulls(alembic_version_data)
        
        # Insertar datos en orden
        print("📝 Insertando categorías...")
        for cat_data in categorias:
            categoria = Categoria(**cat_data)
            db.add(categoria)
        db.commit()
        print(f"✅ {len(categorias)} categorías insertadas")
        
        print("📝 Insertando alimentos...")
        alimentos_verificados = []
        for alimento_data in alimentos:
            # Verificar URL de imagen
            if 'imagen' in alimento_data and alimento_data['imagen']:
                if not verify_image_url(alimento_data['imagen']):
                    print(f"⚠️  URL de imagen no accesible para {alimento_data['nombre']}: {alimento_data['imagen']}")
                    # Usar imagen por defecto si la URL no es accesible
                    alimento_data['imagen'] = "/static/images/default-food.png"
            
            alimento = Alimento(**alimento_data)
            db.add(alimento)
            alimentos_verificados.append(alimento_data)
        db.commit()
        print(f"✅ {len(alimentos_verificados)} alimentos insertados")
        
        print("📝 Insertando usuarios...")
        for user_data in users_data:
            user = User(**user_data)
            db.add(user)
        db.commit()
        print(f"✅ {len(users_data)} usuarios insertados")
        
        print("📝 Insertando categorías del blog...")
        for cat_data in blog_categories_data:
            blog_cat = BlogCategory(**cat_data)
            db.add(blog_cat)
        db.commit()
        print(f"✅ {len(blog_categories_data)} categorías del blog insertadas")
        
        print("📝 Insertando tags...")
        for tag_data in tags_data:
            tag = Tag(**tag_data)
            db.add(tag)
        db.commit()
        print(f"✅ {len(tags_data)} tags insertados")
        
        print("📝 Insertando posts del blog...")
        posts_verificados = []
        for post_data in blog_posts_data:
            # Verificar URL de imagen
            if 'image_url' in post_data and post_data['image_url']:
                if not verify_image_url(post_data['image_url']):
                    print(f"⚠️  URL de imagen no accesible para post '{post_data['title']}': {post_data['image_url']}")
                    # Usar imagen por defecto si la URL no es accesible
                    post_data['image_url'] = "https://images.unsplash.com/photo-1490645935967-10de6ba17061?w=800&h=400&fit=crop"
            
            db_post = BlogPost(**post_data)
            db.add(db_post)
            posts_verificados.append(post_data)
        db.commit()
        print(f"✅ {len(posts_verificados)} posts del blog insertados")
        
        # Insertar relaciones blogpost_tag
        if blogpost_tag_data:
            print("📝 Insertando relaciones blogpost_tag...")
            with engine.connect() as conn:
                for relation_data in blogpost_tag_data:
                    conn.execute(text(
                        "INSERT INTO blogpost_tag (blog_post_id, tag_id) VALUES (:blog_post_id, :tag_id)"
                    ), relation_data)
                conn.commit()
            print(f"✅ {len(blogpost_tag_data)} relaciones blogpost_tag insertadas")
        
        # Insertar versión de alembic
        if alembic_version_data:
            print("📝 Insertando versión de alembic...")
            with engine.connect() as conn:
                for version_data in alembic_version_data:
                    conn.execute(text(
                        "INSERT INTO alembic_version (version_num) VALUES (:version_num)"
                    ), version_data)
                conn.commit()
            print("✅ Versión de alembic insertada")
        
        print("\n🎉 ¡Base de datos inicializada completamente!")
        print("📊 Resumen de datos insertados:")
        print(f"  - categorias: {len(categorias)}")
        print(f"  - alimentos: {len(alimentos_verificados)}")
        print(f"  - users: {len(users_data)}")
        print(f"  - blog_categories: {len(blog_categories_data)}")
        print(f"  - tags: {len(tags_data)}")
        print(f"  - blog_posts: {len(posts_verificados)}")
        if blogpost_tag_data:
            print(f"  - blogpost_tag: {len(blogpost_tag_data)}")
        if alembic_version_data:
            print(f"  - alembic_version: {len(alembic_version_data)}")
        print("\n✅ Verificación de URLs de imágenes completada")
        print("✅ Base de datos limpia y recreada desde cero")
            
    except Exception as e:
        print(f"❌ Error al inicializar la base de datos: {e}")
        db.rollback()
        return False
    finally:
        db.close()
    
    return True

if __name__ == "__main__":
    import sys
    result = init_db()
    if result:
        sys.exit(0)
    else:
        sys.exit(1)
