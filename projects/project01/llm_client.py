from groq import Groq
from config import API_KEY,MAX_TOKENS,MODEL,TEMPERATURE

client = Groq(api_key=API_KEY)

def ask_model(messages):
    response = client.chat.completions.create(
        model=MODEL,
        max_tokens=MAX_TOKENS,
        temperature=TEMPERATURE,
        messages=messages,
    )

    choice = response.choices[0]
    return choice.message.content, response.usage.prompt_tokens, choice.finish_reason