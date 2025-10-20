"""
Database setup and initialization for the Residential Recycling System.

- Sets up SQLAlchemy engine and session.
- Initializes the SQLite database and loads sample data on first run.
"""

import os
from datetime import date
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.exc import IntegrityError
from models import Base, User, WasteType

# Path and URL for the SQLite database file
DB_PATH = "recycling_system.db"
DB_URL = f"sqlite:///{DB_PATH}"

# SQLAlchemy engine and session factory
engine = create_engine(DB_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)

def init_db():
    """
    Create tables and load sample data if database is new.

    - Creates all tables defined in models.
    - Loads 3 sample users and 3 waste types on first run.
    - Ensures tables exist if DB file is deleted and recreated.
    """
    if not os.path.exists(DB_PATH):
        Base.metadata.create_all(engine)
        session = SessionLocal()
        try:
            # Sample users (passwords are plain for demo; use hashing in production)
            users = [
                User(name="Alice Smith", apartment_number="101", email="alice@example.com", password="alice123", is_admin=False),
                User(name="Bob Johnson", apartment_number="102", email="bob@example.com", password="bob123", is_admin=False),
                User(name="Admin", apartment_number="A1", email="admin@example.com", password="admin123", is_admin=True),
            ]
            session.add_all(users)

            # Sample waste types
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
            session.add_all(waste_types)

            session.commit()
        except IntegrityError:
            session.rollback()
        finally:
            session.close()
    else:
        # Ensure tables exist (for migrations or manual DB deletion)
        Base.metadata.create_all(engine)