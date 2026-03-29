import streamlit as st
import pandas as pd
import plotly.express as px
from utils.api_client import post

def show():
    st.title("🧮 Smart Tax Calculator")
    st.markdown("---")
    
    # === PART 1: SMART TAX CALCULATOR ===
    st.subheader("📊 Tax Computation Engine")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("### Enter Your Details")
        income = st.number_input("💵 Annual Income", value=125000, step=5000)
        
        status = st.selectbox("👥 Filing Status", ["Single", "Married"])
        deduction = st.selectbox("📋 Deduction Type", ["Standard", "Itemized"])
        
        calculate_btn = st.button("🧮 Calculate Taxes", type="primary", use_container_width=True)
    
    with col2:
        if calculate_btn or income > 0:
            # Live integration with your backend tax engine
            res = post("tax", {"income": income})
            
            if "error" in res:
                st.error(f"⚠️ Backend Error: {res['error']}")
            else:
                tax_paid = res.get("tax", 0)
                take_home = income - tax_paid
                effective_rate = (tax_paid / income * 100) if income > 0 else 0
                
                m1, m2, m3 = st.columns(3)
                m1.metric("Take Home Pay", f"${take_home:,.0f}")
                m2.metric("Total Tax Paid", f"${tax_paid:,.0f}")
                m3.metric("Effective Rate", f"{effective_rate:.1f}%")
                
                # Interactive Chart
                tax_data = pd.DataFrame({
                    "Category": ["Take Home", "Tax Paid"],
                    "Amount": [take_home, tax_paid]
                })
                
                fig = px.pie(tax_data, names="Category", values="Amount", hole=0.6,
                             color_discrete_sequence=["#4ECDC4", "#FF6B6B"])
                fig.update_layout(margin=dict(t=0, b=0, l=0, r=0), height=300)
                st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # === PART 2: NORMAL CALCULATOR ===
    st.subheader("🔢 Normal Calculator")
    st.markdown("Quick math engine for your standard calculations.")
    
    if "calc_display" not in st.session_state:
        st.session_state.calc_display = ""
        
    def add_to_calc(char):
        if st.session_state.calc_display == "Error":
            st.session_state.calc_display = ""
        st.session_state.calc_display += str(char)
        
    def clear_calc():
        st.session_state.calc_display = ""
        
    def eval_calc():
        try:
            # We strictly limit the keyboard to safe arithmetic chars
            result = str(eval(st.session_state.calc_display))
            st.session_state.calc_display = result
        except BaseException:
            st.session_state.calc_display = "Error"
            
    # Display Screen with Custom CSS to make it look like a screen
    st.markdown(f"""
        <div style="background-color: #f0f2f6; padding: 20px; border-radius: 10px; text-align: right; 
                    font-size: 24px; font-family: 'Courier New', Courier, monospace; margin-bottom: 20px; 
                    border: 2px solid #e0e0e0; min-height: 70px; color: black; font-weight: bold;">
            {st.session_state.calc_display if st.session_state.calc_display else "0"}
        </div>
    """, unsafe_allow_html=True)
    
    # 4x4 Grid
    rc1, rc2, rc3, rc4 = st.columns(4)
    with rc1: st.button("7", on_click=add_to_calc, args=("7",), use_container_width=True)
    with rc2: st.button("8", on_click=add_to_calc, args=("8",), use_container_width=True)
    with rc3: st.button("9", on_click=add_to_calc, args=("9",), use_container_width=True)
    with rc4: st.button("/", on_click=add_to_calc, args=("/",), type="primary", use_container_width=True)
    
    r2c1, r2c2, r2c3, r2c4 = st.columns(4)
    with r2c1: st.button("4", on_click=add_to_calc, args=("4",), use_container_width=True)
    with r2c2: st.button("5", on_click=add_to_calc, args=("5",), use_container_width=True)
    with r2c3: st.button("6", on_click=add_to_calc, args=("6",), use_container_width=True)
    with r2c4: st.button("*", on_click=add_to_calc, args=("*",), type="primary", use_container_width=True)
    
    r3c1, r3c2, r3c3, r3c4 = st.columns(4)
    with r3c1: st.button("1", on_click=add_to_calc, args=("1",), use_container_width=True)
    with r3c2: st.button("2", on_click=add_to_calc, args=("2",), use_container_width=True)
    with r3c3: st.button("3", on_click=add_to_calc, args=("3",), use_container_width=True)
    with r3c4: st.button("-", on_click=add_to_calc, args=("-",), type="primary", use_container_width=True)
    
    r4c1, r4c2, r4c3, r4c4 = st.columns(4)
    with r4c1: st.button("C", on_click=clear_calc, use_container_width=True)
    with r4c2: st.button("0", on_click=add_to_calc, args=("0",), use_container_width=True)
    with r4c3: st.button("=", on_click=eval_calc, type="primary", use_container_width=True)
    with r4c4: st.button("+", on_click=add_to_calc, args=("+",), type="primary", use_container_width=True)
    
if __name__ == "__main__":
    show()