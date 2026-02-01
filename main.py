# 1. Install required packages
!pip install langchain-groq duckduckgo-search langgraph ddgs langchain-core langchain-community -q

# 2. Import libraries
from langchain_groq import ChatGroq
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_core.messages import HumanMessage
from langchain.agents import create_agent
from datetime import datetime
import csv
import os

# --- CONFIGURATION ---
# Store your API key as an environment variable instead of hardcoding it.
# Linux / macOS:
# export GROQ_API_KEY="your_api_key_here"
#
# Windows (PowerShell):
# setx GROQ_API_KEY "your_api_key_here"

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY environment variable is not set.")

# 3. Initialize the LLM (Llama 3.3 70B)
llm = ChatGroq(
    api_key=GROQ_API_KEY,
    model_name="llama-3.3-70b-versatile",
    temperature=0.3
)

# 4. Search tool
search = DuckDuckGoSearchRun()
tools = [search]

# 5. Create the ReAct Agent (LangGraph-based)
agent = create_agent(llm, tools)

def save_results(results, filename="lesvos_houses.csv"):
    """Save search results to a CSV file"""
    file_exists = os.path.exists(filename)

    with open(filename, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["Date", "Search Results"])
        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            results
        ])

    print(f"\n💾 Results saved to: {filename}")

# 6. Execute search
query = (
    "Find 5 houses for sale in Lesvos. "
    "I need the area, price, and a link if available. "
    "Respond in Greek."
)

print("--- Agent is starting the search in Lesvos ---")

try:
    # Execute via LangGraph
    inputs = {"messages": [HumanMessage(content=query)]}
    result = agent.invoke(inputs)

    # Extract final response
    final_response = result["messages"][-1].content

    print("\n--- RESULTS ---")
    print(final_response)

    # Save results
    save_results(final_response)

except Exception as e:
    print(f"\n[!] Error during execution: {str(e)}")
