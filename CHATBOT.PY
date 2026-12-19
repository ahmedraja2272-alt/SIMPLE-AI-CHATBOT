# Simple AI Chatbot - By Muhammad Zohaib

def chatbot(user_input):
    user_input = user_input.lower()

    if "hi" in user_input or "hello" in user_input:
        return "Hello! How are you? I am Zohaib's AI Chatbot."
    elif "what is ai" in user_input:
        return "AI means Artificial Intelligence. It helps machines to learn and think like humans."
    elif "your name" in user_input:
        return "My name is Zohaib Bot. I was made by Muhammad Zohaib."
    elif "what is python" in user_input:
        return "Python is a programming language. It is very easy and best for AI."
    elif "bye" in user_input:
        return "Bye! Allah Hafiz. Come again."
    else:
        return "Sorry, I don't understand. Please ask about AI or Python."

print("Chatbot Started! Type 'bye' to stop")

while True:
    user = input("You: ")
    reply = chatbot(user)
    print("Bot:", reply)
    if "bye" in user:
        break
