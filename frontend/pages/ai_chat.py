import streamlit as st
import time
from utils.api_client import post

def show():
    st.title("🤖 Autonomous AI Money Agent")
    st.markdown("Your **ReAct Pattern** Financial Co-Pilot with real-time Tool Calling.")
    
    # 🔥 Chat History Memory
    if "agent_messages" not in st.session_state:
        st.session_state.agent_messages = [
            {"role": "assistant", "content": "I am an intelligent AI Agent! 🧠 Ask me to calculate your **FIRE timeline**, find **tax deductions**, diagnose your **spending ratio**, or strategize your **portfolio**!"}
        ]
    
    # Display chat
    for msg in st.session_state.agent_messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
    
    # Chat input
    if prompt := st.chat_input("💭 Ask me to analyze your finances..."):
        st.session_state.agent_messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # 🔥 Autonomous Agent Execution
        with st.chat_message("assistant"):
            with st.spinner("🧠 Thinking & invoking financial tools..."):
                # Pass both the user's prompt AND their live financial context to the Agent
                payload = {
                    "prompt": prompt,
                    "context": st.session_state.user_data
                }
                
                # Fetch output from our new ReAct Agent Backend Route
                try:
                    res = post("ai/agent/chat", payload)
                    response = res.get("response", "❌ Error connecting to AI Agent Core.")
                except Exception as e:
                    response = f"🔌 **Connection Error:** Ensure your backend API is running. Error: {str(e)}"
                    
            st.markdown(response)
            st.session_state.agent_messages.append({"role": "assistant", "content": response})

if __name__ == "__main__":
    show()