from dotenv import load_dotenv
import os

# Load from .env file in current directory
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '.env'))

# Now you can safely access the variable
google_api_key = os.getenv("GOOGLE_API_KEY")

if not google_api_key:
    raise ValueError("GOOGLE_API_KEY not found in environment variables. Please check your .env file.")

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
import streamlit as st

# Streamlit app
st.set_page_config(page_title="Langchain Chatbot", layout="centered")
st.markdown("## **Langchain Chatbot**")

chat = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    google_api_key=google_api_key
)

user_input = st.text_input("You:", placeholder="Ask me anything about AI, data, etc...")

if user_input:
    st.markdown(f"**You:** {user_input}")
    response = chat.invoke([HumanMessage(content=user_input)])
    st.markdown(f"**Bot:** {response.content}")