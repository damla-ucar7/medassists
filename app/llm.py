from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

load_dotenv(dotenv_path=r"C:\Users\DAMLA\Desktop\medassist-ai\.env")

llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model_name="llama-3.3-70b-versatile",  # or "deepseek-coder"
    groq_api_key=os.getenv("GROQ_API_KEY")
)
