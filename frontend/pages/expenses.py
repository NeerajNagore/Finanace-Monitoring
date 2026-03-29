import streamlit as st
import pandas as pd
from utils.api_client import get, post

def show():
    st.title("💸 Expense Tracker")
    
    # 🔥 Add Expense Form
    st.subheader("➕ Log New Expense")
    
    with st.form("add_expense_form", clear_on_submit=True):
        col1, col2, col3 = st.columns(3)
        with col1:
            category = st.selectbox("Category", 
                ["🍕 Food", "🏠 Rent", "🚗 Transport", "🎬 Entertainment", 
                 "🛍️ Shopping", "⚡ Utilities"])
        with col2:
            amount = st.number_input("Amount 💵", min_value=0.01, value=25.50)
        with col3:
            description = st.text_input("Notes (Optional)")
            
        submitted = st.form_submit_button("➕ Add Expense", type="primary")
        if submitted:
            payload = {
                "category": category,
                "amount": amount,
                "description": description
            }
            res = post("expenses/", payload)
            if "error" not in res:
                st.success(f"✅ Added ${amount} ({category})")
                st.balloons()
            else:
                st.error(f"Error: {res['error']}")
    
    # Recent Expenses
    st.subheader("📋 Recent Activity")
    with st.spinner("Loading expenses..."):
        res = get("expenses/")
        if isinstance(res, list):
            if len(res) > 0:
                expenses_df = pd.DataFrame(res)
                # Format visually
                expenses_df = expenses_df[["date", "category", "amount", "description"]]
                st.dataframe(expenses_df, use_container_width=True, hide_index=True)
            else:
                st.info("No expenses logged yet. Add your first one above!")
        else:
            st.warning(f"⚠️ Could not load expenses: {res.get('error', 'Unknown Error')}. Is the backend running?")

if __name__ == "__main__":
    show()