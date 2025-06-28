from sqlalchemy.orm import sessionmaker
from models import Base, Categoria, Alimento, User, BlogPost
from database import engine, SessionLocal
from auth import get_password_hash
from datetime import datetime, timedelta
from sqlalchemy.sql import text
from sqlalchemy import inspect
import os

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

# Arreglar esquema antes de continuar
fix_database_schema()

# Solo eliminar tablas en desarrollo (no en producción)
if os.getenv('ENVIRONMENT') == 'development':
    print("🗑️  Eliminando tablas existentes (solo en desarrollo)...")
    Base.metadata.drop_all(bind=engine)
    print("✅ Tablas eliminadas")
else:
    print("🔒 Modo producción: no se eliminan tablas existentes")

# Crear la base de datos y las tablas
Base.metadata.create_all(bind=engine)

# Crear una sesión
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
db = SessionLocal()

# Datos de ejemplo para categorías
categorias = [
    {"nombre": "Carnes"},
    {"nombre": "Frutas"},
    {"nombre": "Verduras"},
    {"nombre": "Cereales"},
    {"nombre": "Bebidas"}
]

# Datos de ejemplo para alimentos con imágenes y marcas
alimentos = [
    {
        "nombre": "Leche Deslactosada",
        "marca": "Santa Clara",
        "porcion": "100 ml",
        "calorias": 50.0,
        "proteinas": 3.3,
        "carbohidratos": 4.8,
        "grasas": 1.5,
        "fibra": None,
        "imagen": "/static/images/cropped_image_1.png",
        "categoria_id": None
    },
    {
        "nombre": "Leche Deslactosada Light",
        "marca": "Santa Clara",
        "porcion": "100 ml",
        "calorias": 36.0,
        "proteinas": 3.4,
        "carbohidratos": 4.9,
        "grasas": 0.1,
        "fibra": None,
        "imagen": "/static/images/cropped_image_2.png",
        "categoria_id": None
    },
    {
        "nombre": "Leche con Proteína sabor Vainilla",
        "marca": "LALA",
        "porcion": "100 ml",
        "calorias": 71.0,
        "proteinas": 15.0,
        "carbohidratos": 5.0,
        "grasas": 1.0,
        "fibra": None,
        "imagen": "/static/images/cropped_image_3.png",
        "categoria_id": None
    },
    {
        "nombre": "Leche Entera Orgánica",
        "marca": "LALA",
        "porcion": "100 ml",
        "calorias": 58.0,
        "proteinas": 3.2,
        "carbohidratos": 4.7,
        "grasas": 3.0,
        "fibra": None,
        "imagen": "/static/images/cropped_image_4.png",
        "categoria_id": None
    },
    {
        "nombre": "Leche Semidescremada",
        "marca": "LALA",
        "porcion": "100 ml",
        "calorias": 46.0,
        "proteinas": 3.3,
        "carbohidratos": 4.8,
        "grasas": 1.5,
        "fibra": None,
        "imagen": "/static/images/cropped_image_5.png",
        "categoria_id": None
    },
    {
        "nombre": "Leche Fresca Deslactosada",
        "marca": "LALA",
        "porcion": "100 ml",
        "calorias": 42.0,
        "proteinas": 3.2,
        "carbohidratos": 4.8,
        "grasas": 1.2,
        "fibra": None,
        "imagen": "/static/images/cropped_image_6.png",
        "categoria_id": None
    },
    {
        "nombre": "Arroz Integral",
        "marca": "Costeño",
        "porcion": "750 g",
        "calorias": 1500.0,
        "proteinas": 0.0,
        "carbohidratos": 0.0,
        "grasas": 0.0,
        "fibra": None,
        "imagen": "https://plazavea.vteximg.com.br/arquivos/ids/27595661-450-450/912752.jpg?v=638319169622030000",
        "categoria_id": 5
    }
]

