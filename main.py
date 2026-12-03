
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load environment variables
load_dotenv()

# Get Gemini API key
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY is missing. Check your .env file."
    )

# Connect to Gemini
client = genai.Client(api_key=API_KEY)

# Choose Gemini model
MODEL = "gemini-3.5-flash-lite"
# Define chatbot personality
SYSTEM_PROMPT = """
You are a helpful AI assistant.

Your responsibilities:
1. Answer questions clearly.
2. Use simple English.
3. Explain difficult topics step by step.
4. Give examples when helpful.
5. Be friendly and professional.
6. If you don't know an answer, say so.
"""

# Create a chat session
chat = client.chats.create(
    model=MODEL,
    config=types.GenerateContentConfig(
        system_instruction=SYSTEM_PROMPT,
        temperature=0.7,
    )
)

# Display chatbot welcome message
print("=" * 50)
print("       MY FIRST GEMINI AI CHATBOT")
print("=" * 50)
print("Chatbot is ready!")
print("Type 'exit' to stop the chatbot.")
print("-" * 50)

# Start conversation
while True:

    # Get user input
    user_message = input("\nYou: ").strip()

    # Check for empty input
    if not user_message:
        print("Please enter a message.")
        continue

    # Exit chatbot
    if user_message.lower() in ["exit", "quit", "bye"]:
        print("\nChatbot: Goodbye! Have a nice day.")
        break

    try:
        # Send message to Gemini
        response = chat.send_message(user_message)

        # Display AI response
        print("\nAI Chatbot:", response.text)

    except Exception as error:
        print("\nAn error occurred:", error)
        print("Please check your API key, internet connection,")
        print("model availability, and API usage limits.")
