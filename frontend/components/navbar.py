# import streamlit as st

# def show_navbar():
#     # Sidebar styling
#     st.sidebar.markdown("""
#         <style>
#             .sidebar-title {
#                 font-size: 22px;
#                 font-weight: bold;
#                 margin-bottom: 10px;
#             }
#             .user-box {
#                 background-color: #f0f2f6;
#                 padding: 10px;
#                 border-radius: 10px;
#                 margin-bottom: 15px;
#             }
#         </style>
#     """, unsafe_allow_html=True)

#     # App Title
#     st.sidebar.markdown('<div class="sidebar-title">💰 AI Money Mentor</div>', unsafe_allow_html=True)

#     # User Section (future login ke liye ready)
#     with st.sidebar.container():
#         st.markdown('<div class="user-box">', unsafe_allow_html=True)

#         st.write("👤 **Guest User**")

#         if "health_score" in st.session_state.get("user_data", {}):
#             st.write(f"📊 Score: {st.session_state.user_data['health_score']}")

#         st.markdown('</div>', unsafe_allow_html=True)

#     # Navigation Menu
#     menu = {
#         "📊 Dashboard": "Dashboard",
#         "❤️ Health Score": "Health Score",
#         "📈 Portfolio": "Portfolio",
#         "💸 Expenses": "Expenses",
#         "🤖 AI Chat": "AI Chat",
#         "💰 Tax Calculator": "Tax Calculator",
#         "🔥 FIRE Planner": "FIRE Planner"
#     }

#     choice = st.sidebar.radio("Navigation", list(menu.keys()))

#     selected_page = menu[choice]

#     # Divider
#     st.sidebar.markdown("---")

#     # Footer / Logout placeholder
#     if st.sidebar.button("🚪 Logout"):
#         st.session_state.clear()
#         st.sidebar.success("Logged out successfully")

#     return selected_page
import streamlit as st

def show_navbar():
    """Returns the current page name based on sidebar selection"""
    # 🔥 FIX: Use st.session_state to persist page selection
    if "selected_page" not in st.session_state:
        st.session_state.selected_page = "Dashboard"
    
    st.sidebar.title("💰 AI Money Mentor")
    
    pages = {
        "Dashboard": "dashboard",
        "Health Score": "health_score", 
        "Portfolio": "portfolio",
        "Expenses": "expenses",
        "AI Chat": "ai_chat",
        "Tax Calculator": "tax_calculator",
        "FIRE Planner": "fire_planner"
    }
    
    # 🔥 FIX: Use radio buttons + session_state for persistence
    selected_page_name = st.sidebar.radio(
        "Navigate", 
        list(pages.keys()),
        index=list(pages.keys()).index(st.session_state.selected_page),
        key="page_selector",
        label_visibility="collapsed"
    )
    
    # 🔥 FIX: Update session_state
    st.session_state.selected_page = selected_page_name
    
    return selected_page_name