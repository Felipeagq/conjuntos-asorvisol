"""
Panel de administración de Streamlit para el Sistema Residencial de Reciclaje.
Permite al administrador gestionar usuarios, tipos de residuos, tarifas y ver reportes/estadísticas.
"""

import streamlit as st
from sqlalchemy.orm import Session
from database import SessionLocal
from models import User, WasteType, RecyclingRecord, Payment
from crud import (
    get_all_users, create_user, update_user, delete_user,
    get_all_waste_types, create_waste_type, update_waste_type, delete_waste_type,
    get_all_recycling_records, get_all_payments
)
from config import DEFAULT_MONTHLY_FEE
import pandas as pd

def manage_users(session):
    st.subheader("Gestionar Usuarios")
    users = get_all_users(session)
    df = pd.DataFrame([{
        "ID": u.id,
        "Nombre": u.name,
        "Apto": u.apartment_number,
        "Correo": u.email,
        "Saldo": u.balance,
        "Administrador": u.is_admin
    } for u in users])
    st.dataframe(df)

    with st.expander("Agregar Nuevo Usuario"):
        name = st.text_input("Nombre", key="add_user_name")
        apt = st.text_input("Número de Apartamento", key="add_user_apt")
        email = st.text_input("Correo electrónico", key="add_user_email")
        # password = st.text_input("Contraseña", type="password", key="add_user_pwd")
        is_admin = st.checkbox("¿Es Administrador?", key="add_user_admin")
        if st.button("Agregar Usuario"):
            if not (name and apt and email):
                st.error("Todos los campos son obligatorios.")
            elif "@" not in email or "." not in email:
                st.error("Ingresa un correo electrónico válido.")
            # elif len(password) < 4:
            #     st.error("La contraseña debe tener al menos 4 caracteres.")
            else:
                user = create_user(session, name=name, apartment_number=apt, email=email, password="AsorVISol", is_admin=is_admin)
                if user:
                    st.success("Usuario agregado.")
                    st.rerun()
                else:
                    st.error("No se pudo agregar el usuario (correo o apartamento duplicado).")

def manage_waste_types(session):
    st.subheader("Gestionar Tipos de Residuos")
    waste_types = get_all_waste_types(session)
    df = pd.DataFrame([{
        "ID": wt.id,
        "Nombre": wt.name,
        "Valor por kg": wt.value_per_kg
    } for wt in waste_types])
    st.dataframe(df)

    with st.expander("Agregar Nuevo Tipo de Residuo"):
        name = st.text_input("Nombre del Tipo de Residuo", key="add_waste_name")
        value = st.number_input("Valor por kg", min_value=0.01, step=0.01, key="add_waste_value")
        if st.button("Agregar Tipo de Residuo"):
            if not name:
                st.error("El nombre es obligatorio.")
            elif value <= 0:
                st.error("El valor por kg debe ser positivo.")
            else:
                wt = create_waste_type(session, name=name, value_per_kg=value)
                if wt:
                    st.success("Tipo de residuo agregado.")
                    st.rerun()
                else:
                    st.error("No se pudo agregar el tipo de residuo (nombre duplicado).")

def adjust_monthly_fee():
    st.subheader("Ajustar Cuota Mensual")
    if "monthly_fee" not in st.session_state:
        st.session_state["monthly_fee"] = DEFAULT_MONTHLY_FEE
    fee = st.number_input("Cuota Mensual", min_value=0.0, value=st.session_state["monthly_fee"], step=0.5)
    if st.button("Actualizar Cuota"):
        st.session_state["monthly_fee"] = fee
        st.success(f"Cuota mensual actualizada a {fee:.2f} (solo en esta sesión).")

    # ---------------------------------------------------------------------
    # BOTÓN DE COBRO MASIVO - Nueva funcionalidad
    # ---------------------------------------------------------------------
    from sqlalchemy import desc
    from datetime import datetime
    from models import MassChargeLog, User
    from database import SessionLocal

    st.markdown("---")
    st.write("### 💰 Cobro Masivo de Cuota Mensual")

    with SessionLocal() as session:
        last_charge = session.query(MassChargeLog).order_by(desc(MassChargeLog.date)).first()
        last_charge_date = last_charge.date if last_charge else None
        now = datetime.now()
        puede_cobrar = (
            not last_charge_date or
            (now.year != last_charge_date.year or now.month != last_charge_date.month)
        )

        if last_charge_date:
            st.info(f"Último cobro masivo realizado el: {last_charge_date.strftime('%Y-%m-%d %H:%M')}")
        else:
            st.info("Nunca se ha realizado un cobro masivo.")

        if st.button("Cobrar 5000 a todos los apartamentos", disabled=not puede_cobrar):
            admin_id = st.session_state.get("user_id")
            if not admin_id:
                st.error("No se pudo identificar al usuario administrador actual.")
            else:
                # Descontar 5000 a todos los usuarios no administradores
                users = session.query(User).filter_by(is_admin=False).all()
                for u in users:
                    u.balance -= 5000

                # Registrar en MassChargeLog
                new_log = MassChargeLog(date=now, admin_user_id=admin_id)
                session.add(new_log)
                session.commit()
                st.success("✅ Cobro masivo realizado exitosamente.")
        elif not puede_cobrar:
            st.warning("El cobro masivo solo puede realizarse una vez al mes.")

