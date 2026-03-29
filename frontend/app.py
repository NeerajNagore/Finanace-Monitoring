# import streamlit as st
# from components.navbar import show_navbar

# st.set_page_config(
#     page_title="AI Money Mentor",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )

# # 🔥 ADD THIS
# hide_style = """
# <style>
#     [data-testid="stSidebarNav"] {display: none;}
#     header {visibility: hidden;}
# </style>
# """
# st.markdown(hide_style, unsafe_allow_html=True)

# # Global state init
# if "user_data" not in st.session_state:
#     st.session_state.user_data = {}

# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []

# page = show_navbar()

# pages = {
#     "Dashboard": "dashboard",
#     "Health Score": "health_score",
#     "Portfolio": "portfolio",
#     "Expenses": "expenses",
#     "AI Chat": "ai_chat",
#     "Tax Calculator": "tax_calculator",
#     "FIRE Planner": "fire_planner"
# }

# module = __import__(f"pages.{pages[page]}", fromlist=["show"])
# module.show()

import streamlit as st
import streamlit.components.v1 as components
from components.navbar import show_navbar
import os
import sys
import importlib
# 🔥 ULTIMATE CONFIGURATION
st.set_page_config(
    page_title="AI Money Mentor 🚀",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://github.com/streamlit/streamlit',
        'Report a bug': "mailto:support@aimoneymentor.com",
        'About': "# AI Money Mentor - Your Financial AI Copilot"
    }
)

# 🔥 ENHANCED CUSTOM CSS
custom_css = """
<style>
    /* Hide Streamlit branding */
    [data-testid="stSidebarNav"] {display: none;}
    header {visibility: hidden;}
    
    /* Custom styling */
    .main .block-container {
        padding-top: 1rem;
        padding-bottom: 1rem;
    }
    
    /* Gradient background */
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Custom button styling */
    .stButton > button {
        background: linear-gradient(45deg, #FF6B6B, #4ECDC4);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.5rem 2rem;
        font-weight: bold;
        box-shadow: 0 4px 14px 0 rgba(0,0,0,0.2);
    }
    
    /* Metric cards */
    [data-testid="metric-container"] {
        background: rgba(255,255,255,0.95);
        border-radius: 15px;
        padding: 1rem;
        box-shadow: 0 8px 32px rgba(0,0,0,0.1);
    }
</style>
"""

st.markdown(custom_css, unsafe_allow_html=True)

# 🔥 ADVANCED STATE MANAGEMENT
from utils.api_client import post

# 🔥 ADVANCED STATE MANAGEMENT
def init_session_state():
    """Initialize all session state variables"""
    defaults = {
        "user_data": {
            "id": None,
            "name": "",
            "email": "",
            "net_worth": 0,
            "monthly_income": 0,
            "monthly_expenses": 0
        },
        "chat_history": [],
        "selected_page": "Dashboard",
        "theme": "light",
        "logged_in": False,
        "last_sync": None
    }
    
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value.copy() if isinstance(value, dict) else value

init_session_state()

# 🔥 AUTHENTICATION FLOW
def show_auth():
    """Secure Login and Registration"""
    st.markdown("""
    <div style='text-align: center; padding: 2rem;'>
        <h1 style='color: white; font-size: 3rem;'>🔐 Secure Access</h1>
        <p style='color: white; font-size: 1.2rem;'>Welcome to AI Money Mentor</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        tab1, tab2 = st.tabs(["Login", "Register"])
        
        with tab1:
            st.subheader("Login to your Account")
            log_email = st.text_input("📧 Email", key="log_email")
            log_pass = st.text_input("🔑 Password", type="password", key="log_pass")
            if st.button("Unlock Dashboard", type="primary", use_container_width=True):
                res = post("auth/login", {"email": log_email, "password": log_pass})
                if "error" in res:
                    st.error(f"❌ {res['error']}")
                else:
                    st.session_state.user_data.update(res["user"])
                    st.session_state.logged_in = True
                    st.rerun()

        with tab2:
            st.subheader("Create New Account")
            reg_name = st.text_input("👤 Full Name", key="reg_name")
            reg_email = st.text_input("📧 Email Address", key="reg_email")
            reg_pass = st.text_input("🔑 Create Password", type="password", key="reg_pass")
            
            if st.button("Register & Setup", type="primary", use_container_width=True):
                if len(reg_pass) < 3:
                     st.error("Password too short.")
                else:
                    res = post("auth/register", {"name": reg_name, "email": reg_email, "password": reg_pass})
                    if "error" in res:
                        st.error(f"❌ {res['error']}")
                    else:
                        st.session_state.user_data.update(res["user"])
                        st.session_state.logged_in = True
                        st.success("✅ Account created successfully!")
                        st.rerun()

# 🔥 MAIN APP LOGIC
def main():
    if not st.session_state.logged_in:
        show_auth()
        return
    
    # 🔥 CUSTOM HEADER
    st.markdown("""
    <div style='background: rgba(255,255,255,0.1); 
                backdrop-filter: blur(10px); 
                border-radius: 20px; 
                padding: 1rem; 
                margin-bottom: 2rem;'>
        <h2 style='color: white; text-align: center;'>
            👋 Hello {name}! Your Net Worth: ${net_worth:,.0f}
        </h2>
    </div>
    """.format(**st.session_state.user_data), unsafe_allow_html=True)
    
    # 🔥 ENHANCED NAVIGATION
    page = show_navbar()
    
    # 🔥 PAGE ROUTING WITH ERROR HANDLING
    pages = {
        "Dashboard": "dashboard",
        "Health Score": "health_score", 
        "Portfolio": "portfolio",
        "Expenses": "expenses",
        "AI Chat": "ai_chat",
        "Tax Calculator": "tax_calculator",
        "FIRE Planner": "fire_planner"
    }
    
    if page in pages:
        try:
            # module = __import__(f"pages.{pages[page]}", fromlist=["show"])
            module = importlib.import_module(f"pages.{pages[page]}")
            module.show()
        except ImportError:
            st.error(f"❌ Page '{page}' not found! Create `pages/{pages[page]}.py`")
        except Exception as e:
            st.error(f"❌ Error loading '{page}': {str(e)}")
            st.info("💡 Check that `def show():` exists in the page file")
    else:
        st.error("Invalid page selected")

# 🔥 FOOTER
def show_footer():
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: rgba(255,255,255,0.7);'>
        <p>💰 AI Money Mentor | Built with ❤️ using Streamlit</p>
        <p>📈 Track your wealth journey | 🔥 Achieve FIRE faster</p>
    </div>
    """, unsafe_allow_html=True)

# 🔥 RUN MAIN APP
if __name__ == "__main__":
    main()
    show_footer()
  