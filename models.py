"""
SQLAlchemy models for the Residential Recycling System.

Defines the main entities:
- User: Apartment owner/tenant with balance and login info
- WasteType: Types of recyclable waste and their value per kg
- RecyclingRecord: Weekly recycling activity per user and waste type
- Payment: Payments made by users toward their monthly fee
"""

from sqlalchemy import Column, Integer, String, Float, Boolean, Date, ForeignKey
from sqlalchemy.orm import relationship, declarative_base

Base = declarative_base()

class User(Base):
    """
    Represents an apartment owner or tenant.
    Fields:
        - name: Full name
        - apartment_number: Unique apartment identifier
        - email: Unique email for login
        - password: Plain or hashed password
        - balance: Current recycling credit balance
        - is_admin: True if user is an administrator
    Relationships:
        - recycling_records: All recycling logs for this user
        - payments: All payments made by this user
    """
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    apartment_number = Column(String, nullable=False, unique=True)
    email = Column(String, nullable=False, unique=True)
    password = Column(String, nullable=True)
    balance = Column(Float, default=0.0)
    is_admin = Column(Boolean, default=False)

    recycling_records = relationship("RecyclingRecord", back_populates="user", cascade="all, delete-orphan")
    payments = relationship("Payment", back_populates="user", cascade="all, delete-orphan")

class WasteType(Base):
    """
    Represents a type of recyclable waste.
    Fields:
        - name: Waste type name (e.g., Plastic)
        - value_per_kg: Credit value per kilogram
    Relationships:
        - recycling_records: All recycling logs for this waste type
    """
    __tablename__ = "waste_types"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False, unique=True)
    value_per_kg = Column(Float, nullable=False)

    recycling_records = relationship("RecyclingRecord", back_populates="waste_type", cascade="all, delete-orphan")

class RecyclingRecord(Base):
    """
    Represents a weekly recycling log for a user and waste type.
    Fields:
        - user_id: Reference to User
        - waste_type_id: Reference to WasteType
        - date: Date of recycling
        - weight_kg: Weight in kilograms
        - total_value: Calculated value (weight * value_per_kg)
    Relationships:
        - user: The user who logged this record
        - waste_type: The waste type for this record
    """
    __tablename__ = "recycling_records"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    waste_type_id = Column(Integer, ForeignKey("waste_types.id"), nullable=False)
    date = Column(Date, nullable=False)
    weight_kg = Column(Float, nullable=False)
    total_value = Column(Float, nullable=False)

    user = relationship("User", back_populates="recycling_records")
    waste_type = relationship("WasteType", back_populates="recycling_records")

class Payment(Base):
    """
    Represents a payment made by a user toward their monthly fee.
    Fields:
        - user_id: Reference to User
        - date: Date of payment
        - amount: Amount paid
        - method: Payment method (e.g., 'balance')
        - remaining_balance: User's balance after payment
    Relationships:
        - user: The user who made this payment
    """
    __tablename__ = "payments"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    date = Column(Date, nullable=False)
    amount = Column(Float, nullable=False)
    method = Column(String, nullable=False)
    remaining_balance = Column(Float, nullable=False)

    user = relationship("User", back_populates="payments")
# Registro de cobros masivos mensuales
from sqlalchemy import DateTime

class MassChargeLog(Base):
    """
    Registra cada vez que se realiza un cobro masivo de cuota mensual.
    - date: Fecha y hora de ejecución
    - admin_user_id: ID del usuario administrador que ejecutó el cobro
    """
    __tablename__ = "mass_charge_log"
    id = Column(Integer, primary_key=True)
    date = Column(DateTime, nullable=False)
    admin_user_id = Column(Integer, ForeignKey("users.id"), nullable=False)