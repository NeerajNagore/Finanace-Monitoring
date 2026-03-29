import json
import re
from services.agent_tools import (
    calculate_tax_optimization,
    project_fire_timeline,
    diagnose_spending,
    analyze_portfolio
)

class FinanceAgent:
    def __init__(self):
        # 1. Define the Tools available to the Agent
        self.tools = {
            "tax": calculate_tax_optimization,
            "fire": project_fire_timeline,
            "expenses": diagnose_spending,
            "portfolio": analyze_portfolio
        }
    
    def extract_intent(self, prompt: str) -> str:
        """Rule-based NLP engine to determine which Tool to use.
           (Switch this out for OpenAI Function Calling for V2!)
        """
        prompt = prompt.lower()
        
        if any(word in prompt for word in ["tax", "deduction", "401k", "hsa", "irs", "save tax"]):
            return "tax"
        elif any(word in prompt for word in ["fire", "retire", "early", "timeline", "independence", "when can"]):
            return "fire"
        elif any(word in prompt for word in ["expense", "spend", "budget", "cut", "burning", "ratio"]):
            return "expenses"
        elif any(word in prompt for word in ["portfolio", "invest", "stock", "wealth", "grow", "strategy", "net worth"]):
            return "portfolio"
        else:
            return "general"

    def process_message(self, prompt: str, context: dict) -> str:
        """The main autonomous loop: Thinking -> Acting -> Synthesizing."""
        
        # Step 1: Thinking / Intent Mapping
        detected_tool_name = self.extract_intent(prompt)
        
        if detected_tool_name == "general":
            return (
                f"🧠 **AI Agent Result:** I am your Financial Co-Pilot! "
                f"I can autonomously calculate your **FIRE timeline**, optimize your **Taxes**, "
                f"diagnose your **Spending**, or analyze your **Portfolio strategy**. Just ask me directly what you'd like me to do!"
            )
            
        # Step 2: Tool Execution (Acting)
        try:
            tool_func = self.tools[detected_tool_name]
            tool_result = tool_func(context) # The AI invokes the tool dynamically
        except Exception as e:
            return f"❌ **Agent Error processing {detected_tool_name} tool:** {str(e)}"
            
        # Step 3: Response Synthesis (Formatting output back to Human)
        if "error" in tool_result:
            return f"⚠️ **Agent Alert:** {tool_result['error']}"
            
        markdown_response = f"### 🤖 AI Agent Action: Executed `{tool_result['tool_name']}`\n---\n"
        markdown_response += "**Here are my direct calculations based on your live user data:**\n\n"
        
        for key, value in tool_result.items():
            if key == "tool_name": continue
            clean_key = key.replace("_", " ").title()
            
            # Formatting numbers
            if isinstance(value, (int, float)):
                if "year" in key.lower() or "ratio" in key.lower():
                    value_str = f"{value}"
                else:
                    value_str = f"${value:,.2f}"
            else:
                value_str = str(value)
                
            markdown_response += f"**{clean_key}:** {value_str}\n\n"
            
        # Bonus: Add explainability
        markdown_response += "---\n*I made this decision autonomously by mapping your request to my internal tools and feeding it your real-time dashboard data.*"
        return markdown_response