# Datos de usuarios
users_data = [
    {
        "username": "admin",
        "password": "$2b$12$nlVIYHFtPmIN/Gx8lOa9DOpvQMrOGEIVIcSl6K9WSY57fdYPyof5y",
        "role": "ADMIN",
        "is_first_login": False,
        "created_at": "2025-06-15T19:11:03.242329-05:00",
        "expires_at": "2026-06-15T19:11:03.242353-05:00",
        "is_active": True
    },
    {
        "username": "ngimenez",
        "password": "$2b$12$h8MHlLEGS39/uRlD0fwU/u4ZC.UrYOW806U2oeDhlYyKV2FuwH8pm",
        "role": "PACIENTE",
        "is_first_login": False,
        "created_at": "2025-06-15T14:39:09.502640-05:00",
        "expires_at": "2025-07-15T19:39:09.729436-05:00",
        "is_active": True
    },
    {
        "username": "mmujica",
        "password": "$2b$12$E95dAOHt3Yj9mOC9URsSI.UExYH2sfYxsNofVINdr.j0V5L/G/Pum",
        "role": "PACIENTE",
        "is_first_login": False,
        "created_at": "2025-06-15T15:02:40.187235-05:00",
        "expires_at": "2025-07-15T20:02:40.426672-05:00",
        "is_active": True
    },
    {
        "username": "pperez",
        "password": "$2b$12$TZe3BU6xX1f5vzJrc.vsE.PlglZktdM7AFFcla2KB/rY7L4usnk62",
        "role": "PACIENTE",
        "is_first_login": False,
        "created_at": "2025-06-15T15:05:04.414916-05:00",
        "expires_at": "2025-07-15T20:05:04.643309-05:00",
        "is_active": True
    },
    {
        "username": "Gandres",
        "password": "$2b$12$c/QwMU8UMMrtVexIUJO/ueOW.a4QROojdGd6D88SAep/4LwptJVt.",
        "role": "PACIENTE",
        "is_first_login": False,
        "created_at": "2025-06-15T21:26:34.095436-05:00",
        "expires_at": "2025-07-16T02:26:34.354436-05:00",
        "is_active": True
    }
]

