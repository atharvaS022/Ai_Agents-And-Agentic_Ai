import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")
MODEL = "openai/gpt-oss-20b"
MAX_TOKENS = 800
MAX_HISTORY = 6
TEMPERATURE = 0.5
SYSTEM_PROMPT = ( "You are a helpful assistant. "
    "Keep every answer under 300 words and finish your thought completely."
    )
