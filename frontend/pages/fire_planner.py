import streamlit as st

def show():
    st.title("🔥 FIRE Calculator")
    
    col1, col2 = st.columns(2)
    with col1:
        savings = st.number_input("💰 Current Savings", value=245680)
        expenses = st.number_input("💸 Annual Expenses", value=57840)
    with col2:
        withdrawal = st.slider("Safe Withdrawal %", 2.0, 5.0, 4.0)
        returns = st.slider("Expected Returns %", 5.0, 12.0, 7.0)
    
    if st.button("🎯 Calculate FIRE Date"):
        fire_number = expenses / (withdrawal / 100)
        years_needed = (fire_number - savings) / (expenses * 0.20)
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("🎯 FIRE Number", f"${fire_number:,.0f}")
            st.metric("⏰ Years to FIRE", f"{years_needed:.1f} years")
        with col2:
            st.balloons()
            st.success("🚀 You're on FIRE track!")

if __name__ == "__main__":
    show()