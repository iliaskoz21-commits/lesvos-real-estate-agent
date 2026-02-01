\# Lesvos Real Estate Search Agent



This is a small Python project that uses LangChain and LangGraph to search the web for houses for sale in Lesvos, Greece.



It runs a ReAct-style agent backed by a Groq-hosted LLM (Llama 3.3 70B), performs a DuckDuckGo search, and saves the results locally to a CSV file with a timestamp.



I built this mainly as an experiment with LangChain agents and web search automation.



---



\## What it does



You run the script and the agent:

\- searches the web for real estate listings in Lesvos

\- returns area, price, and a link when available

\- answers in Greek

\- appends the results to a local CSV file



Nothing fancy, just a practical agent that actually does something useful.



---



\## Requirements



\- Python 3.9 or newer

\- A Groq API key



---



\## Setup



Install the dependencies:



```bash

pip install langchain-groq duckduckgo-search langgraph ddgs langchain-core langchain-community



