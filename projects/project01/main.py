from config import SYSTEM_PROMPT
from llm_client import ask_model
from memory import trim_history

def main():
    messages = [{"role":"system","content":SYSTEM_PROMPT}]

    print("💬 Chatbot ready. Type 'quit' to exit.\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() == "quit":
            print("👋 Goodbye!")
            break

        messages.append({"role":"user","content":user_input})
        messages = trim_history(messages)

        answer,token,finish_reason = ask_model(messages)

        print("AI:", answer)
        print("tokens sent: ",token)
        print(f"🏁 finish_reason: ",finish_reason,"\n")

        messages.append({"role":"assistant","content":answer})

if __name__ == "__main__":
    main()