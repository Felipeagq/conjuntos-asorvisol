from app.database import SessionLocal, init_db
from app.models import WasteType

# Inicializar la BD si es necesario
init_db()

# Datos iniciales para poblar la tabla waste_types
waste_types = [
    WasteType(name="Pet", value_per_kg=400.0),
    WasteType(name="Pasta", value_per_kg=500.0),
    WasteType(name="Hierro", value_per_kg=350.0),
    WasteType(name="Cobre", value_per_kg=24000.0),
    WasteType(name="Bronce", value_per_kg=13000.0),
    WasteType(name="Aluminio", value_per_kg=4000.0),
    WasteType(name="Silla", value_per_kg=1200.0),
    WasteType(name="Canasta", value_per_kg=900.0),
    WasteType(name="Carton", value_per_kg=200.0),
    WasteType(name="Archivo", value_per_kg=500.0),
    WasteType(name="Bateria moto", value_per_kg=1400.0),
    WasteType(name="Vidrio", value_per_kg=50.0),
    WasteType(name="Portatil", value_per_kg=2500.0),
    WasteType(name="Disco Duro", value_per_kg=1000.0),
    WasteType(name="TV ( unidad )", value_per_kg=1000.0),
    WasteType(name="Monitor ( unidad )", value_per_kg=1000.0),
    WasteType(name="Celular", value_per_kg=10000.0),
    WasteType(name="Aceite de cocina", value_per_kg=1200.0),
    WasteType(name="Tarjetas electronicas", value_per_kg=1200.0),
]

def seed_waste_types():
    session = SessionLocal()
    try:
        for wt in waste_types:
            exists = session.query(WasteType).filter_by(name=wt.name).first()
            if not exists:
                session.add(wt)
        session.commit()
        print("✅ Datos de tipos de residuos poblados correctamente.")
    except Exception as e:
        print("❌ Error al poblar los datos:", e)
        session.rollback()
    finally:
        session.close()

if __name__ == "__main__":
    seed_waste_types()