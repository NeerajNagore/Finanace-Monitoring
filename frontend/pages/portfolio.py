import streamlit as st
import pandas as pd
import plotly.express as px
import yfinance as yf
from utils.api_client import get, post

def show():
    st.title("💼 Live Market Portfolio")
    
    st.subheader("➕ Add New Asset")
    with st.form("add_asset_form", clear_on_submit=True):
        col1, col2, col3 = st.columns(3)
        with col1:
            name = st.text_input("Asset Ticker (e.g., AAPL, BTC-USD)").upper()
        with col2:
            qty = st.number_input("Quantity Owned 🔢", min_value=0.0001, format="%.4f")
        with col3:
            avg_price = st.number_input("Average Price Paid 💵", min_value=0.0)
            
        submitted = st.form_submit_button("➕ Save Real-Time Asset", type="primary")
        if submitted:
            if not name:
                st.error("Please enter an asset ticker.")
            else:
                # We save quantity natively in the "current" DB field and calculate live current later
                invested = qty * avg_price
                payload = {"name": name, "invested": invested, "current": qty}
                res = post("portfolio/save", payload)
                if "error" not in res:
                    st.success(f"✅ Synced {qty}x {name} to Global Markets")
                else:
                    st.error(f"Error: {res['error']}")
    
    st.markdown("---")
    
    with st.spinner("Ping Global Markets for Live Prices..."):
        res = get("portfolio/saved")
        if isinstance(res, list) and len(res) > 0:
            total_invested = 0.0
            total_current = 0.0
            
            for item in res:
                ticker = item["name"]
                qty = item["current"] # Restored from our DB routing
                invested = item["invested"]
                
                # Ping Yahoo Finance Live
                try:
                    t = yf.Ticker(ticker)
                    data = t.history(period="1d")
                    if not data.empty:
                        live_price = data['Close'].iloc[-1]
                        live_val = float(qty) * float(live_price)
                    else:
                        live_price = 0.0
                        live_val = float(invested)
                except:
                    live_price = 0.0
                    live_val = float(invested)
                
                item["Live Price"] = live_price
                item["Market Value"] = live_val
                item["Qty"] = qty
                item["Invested"] = invested
                item["P&L ($)"] = live_val - invested
                
                total_invested += invested
                total_current += live_val
                
            portfolio_df = pd.DataFrame(res)
            
            # Metrics
            pnl = total_current - total_invested
            roi = (pnl / total_invested * 100) if total_invested > 0 else 0
            
            col1, col2, col3 = st.columns(3)
            with col1: st.metric("📊 Total Live Value", f"${total_current:,.2f}")
            with col2: st.metric("📈 Live Global P&L", f"{'+' if pnl>=0 else ''}${pnl:,.2f}")
            with col3: st.metric("🎯 Total ROI", f"{roi:.2f}%")
            
            # Advanced DataFrame Display
            st.subheader("📈 Real-Time Holdings")
            display_df = portfolio_df[["name", "Qty", "Live Price", "Invested", "Market Value", "P&L ($)"]].copy()
            st.dataframe(display_df.style.format({
                "Live Price": "${:,.2f}",
                "Invested": "${:,.2f}",
                "Market Value": "${:,.2f}",
                "P&L ($)": "${:,.2f}"
            }), use_container_width=True, hide_index=True)
            
            # Advanced Allocation Visualization
            st.subheader("📊 Live Asset Hierarchy")
            # Replace basic pie chart with advanced Treemap mapped to size and performance
            fig = px.treemap(portfolio_df, path=['name'], values='Market Value',
                             color='P&L ($)', color_continuous_scale='RdYlGn',
                             color_continuous_midpoint=0,
                             title="Portfolio Treemap (Sized by Value, Colored by Profit/Loss)")
            fig.update_layout(height=450, margin=dict(t=30, l=10, r=10, b=10))
            st.plotly_chart(fig, use_container_width=True)
        else:
            if isinstance(res, dict) and "error" in res:
                st.warning(f"⚠️ Could not load portfolio: {res['error']}. Is backend running?")
            else:
                st.info("No investments found. Add a ticker (e.g. AAPL) above!")

if __name__ == "__main__":
    show()