import os

import google.generativeai as genai
import streamlit as st
from dotenv import load_dotenv

# Load local .env (works locally)
load_dotenv()

# Try local .env first
api_key = os.getenv("GEMINI_API_KEY")

# If running on Streamlit Cloud, use Secrets
if not api_key:
    api_key = st.secrets["GEMINI_API_KEY"]

# Configure Gemini
genai.configure(api_key=api_key)

# Create model
model = genai.GenerativeModel("gemini-2.5-flash")


def generate_response(prompt):
    """
    Sends the prompt to Gemini and returns the response.
    """
    response = model.generate_content(prompt)
    return response.text 