# Datos de posts del blog
blog_posts_data = [
    {
        "title": "Beneficios de una dieta equilibrada",
        "content": "<p>\\n                </p><h2>¿Qué es una dieta equilibrada?</h2><p>\\n                </p><p>Una dieta equilibrada es aquella que proporciona todos los nutrientes necesarios en las cantidades adecuadas para mantener una buena salud. Esto incluye carbohidratos, proteínas, grasas, vitaminas, minerales y agua.</p><p>\\n                \\n                </p><h3>Beneficios principales:</h3><p>\\n                </p><p><br></p><p>\\n                \\n                </p><h3>Consejos prácticos:</h3><p>\\n                </p><p>Incluye en tu dieta diaria:</p><p>\\n                </p><p><br></p><p>\\n                </p>",
        "image_url": "https://images.unsplash.com/photo-1490645935967-10de6ba17061?w=800&h=400&fit=crop",
        "status": "PUBLISHED",
        "published_at": "2025-06-26T19:36:33.394278-05:00",
        "last_updated_at": "2025-06-27T11:43:59.633260-05:00",
        "author_id": 1
    },
    {
        "title": "Mitos y realidades sobre los carbohidratos",
        "content": "<p>\\n                </p><h2>Los carbohidratos no son el enemigo</h2><p>\\n                </p><p>Durante años, los carbohidratos han sido demonizados en las dietas populares. Sin embargo, son una parte esencial de una alimentación saludable.</p><p>\\n                \\n                </p><h3>Mitos comunes:</h3><p>\\n                </p><p><br></p><p>\\n                \\n                </p><h3>Tipos de carbohidratos:</h3><p>\\n                </p><p><strong>Carbohidratos simples:</strong> Azúcares refinados, dulces, bebidas azucaradas</p><p>\\n                </p><p><strong>Carbohidratos complejos:</strong> Granos enteros, legumbres, frutas, verduras</p><p>\\n                \\n                </p><h3>Recomendaciones:</h3><p>\\n                </p><p><br></p><p>\\n                </p>",
        "image_url": "https://images.unsplash.com/photo-1519996529931-28324d5a630e?w=800&h=400&fit=crop",
        "status": "PUBLISHED",
        "published_at": "2025-06-24T19:36:33.394570-05:00",
        "last_updated_at": "2025-06-27T11:44:12.954235-05:00",
        "author_id": 1
    },
    {
        "title": "La importancia de la hidratación",
        "content": "<p>\\n                </p><h2>El agua es vida</h2><p>\\n                </p><p>El agua representa aproximadamente el 60% de nuestro cuerpo y es esencial para prácticamente todas las funciones corporales.</p><p>\\n                \\n                </p><h3>Funciones del agua en el cuerpo:</h3><p>\\n                </p><p><br></p><p>\\n                \\n                </p><h3>Señales de deshidratación:</h3><p>\\n                </p><p><br></p><p>\\n                \\n                </p><h3>¿Cuánta agua necesitas?</h3><p>\\n                </p><p>La recomendación general es de 8 vasos al día, pero esto puede variar según:</p><p>\\n                </p><p><br></p><p>\\n                \\n                </p><h3>Consejos para mantenerse hidratado:</h3><p>\\n                </p><p><br></p><p>\\n                </p>",
        "image_url": "https://images.unsplash.com/photo-1559827260-dc66d52bef19?w=800&h=400&fit=crop",
        "status": "PUBLISHED",
        "published_at": "2025-06-22T19:36:33.394718-05:00",
        "last_updated_at": "2025-06-27T11:44:44.018427-05:00",
        "author_id": 1
    },
    {
        "title": "Superalimentos: ¿Realidad o marketing?",
        "content": "<p>\\n                </p><h2>¿Qué son los superalimentos?</h2><p>\\n                </p><p>El término 'superalimento' no tiene una definición científica oficial, pero generalmente se refiere a alimentos con alta densidad nutricional y beneficios para la salud.</p><p>\\n                \\n                </p><h3>Superalimentos respaldados por la ciencia:</h3><p>\\n                </p><p><br></p><p>\\n                \\n                </p><h3>Realidad vs Marketing:</h3><p>\\n                </p><p><strong>Realidad:</strong> Algunos alimentos tienen propiedades nutricionales excepcionales</p><p>\\n                </p><p><strong>Marketing:</strong> El término se usa a menudo para vender productos caros</p><p>\\n                \\n                </p><h3>Consejos para elegir:</h3><p>\\n                </p><p><br></p><p>\\n                </p>",
        "image_url": "https://images.unsplash.com/photo-1540420773420-3366772f4999?w=800&h=400&fit=crop",
        "status": "PUBLISHED",
        "published_at": "2025-06-20T19:36:33.394818-05:00",
        "last_updated_at": "2025-06-27T11:45:05.368847-05:00",
        "author_id": 1
    },
    {
        "title": "Planificación de comidas para principiantes",
        "content": "<p>\n                </p><h2>¿Por qué planificar las comidas?</h2><p>\n                </p><p>La planificación de comidas puede transformar tu relación con la alimentación, ayudándote a tomar mejores decisiones y ahorrar recursos.</p><p>\n                \n                </p><h3>Beneficios de la planificación:</h3><p>\n                </p><p><br></p><p>\n                \n                </p><h3>Pasos para planificar:</h3><p>\n                </p><ol><li><span class=\"ql-ui\" contenteditable=\"false\"></span><strong>Evalúa tu semana:</strong> Considera tu horario y actividades</li><li><span class=\"ql-ui\" contenteditable=\"false\"></span><strong>Planifica el menú:</strong> Decide qué comerás cada día</li><li><span class=\"ql-ui\" contenteditable=\"false\"></span><strong>Haz la lista de compras:</strong> Basada en tu plan</li><li><span class=\"ql-ui\" contenteditable=\"false\"></span><strong>Prepara por adelantado:</strong> Cocina en lotes cuando sea posible</li></ol><p>\n                \n                </p><h3>Consejos prácticos:</h3><p>\n                </p><p><br></p><p>\n                </p>",
        "image_url": "https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?w=800&h=400&fit=crop",
        "status": "PUBLISHED",
        "published_at": "2025-06-18T19:36:33.394895-05:00",
        "last_updated_at": "2025-06-27T11:45:15.256724-05:00",
        "author_id": 1
    },
    {
        "title": "Nutrición con propósito: construyendo salud desde el vientre hasta la infancia",
        "content": "<h4><strong>Por qué los primeros 1,000 días importan tanto</strong></h4><p>Desde el momento en que una nueva vida se gesta en el vientre, comienza una etapa crucial: los <strong>primeros 1,000 días</strong>, que comprenden el embarazo, la lactancia y los primeros dos años de vida del niño. Este período es una ventana única de oportunidad en la que la nutrición tiene un impacto directo en el desarrollo cerebral, la formación del sistema inmunológico y la prevención de enfermedades crónicas como la obesidad, la diabetes y las alergias.</p><p>Estudios recientes han demostrado que <strong>una alimentación deficiente durante esta etapa puede tener efectos irreversibles</strong> en la salud futura. Pero también nos muestran el lado positivo: una nutrición adecuada puede ser una verdadera inversión en salud a largo plazo.</p><h4><strong>Nutrición en el embarazo: alimentar dos cuerpos, pero también dos futuros</strong></h4><p>Durante el embarazo, las necesidades nutricionales de la madre cambian significativamente. No se trata de "comer por dos", sino de <strong>comer con conciencia por dos</strong>. Nutrientes clave como <strong>ácido fólico, hierro, calcio, yodo y omega-3</strong> son esenciales para el desarrollo adecuado del feto y para mantener la energía y bienestar de la madre.</p><p>Además, hay una creciente evidencia de que lo que una madre come puede influir en la expresión genética del bebé, un fenómeno conocido como <strong>epigenética nutricional</strong>. Es decir, la dieta materna puede activar o desactivar ciertos genes relacionados con enfermedades futuras.</p><h4><strong>Los primeros alimentos del bebé: más que papillas</strong></h4><p>La introducción de alimentos sólidos (entre los 6 y 12 meses) es mucho más que un cambio de textura o sabor. Es una etapa crítica para:</p><ol><li data-list=\"bullet\"><span class=\"ql-ui\" contenteditable=\"false\"></span>Prevenir deficiencias nutricionales, como hierro y zinc.</li><li data-list=\"bullet\"><span class=\"ql-ui\" contenteditable=\"false\"></span>Estimular el desarrollo neuromotor a través del acto de masticar.</li><li data-list=\"bullet\"><span class=\"ql-ui\" contenteditable=\"false\"></span>Formar preferencias alimentarias saludables que se mantendrán toda la vida.</li></ol><p>Incluir alimentos reales, variados y nutritivos desde el inicio —como frutas, vegetales, legumbres, pescados grasos y cereales integrales— es una de las mejores estrategias preventivas.</p><h4><strong>Niños selectivos o mal comedores: ¿es normal o hay que intervenir?</strong></h4><p>Es normal que los niños tengan etapas de menor apetito o rechacen ciertos alimentos, pero <strong>no debemos normalizar una dieta pobre en calidad</strong> solo porque "ya comerá después". El entorno familiar, la exposición constante a nuevos alimentos y un enfoque sin presiones son claves para desarrollar una relación sana con la comida.</p><p>Como nutricionista clínica, recomiendo evitar frases como "si no comes, no hay postre" y en su lugar crear rutinas, servir porciones pequeñas y comer en familia sin pantallas.</p><h4><strong>Cuidar su nutrición es cuidar su presente... y su futuro</strong></h4><p>Una buena nutrición no se trata de perfección, sino de equilibrio y consistencia. Comer saludable no tiene que ser costoso ni complicado. Se trata de entender que <strong>cada decisión alimentaria construye un cuerpo, una mente y un futuro</strong>.</p>",
        "image_url": "http://localhost:8001/static/images/uploads/88f2f6ec-aa05-48bc-9e05-a9360dfcd12e.png",
        "status": "PUBLISHED",
        "published_at": "2025-06-26T19:54:19.006537-05:00",
        "last_updated_at": "2025-06-27T11:43:42.617821-05:00",
        "author_id": 1
    },
    {
        "title": "Antojos en el embarazo: ¿capricho, necesidad o señal del cuerpo?",
        "content": "<h3><strong>¿Qué son realmente los antojos?</strong></h3><p>Los antojos durante el embarazo son <strong>deseos intensos y específicos de ciertos alimentos</strong>, que pueden surgir en cualquier momento y, a veces, ser difíciles de resistir. No es raro que una embarazada quiera a medianoche helado, mango con sal, o incluso ¡algo que nunca le había gustado antes!</p><p><br></p><h3><strong>¿Capricho o necesidad?</strong></h3><p>Aunque muchas veces se dice que los antojos son simplemente emocionales o culturales, en algunos casos pueden tener una base fisiológica. Por ejemplo:</p><ol><li data-list=\"bullet\"><span class=\"ql-ui\" contenteditable=\"false\"></span><strong>Deseo por hielo o tierra (pica):</strong> puede estar asociado a deficiencia de hierro.</li><li data-list=\"bullet\"><span class=\"ql-ui\" contenteditable=\"false\"></span><strong>Ansias por dulces:</strong> pueden relacionarse con cambios en los niveles de glucosa o estados de ansiedad.</li><li data-list=\"bullet\"><span class=\"ql-ui\" contenteditable=\"false\"></span><strong>Craving por alimentos ácidos o salados:</strong> puede ser el cuerpo tratando de equilibrar electrolitos o presión arterial.</li></ol><p>Pero atención: <strong>no todos los antojos significan una carencia</strong>. A veces son simplemente parte de la montaña rusa hormonal del embarazo.</p><p><br></p><h3><strong>¿Debo ceder siempre a los antojos?</strong></h3><p>No necesariamente. El objetivo es <strong>escuchar al cuerpo con conciencia</strong>, y distinguir entre:</p><ol><li data-list=\"bullet\"><span class=\"ql-ui\" contenteditable=\"false\"></span>Un antojo que puede ser una señal (por ejemplo, querer carne roja cuando hay déficit de hierro).</li><li data-list=\"bullet\"><span class=\"ql-ui\" contenteditable=\"false\"></span>Un antojo constante de alimentos ultraprocesados, que puede ser más emocional que físico.</li></ol><p>Como regla general:</p><p> ✅ Responde con alimentos reales siempre que puedas.</p><p> ✅ Evita la culpa: comer una dona de vez en cuando no define tu salud.</p><p> ✅ Busca alternativas nutritivas que satisfagan ese deseo (por ejemplo, chocolate negro con fruta si deseas dulce).</p><p> ✅ Hidrátate bien y duerme: a veces confundimos cansancio o sed con hambre.</p><p><br></p><h3><strong>Cuando los antojos se vuelven una alerta</strong></h3><p>Si los antojos son por sustancias no alimenticias (tierra, tiza, jabón) o si interfieren con una alimentación saludable, es importante consultar con un profesional. En algunos casos puede haber <strong>deficiencias nutricionales reales</strong> que requieren suplementación.</p><h3><strong>En resumen...</strong></h3><p>Los antojos son parte del embarazo, pero no tienen por qué controlarte. Puedes escucharlos, interpretarlos y decidir cómo responderles, siempre desde el equilibrio y sin culpa. Alimentarte bien también es un acto de amor hacia ti y hacia el bebé que estás formando.</p>",
        "image_url": "http://localhost:8001/static/images/uploads/34d9297e-f45f-4fd3-bbe7-e68f82b339ae.png",
        "status": "PUBLISHED",
        "published_at": "2025-06-27T09:28:59.107196-05:00",
        "last_updated_at": "2025-06-27T11:43:21.702250-05:00",
        "author_id": 1
    }
]