def show_reports(session):
    st.subheader("Reportes y Estadísticas")
    records = get_all_recycling_records(session)
    users = get_all_users(session)
    waste_types = get_all_waste_types(session)

    # Total reciclado por tipo de residuo
    st.write("### Total Reciclado por Tipo de Residuo")
    wt_totals = {}
    for wt in waste_types:
        total = sum(r.weight_kg for r in records if r.waste_type_id == wt.id)
        wt_totals[wt.name] = total
    wt_df = pd.DataFrame.from_dict(wt_totals, orient="index", columns=["Total kg"])
    st.bar_chart(wt_df)
    # Only show pie chart if there is at least one nonzero value
    if (
        not wt_df.empty
        and wt_df["Total kg"].sum() > 0
        and not wt_df["Total kg"].isnull().any()
        and (wt_df["Total kg"] > 0).any()
    ):
        import matplotlib.pyplot as plt
        st.write("Gráfica de Pastel:")
        fig, ax = plt.subplots()
        wt_df.plot.pie(y="Total kg", autopct="%.1f%%", legend=False, ylabel="", ax=ax)
        st.pyplot(fig)
    else:
        st.info("No hay datos de reciclaje disponibles para mostrar la gráfica.")

    # Exportar totales por tipo de residuo
    st.download_button("Exportar Totales por Tipo de Residuo (CSV)", wt_df.to_csv().encode(), "totales_tipo_residuo.csv", "text/csv")

    # Apartamentos que más reciclan
    st.write("### Apartamentos que Más Reciclan")
    user_totals = {}
    for u in users:
        total = sum(r.total_value for r in records if r.user_id == u.id)
        user_totals[f"{u.name} ({u.apartment_number})"] = total
    top_df = pd.DataFrame(sorted(user_totals.items(), key=lambda x: x[1], reverse=True), columns=["User", "Total Credits"])
    st.bar_chart(top_df.set_index("User"))
    st.dataframe(top_df)
    st.download_button("Exportar Mejores Apartamentos (CSV)", top_df.to_csv(index=False).encode(), "mejores_apartamentos.csv", "text/csv")

    # Saldo acumulado por usuario
    st.write("### Saldo Acumulado por Usuario")
    bal_df = pd.DataFrame([{
        "User": f"{u.name} ({u.apartment_number})",
        "Balance": u.balance
    } for u in users])
    st.dataframe(bal_df)
    st.download_button("Exportar Saldos (CSV)", bal_df.to_csv(index=False).encode(), "saldos.csv", "text/csv")

    # Historial de pagos y reciclaje
    st.write("### Historial de Pagos y Reciclaje")
    pay_df = pd.DataFrame([{
        "User": f"{u.name} ({u.apartment_number})",
        "Date": p.date,
        "Amount": p.amount,
        "Method": p.method,
        "Balance After": p.remaining_balance
    } for p in get_all_payments(session) for u in users if u.id == p.user_id])
    st.dataframe(pay_df)
    st.download_button("Exportar Pagos (CSV)", pay_df.to_csv(index=False).encode(), "pagos.csv", "text/csv")

    rec_df = pd.DataFrame([{
        "Usuario": f"{u.name} ({u.apartment_number})",
        "Fecha": r.date,
        "Tipo de Residuo": next((wt.name for wt in waste_types if wt.id == r.waste_type_id), ""),
        "Peso (kg)": r.weight_kg,
        "Valor": r.total_value
    } for r in records for u in users if u.id == r.user_id])
    st.dataframe(rec_df)
    st.download_button("Exportar Registros de Reciclaje (CSV)", rec_df.to_csv(index=False).encode(), "registros_reciclaje.csv", "text/csv")

