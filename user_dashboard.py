"""
Panel de usuario de Streamlit para el Sistema Residencial de Reciclaje.
Permite a los usuarios registrar reciclaje, ver saldo, realizar pagos y ver historial.
"""

import streamlit as st
from datetime import date
from sqlalchemy.orm import Session
from database import SessionLocal
from models import User, WasteType, RecyclingRecord, Payment
from crud import (
    get_user_by_id, get_all_waste_types, create_recycling_record,
    get_recycling_records_by_user, create_payment, get_payments_by_user, update_user
)
from utils import same_week
from config import DEFAULT_MONTHLY_FEE

def log_recycling(user, session):
    st.subheader("Registrar Actividad de Reciclaje")
    waste_types = get_all_waste_types(session)
    waste_type_names = [wt.name for wt in waste_types]
    waste_type_name = st.selectbox("Tipo de Residuo", waste_type_names)
    weight_kg = st.number_input("Peso (kg)", min_value=0.01, step=0.01)
    today = date.today()

    if st.button("Registrar Reciclaje"):
        waste_type = next((wt for wt in waste_types if wt.name == waste_type_name), None)
        if not waste_type:
            st.error("Tipo de residuo inválido.")
            return
        if weight_kg <= 0:
            st.error("El peso debe ser mayor que cero.")
            return

        # Prevenir registro duplicado para la misma semana y tipo de residuo
        records = get_recycling_records_by_user(session, user.id)
        for rec in records:
            if rec.waste_type_id == waste_type.id and same_week(rec.date, today):
                st.error("Ya has registrado este tipo de residuo para esta semana.")
                return

        total_value = round(weight_kg * waste_type.value_per_kg, 2)
        if total_value <= 0:
            st.error("El valor total debe ser positivo.")
            return

        record = create_recycling_record(
            session,
            user_id=user.id,
            waste_type_id=waste_type.id,
            date=today,
            weight_kg=weight_kg,
            total_value=total_value
        )
        if record:
            # Actualizar saldo del usuario
            user.balance += total_value
            session.commit()
            st.success(f"¡Reciclaje registrado! +{total_value:.2f} créditos añadidos a tu saldo.")
        else:
            st.error("No se pudo registrar el reciclaje. Por favor, intenta de nuevo.")

def make_payment(user, session):
    st.subheader("Pagar Cuota Mensual")
    st.write(f"Cuota mensual: {DEFAULT_MONTHLY_FEE:.2f}")
    st.write(f"Tu saldo actual: {user.balance:.2f}")

    amount = st.number_input("Monto a pagar desde el saldo", min_value=0.0, max_value=user.balance, step=0.01)
    if st.button("Pagar Cuota"):
        if amount <= 0:
            st.error("Ingresa un monto válido mayor que cero.")
            return
        if amount > user.balance:
            st.error("Saldo insuficiente.")
            return
        if amount > DEFAULT_MONTHLY_FEE:
            st.error("No puedes pagar más que la cuota mensual.")
            return
        user.balance -= amount
        payment = create_payment(
            session,
            user_id=user.id,
            date=date.today(),
            amount=amount,
            method="balance",
            remaining_balance=user.balance
        )
        session.commit()
        st.success(f"¡Pago de {amount:.2f} realizado con éxito! Saldo restante: {user.balance:.2f}")

def show_history(user, session):
    st.subheader("Historial de Reciclaje y Pagos")
    records = get_recycling_records_by_user(session, user.id)
    payments = get_payments_by_user(session, user.id)

    st.write("### Registros de Reciclaje")
    if records:
        st.table([{
            "Fecha": r.date,
            "Tipo de Residuo": r.waste_type.name,
            "Peso (kg)": r.weight_kg,
            "Valor": r.total_value
        } for r in records])
    else:
        st.info("No se encontraron registros de reciclaje.")

    st.write("### Pagos")
    if payments:
        st.table([{
            "Fecha": p.date,
            "Monto": p.amount,
            "Método": p.method,
            "Saldo Después": p.remaining_balance
        } for p in payments])
    else:
        st.info("No se encontraron pagos.")

def main():
    st.title("🏠 Panel de Usuario")
    user_id = st.session_state.get("user_id")
    if not user_id:
        st.error("No has iniciado sesión.")
        st.stop()

    with SessionLocal() as session:
        user = get_user_by_id(session, user_id)
        if not user:
            st.error("Usuario no encontrado.")
            st.stop()

        st.write(f"Bienvenido/a, {user.name} (Apto {user.apartment_number})")
        st.write(f"Saldo Actual: **{user.balance:.2f}** créditos")

        log_recycling(user, session)
        st.markdown("---")
        make_payment(user, session)
        st.markdown("---")
        show_history(user, session)

        if st.button("Cerrar Sesión"):
            st.session_state.clear()
            st.rerun()

if __name__ == "__main__":
    main()