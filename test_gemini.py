import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key or api_key == "your_actual_gemini_api_key":
    raise ValueError("Gemini API key not found. Check your .env file.")

# Initialize Gemini client
client = genai.Client(api_key=api_key)

# Send a test prompt
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Explain artificial intelligence in three simple sentences."
)

# Display response
print("\n========== GEMINI AI RESPONSE ==========\n")
print(response.text)
print("\n========================================")