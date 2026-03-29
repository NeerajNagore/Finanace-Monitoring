import streamlit as st
import pandas as pd
import plotly.express as px
from utils.api_client import get

def show():
    st.title("📊 Financial Command Center")
    st.markdown("---")
    
    # 💰 Income Input
    colA, colB = st.columns([1, 2])
    with colA:
        current_income = st.session_state.user_data.get("monthly_income", 10000.0)
        current_income = float(current_income) if current_income is not None else 10000.0
        
        income = st.number_input(
            "💵 Your Total Monthly Income",
            min_value=0.0,
            value=current_income,
            step=100.0
        )
        st.session_state.user_data["monthly_income"] = income

    with st.spinner("🔄 Fetching your financial data..."):
        
        # 📊 Portfolio Data
        portfolio_res = get("portfolio/saved")
        total_invested = 0.0
        total_current_value = 0.0

        if isinstance(portfolio_res, list) and len(portfolio_res) > 0:
            import yfinance as yf

            for item in portfolio_res:
                ticker = item.get("name", "")
                qty = item.get("current", 0)
                invested = item.get("invested", 0)

                total_invested += invested

                try:
                    t = yf.Ticker(ticker)
                    data = t.history(period="1d")
                    if not data.empty:
                        total_current_value += float(qty) * data['Close'].iloc[-1]
                    else:
                        total_current_value += invested
                except:
                    total_current_value += invested

        global_profit = total_current_value - total_invested
        roi = (global_profit / total_invested * 100) if total_invested > 0 else 0

        # 💸 Expenses Data
        expenses_res = get("expenses/")
        total_expenses = 0.0
        expenses_df = None

        if isinstance(expenses_res, list) and len(expenses_res) > 0:
            expenses_df = pd.DataFrame(expenses_res)

            if "amount" in expenses_df.columns:
                total_expenses = expenses_df["amount"].sum()

            if "category" in expenses_df.columns:
                cat_totals = expenses_df.groupby("category")["amount"].sum().reset_index()

        # 💵 Savings
        savings = income - total_expenses - total_invested

    # 🔥 Metrics
    st.subheader("💡 Global Intelligence Overview")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("🏦 Invested", f"${total_invested:,.2f}")
    c2.metric("📈 Profit", f"{'+' if global_profit>=0 else ''}${global_profit:,.2f}")
    c3.metric("🎯 ROI", f"{roi:.2f}%")
    c4.metric("💸 Expenses", f"${total_expenses:,.2f}")

    st.markdown("---")

    # 📊 CHARTS SECTION
    st.subheader("📊 Financial Visualizations")

    col1, col2 = st.columns(2)

    # 🔵 Portfolio Pie Chart
    with col1:
        st.markdown("### 📊 Portfolio Allocation")

        if isinstance(portfolio_res, list) and len(portfolio_res) > 0:
            df_port = pd.DataFrame(portfolio_res)

            if "name" in df_port.columns and "invested" in df_port.columns:
                fig1 = px.pie(
                    df_port,
                    names="name",
                    values="invested",
                    hole=0.5,
                    title="Investments Distribution"
                )
                fig1.update_traces(textinfo="percent+label")
                st.plotly_chart(fig1, use_container_width=True)
            else:
                st.info("Portfolio data format issue")
        else:
            st.info("No portfolio data available")

    # 🔴 Expense Pie Chart
    with col2:
        st.markdown("### 💸 Expense Breakdown")

        if expenses_df is not None and not expenses_df.empty:
            fig2 = px.pie(
                expenses_df,
                names="category",
                values="amount",
                hole=0.4
            )
            fig2.update_traces(textinfo="percent+label")
            st.plotly_chart(fig2, use_container_width=True)
        else:
            st.info("No expenses data")

    st.markdown("---")

    # 🟡 Combined Financial Pie
    st.markdown("### 🧠 Overall Financial Distribution")

    combined_df = pd.DataFrame({
        "Type": ["Expenses", "Investments", "Savings"],
        "Amount": [
            total_expenses,
            total_invested,
            savings if savings > 0 else 0
        ]
    })

    fig3 = px.pie(
        combined_df,
        names="Type",
        values="Amount",
        hole=0.45,
        color_discrete_sequence=["#FF6B6B", "#4ECDC4", "#FFD93D"]
    )

    fig3.update_traces(textinfo="percent+label")
    fig3.update_layout(height=450)

    st.plotly_chart(fig3, use_container_width=True)

    # ⚠️ Alerts
    if savings < 0:
        st.error("⚠️ You are overspending! Reduce expenses.")
    elif savings > 0:
        st.success(f"💰 You can invest/save: ${savings:,.2f}")