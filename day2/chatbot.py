import google.generativeai as genai

# 🔐 Paste your NEW API key here (no quotes mistakes, no spaces)
genai.configure(api_key="YOUR_NEW_API_KEY")

# Use a current model
model = genai.GenerativeModel("gemini-1.5-pro")

# Start chat session
chat = model.start_chat()

print("🤖 Gemini Chatbot (type 'exit' to quit)\n")

while True:
    user_input = input("You: ")

    if user_input.lower().strip() == "exit":
        print("Bot: Goodbye!")
        break

    if not user_input.strip():
        continue

    try:
        response = chat.send_message(user_input)
        print("Bot:", response.text)
    except Exception as e:
        print("❌ Error:", e)