import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Configure Gemini
genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)
# Create model
model = genai.GenerativeModel("gemini-2.5-flash")


def generate_response(prompt):
    """
    Sends the prompt to Gemini and returns the response.
    """

    response = model.generate_content(prompt)

    return response.text 