def main():
    st.title("🛠️ Panel de Administración")
    with SessionLocal() as session:
        manage_users(session)
        st.markdown("---")
        manage_waste_types(session)
        st.markdown("---")
        # Nueva sección: Agregar reciclaje a un apartamento
        st.subheader("Agregar Reciclaje a un Apartamento")
        users = get_all_users(session)
        user_options = [f"{u.name} (Apto {u.apartment_number})" for u in users]
        user_map = {f"{u.name} (Apto {u.apartment_number})": u for u in users}
        selected_user_label = st.selectbox("Selecciona un usuario/apartamento", user_options, key="admin_add_rec_user")
        selected_user = user_map[selected_user_label] if selected_user_label else None

        waste_types = get_all_waste_types(session)
        waste_type_names = [wt.name for wt in waste_types]
        selected_waste_type_name = st.selectbox("Tipo de Residuo", waste_type_names, key="admin_add_rec_waste")
        selected_waste_type = next((wt for wt in waste_types if wt.name == selected_waste_type_name), None)

        weight_kg = st.number_input("Peso (kg)", min_value=0.01, step=0.01, key="admin_add_rec_weight")

        if st.button("Registrar Reciclaje para Apartamento"):
            if not selected_user or not selected_waste_type:
                st.error("Debes seleccionar un usuario y un tipo de residuo.")
            elif weight_kg <= 0:
                st.error("El peso debe ser mayor que cero.")
            else:
                from datetime import date
                today = date.today()
                total_value = round(weight_kg * selected_waste_type.value_per_kg, 2)
                if total_value <= 0:
                    st.error("El valor total debe ser positivo.")
                else:
                    # Crear registro de reciclaje
                    from crud import create_recycling_record
                    record = create_recycling_record(
                        session,
                        user_id=selected_user.id,
                        waste_type_id=selected_waste_type.id,
                        date=today,
                        weight_kg=weight_kg,
                        total_value=total_value
                    )
                    if record:
                        # Actualizar saldo del usuario
                        selected_user.balance += total_value
                        session.commit()
                        st.success(f"¡Reciclaje registrado! +{total_value:.2f} créditos añadidos al saldo de {selected_user.name}.")
                    else:
                        st.error("No se pudo registrar el reciclaje. Por favor, intenta de nuevo.")
        st.markdown("---")
        # Nueva sección: Realizar pago de cuota mensual para un apartamento
        st.subheader("Realizar Pago de Cuota Mensual")
        user_options_pago = [f"{u.name} (Apto {u.apartment_number})" for u in users]
        user_map_pago = {f"{u.name} (Apto {u.apartment_number})": u for u in users}
        selected_user_label_pago = st.selectbox("Selecciona un usuario/apartamento para pago", user_options_pago, key="admin_pay_user")
        selected_user_pago = user_map_pago[selected_user_label_pago] if selected_user_label_pago else None

        if selected_user_pago:
            st.write(f"Saldo actual: {selected_user_pago.balance:.2f}")
            from config import DEFAULT_MONTHLY_FEE
            st.write(f"Cuota mensual: {DEFAULT_MONTHLY_FEE:.2f}")
            max_pago = min(selected_user_pago.balance, DEFAULT_MONTHLY_FEE)
            monto_pago = st.number_input("Monto a pagar desde el saldo", min_value=0.0, max_value=max_pago, step=0.01, key="admin_pay_amount")
            if st.button("Registrar Pago de Cuota"):
                if monto_pago <= 0:
                    st.error("Ingresa un monto válido mayor que cero.")
                elif monto_pago > selected_user_pago.balance:
                    st.error("Saldo insuficiente.")
                elif monto_pago > DEFAULT_MONTHLY_FEE:
                    st.error("No puedes pagar más que la cuota mensual.")
                else:
                    from datetime import date
                    from crud import create_payment
                    selected_user_pago.balance -= monto_pago
                    payment = create_payment(
                        session,
                        user_id=selected_user_pago.id,
                        date=date.today(),
                        amount=monto_pago,
                        method="balance",
                        remaining_balance=selected_user_pago.balance
                    )
                    session.commit()
                    st.success(f"¡Pago de {monto_pago:.2f} realizado con éxito para {selected_user_pago.name}! Saldo restante: {selected_user_pago.balance:.2f}")
        st.markdown("---")
        adjust_monthly_fee()
        st.markdown("---")
        show_reports(session)

        if st.button("Cerrar Sesión"):
            st.session_state.clear()
            st.rerun()

if __name__ == "__main__":
    main()