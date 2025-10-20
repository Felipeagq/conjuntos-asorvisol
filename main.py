"""
Main entry point for the Residential Recycling System Streamlit 
Handles routing to login and dashboards.
"""

import streamlit as st
from database import init_db

def main():
    st.set_page_config(page_title="Sistema de reciclaje Asorvisol", page_icon="♻️", layout="centered")
    init_db()

    # If not logged in, show login page
    if "user_id" not in st.session_state:
        from login import main as login_main
        login_main()
    else:
        # Route to dashboard based on role
        if st.session_state.get("is_admin"):
            from admin_dashboard import main as admin_main
            admin_main()
        else:
            from user_dashboard import main as user_main
            user_main()

if __name__ == "__main__":
    main()