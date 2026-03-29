import streamlit as st
import plotly.graph_objects as go

def show():
    st.title("🏥 Financial Health Score")
    
    # 🔥 Calculate real score from user data
    net_worth = st.session_state.user_data.get("net_worth", 0)
    income = st.session_state.user_data.get("monthly_income", 0)
    
    savings_rate = ((income - 4820) / income * 100) if income > 0 else 0
    health_score = min(95, 50 + savings_rate * 0.8 + (net_worth/10000)*0.1)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=health_score,
            domain={'x': [0, 1], 'y': [0, 1]},
            title={'text': "Financial Health"},
            gauge={'bar': {'color': "green"}}))
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.metric("Score", f"{health_score:.0f}/100")
        st.success("🟢 Excellent Health!")
    
    # Breakdown
    st.subheader("📋 Score Components")
    col1, col2 = st.columns(2)
    with col1: st.metric("💰 Net Worth", f"{min(95, net_worth/5000):.0f}%")
    with col2: st.metric("📈 Savings Rate", f"{min(95, savings_rate):.0f}%")

if __name__ == "__main__":
    show()