def init_db():
    try:
        # Verificar conexión a la base de datos
        print("🔍 Verificando conexión a la base de datos...")
        db.execute(text("SELECT 1"))
        print("✅ Conexión a la base de datos establecida")
        
        # Insertar categorías
        for categoria_data in categorias:
            categoria = Categoria(**categoria_data)
            db.add(categoria)
        db.commit()
        print("✅ Categorías insertadas exitosamente")

        # Insertar alimentos
        for alimento_data in alimentos:
            alimento = Alimento(**alimento_data)
            db.add(alimento)
        db.commit()
        print("✅ Alimentos insertados exitosamente")

        # Insertar usuarios
        for user_data in users_data:
            # Convertir fechas de string a datetime
            if user_data.get("created_at"):
                user_data["created_at"] = datetime.fromisoformat(user_data["created_at"])
            if user_data.get("expires_at"):
                user_data["expires_at"] = datetime.fromisoformat(user_data["expires_at"])
            
            user = User(**user_data)
            db.add(user)
        db.commit()
        print("✅ Usuarios insertados exitosamente")

        # Insertar Blog Posts
        for post_data in blog_posts_data:
            # Convertir fechas de string a datetime
            if post_data.get("published_at"):
                post_data["published_at"] = datetime.fromisoformat(post_data["published_at"])
            if post_data.get("last_updated_at"):
                post_data["last_updated_at"] = datetime.fromisoformat(post_data["last_updated_at"])
            
            db_post = BlogPost(**post_data)
            db.add(db_post)
        db.commit()
        print("✅ Posts del blog insertados exitosamente")
            
    except Exception as e:
        print(f"❌ Error al inicializar la base de datos: {e}")
        print("🔄 Continuando sin inicializar datos...")
        db.rollback()
        return False
    finally:
        db.close()
    
    return True

if __name__ == "__main__":
    init_db()
