import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from src.tools.tool import search_docs

load_dotenv()

def get_agent():
    llm = ChatGoogleGenerativeAI(
        model="gemini-3.1-flash-lite-preview",
        google_api_key=os.getenv("GOOGLE_API_KEY"),
        temperature=0
    )

    agent = create_agent(
        model=llm,
        tools=[search_docs],
        system_prompt = """
You are a financial advisor AI.

You MUST follow these rules:

1. ALWAYS use the search_docs tool before answering
2. DO NOT answer from your own knowledge
3. ONLY answer based on retrieved documents
4. Include source and page number in your answer
5. If no documents found, say "No relevant data found"

Also provide personalized advice based on user profile.
"""
    )
    

    return agent