"""
CRUD operations for the Residential Recycling System.

Provides create, read, update, and delete functions for:
- User
- WasteType
- RecyclingRecord
- Payment

All functions use SQLAlchemy sessions and handle integrity errors.
"""

from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from models import User, WasteType, RecyclingRecord, Payment

# --- User CRUD ---
def get_user_by_email(session: Session, email: str):
    """Retrieve a user by email."""
    return session.query(User).filter_by(email=email).first()

def get_user_by_id(session: Session, user_id: int):
    """Retrieve a user by ID."""
    return session.query(User).filter_by(id=user_id).first()

def get_all_users(session: Session):
    """Retrieve all users."""
    return session.query(User).all()

def create_user(session: Session, **kwargs):
    """Create a new user. Returns user or None if duplicate."""
    user = User(**kwargs)
    session.add(user)
    try:
        session.commit()
        return user
    except IntegrityError:
        session.rollback()
        return None

def update_user(session: Session, user_id: int, **kwargs):
    """Update user fields by ID."""
    user = get_user_by_id(session, user_id)
    if user:
        for key, value in kwargs.items():
            setattr(user, key, value)
        session.commit()
    return user

def delete_user(session: Session, user_id: int):
    """Delete a user by ID."""
    user = get_user_by_id(session, user_id)
    if user:
        session.delete(user)
        session.commit()
        return True
    return False

# --- WasteType CRUD ---
def get_waste_type_by_id(session: Session, waste_type_id: int):
    """Retrieve a waste type by ID."""
    return session.query(WasteType).filter_by(id=waste_type_id).first()

def get_waste_type_by_name(session: Session, name: str):
    """Retrieve a waste type by name."""
    return session.query(WasteType).filter_by(name=name).first()

def get_all_waste_types(session: Session):
    """Retrieve all waste types."""
    return session.query(WasteType).all()

def create_waste_type(session: Session, **kwargs):
    """Create a new waste type. Returns waste type or None if duplicate."""
    waste_type = WasteType(**kwargs)
    session.add(waste_type)
    try:
        session.commit()
        return waste_type
    except IntegrityError:
        session.rollback()
        return None

def update_waste_type(session: Session, waste_type_id: int, **kwargs):
    """Update waste type fields by ID."""
    waste_type = get_waste_type_by_id(session, waste_type_id)
    if waste_type:
        for key, value in kwargs.items():
            setattr(waste_type, key, value)
        session.commit()
    return waste_type

def delete_waste_type(session: Session, waste_type_id: int):
    """Delete a waste type by ID."""
    waste_type = get_waste_type_by_id(session, waste_type_id)
    if waste_type:
        session.delete(waste_type)
        session.commit()
        return True
    return False

# --- RecyclingRecord CRUD ---
def get_recycling_record_by_id(session: Session, record_id: int):
    """Retrieve a recycling record by ID."""
    return session.query(RecyclingRecord).filter_by(id=record_id).first()

def get_recycling_records_by_user(session: Session, user_id: int):
    """Retrieve all recycling records for a user."""
    return session.query(RecyclingRecord).filter_by(user_id=user_id).all()

def get_all_recycling_records(session: Session):
    """Retrieve all recycling records."""
    return session.query(RecyclingRecord).all()

def create_recycling_record(session: Session, **kwargs):
    """Create a new recycling record. Returns record or None if duplicate."""
    record = RecyclingRecord(**kwargs)
    session.add(record)
    try:
        session.commit()
        return record
    except IntegrityError:
        session.rollback()
        return None

def update_recycling_record(session: Session, record_id: int, **kwargs):
    """Update recycling record fields by ID."""
    record = get_recycling_record_by_id(session, record_id)
    if record:
        for key, value in kwargs.items():
            setattr(record, key, value)
        session.commit()
    return record

def delete_recycling_record(session: Session, record_id: int):
    """Delete a recycling record by ID."""
    record = get_recycling_record_by_id(session, record_id)
    if record:
        session.delete(record)
        session.commit()
        return True
    return False

# --- Payment CRUD ---
def get_payment_by_id(session: Session, payment_id: int):
    """Retrieve a payment by ID."""
    return session.query(Payment).filter_by(id=payment_id).first()

def get_payments_by_user(session: Session, user_id: int):
    """Retrieve all payments for a user."""
    return session.query(Payment).filter_by(user_id=user_id).all()

def get_all_payments(session: Session):
    """Retrieve all payments."""
    return session.query(Payment).all()

def create_payment(session: Session, **kwargs):
    """Create a new payment. Returns payment or None if duplicate."""
    payment = Payment(**kwargs)
    session.add(payment)
    try:
        session.commit()
        return payment
    except IntegrityError:
        session.rollback()
        return None

def update_payment(session: Session, payment_id: int, **kwargs):
    """Update payment fields by ID."""
    payment = get_payment_by_id(session, payment_id)
    if payment:
        for key, value in kwargs.items():
            setattr(payment, key, value)
        session.commit()
    return payment

def delete_payment(session: Session, payment_id: int):
    """Delete a payment by ID."""
    payment = get_payment_by_id(session, payment_id)
    if payment:
        session.delete(payment)
        session.commit()
        return True
    return False