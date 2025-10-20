"""
Página de inicio de sesión de Streamlit para el Sistema Residencial de Reciclaje.

- Maneja la autenticación (correo electrónico + contraseña)
- Almacena la información del usuario en el estado de sesión
- Redirige al panel correcto según el rol del usuario
"""

import streamlit as st
from sqlalchemy.orm import Session
from database import SessionLocal, init_db
from models import User
from utils import verify_password
from config import PASSWORD_HASH_METHOD

def login_form():
    """
    Muestra el formulario de inicio de sesión y maneja la autenticación.
    En caso de éxito, almacena la información del usuario en el estado de sesión y recarga la app.
    """
    st.title("♻️ Sistema Residencial de Reciclaje - Iniciar Sesión")
    st.write("Por favor, inicia sesión para continuar.")

    email = st.text_input("Correo electrónico")
    password = st.text_input("Contraseña", type="password")
    login_btn = st.button("Iniciar sesión")

    if login_btn:
        with SessionLocal() as session:
            user = session.query(User).filter_by(email=email).first()
            if user and verify_password(password, user.password, PASSWORD_HASH_METHOD):
                st.session_state["user_id"] = user.id
                st.session_state["is_admin"] = user.is_admin
                st.session_state["user_name"] = user.name
                st.success(f"¡Bienvenido/a, {user.name}!")
                st.rerun()
            else:
                st.error("Correo electrónico o contraseña inválidos.")

def route_dashboard():
    """
    Redirige al panel correcto según el rol del usuario.
    Usa el estado de sesión para determinar si el usuario es administrador o usuario regular.
    """
    if "user_id" in st.session_state:
        if st.session_state.get("is_admin"):
            st.switch_page("pages/admin_dashboard.py")
        else:
            st.switch_page("pages/user_dashboard.py")

def main():
    """
    Punto de entrada principal para la página de inicio de sesión.
    Asegura que la base de datos esté inicializada, redirige si ya ha iniciado sesión, de lo contrario muestra el formulario de inicio de sesión.
    """
    init_db()  # Ensure DB is initialized
    route_dashboard()
    login_form()

if __name__ == "__main__":
    main()